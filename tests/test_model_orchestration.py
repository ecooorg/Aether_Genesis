from __future__ import annotations

import json
from dataclasses import asdict, replace
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

from aether_genesis.model_orchestration import (
    ROLE_NAMES,
    HandoffRecord,
    LifecycleOrchestrator,
    ModelProfile,
    ModelRegistry,
    ModelRouter,
    RoleRuntime,
    RoutingError,
    TaskRequest,
    create_handoff,
    default_role_contracts,
    verify_handoff,
)

NOW = datetime(2026, 12, 22, 12, tzinfo=UTC)
DIGEST = "a" * 64


def profile(**changes: object) -> ModelProfile:
    values: dict[str, object] = {
        "provider": "test-provider",
        "model_id": "reasoner",
        "revision": "2026-12-01",
        "tier": 2,
        "capabilities": ("research", "critique"),
        "task_families": ("research", "analysis"),
        "limitations": ("no image input",),
        "config_version": "router-test@1",
        "modalities": ("text",),
        "tools": ("search",),
        "context_window": 32000,
        "quality_score": 0.9,
        "reliability": 0.98,
        "latency_ms": 800,
        "cost_per_1k_tokens": 0.02,
        "max_input_tokens": 16000,
        "max_output_tokens": 4000,
        "available": True,
        "data_classifications": ("public", "internal"),
        "evaluated_at": NOW - timedelta(days=1),
        "expires_at": NOW + timedelta(days=7),
        "suite_digest": DIGEST,
        "evaluator_digest": "b" * 64,
        "prompt_digest": "c" * 64,
        "config_digest": "d" * 64,
        "run_id": "run-123",
    }
    values.update(changes)
    return ModelProfile(**values)  # type: ignore[arg-type]


def request(**changes: object) -> TaskRequest:
    values: dict[str, object] = {
        "task_id": "task-1",
        "task_digest": DIGEST,
        "task_family": "research",
        "required_tier": 2,
        "role": "researcher",
        "data_classification": "internal",
        "required_capabilities": ("research",),
        "required_modalities": ("text",),
        "allowed_tools": ("search",),
        "input_tokens": 1000,
        "output_tokens": 500,
        "max_latency_ms": 2000,
        "max_cost_per_1k_tokens": 0.05,
        "min_quality": 0.8,
        "min_reliability": 0.95,
    }
    values.update(changes)
    return TaskRequest(**values)  # type: ignore[arg-type]


def test_routes_to_highest_ranked_current_qualified_profile() -> None:
    cheaper = profile(provider="provider-a", model_id="a", quality_score=0.85)
    stronger = profile(provider="provider-b", model_id="b", quality_score=0.95)
    decision = ModelRouter(ModelRegistry((cheaper, stronger))).route(request(), now=NOW)
    assert decision.status == "ROUTED"
    assert decision.selected_profile_id == stronger.profile_id
    assert len(decision.decision_digest) == 64


@pytest.mark.parametrize(
    ("change", "expected"),
    [
        ({"tier": 1}, "below_minimum_tier"),
        ({"available": False}, "unavailable"),
        ({"capabilities": ("coding",)}, "missing_capability"),
        ({"task_families": ("coding",)}, "task_family_not_measured"),
        ({"data_classifications": ("public",)}, "data_policy_mismatch"),
        ({"tools": ()}, "tool_policy_mismatch"),
        ({"latency_ms": 3000}, "latency_budget_exceeded"),
        ({"quality_score": 0.5}, "quality_below_floor"),
        ({"reliability": 0.5}, "reliability_below_floor"),
        ({"expires_at": NOW}, "measurement_not_current"),
    ],
)
def test_rejects_unqualified_profiles_without_downgrade(
    change: dict[str, object], expected: str
) -> None:
    decision = ModelRouter(ModelRegistry((profile(**change),))).route(request(), now=NOW)
    assert decision.status == "BLOCKED_MODEL_CAPABILITY"
    assert decision.selected_profile_id is None
    assert decision.rejected[0][1] == expected


def test_never_downgrades_when_only_lower_tier_is_available() -> None:
    decision = ModelRouter(ModelRegistry((profile(tier=1),))).route(
        request(required_tier=3), now=NOW
    )
    assert decision.status == "BLOCKED_MODEL_CAPABILITY"
    assert "below_minimum_tier" in {reason for _, reason in decision.rejected}


def test_profile_requires_complete_measurement_provenance() -> None:
    with pytest.raises(RoutingError, match="suite_digest"):
        ModelRegistry((profile(suite_digest="not-a-digest"),))


def test_exact_profile_revision_is_immutable() -> None:
    registry = ModelRegistry((profile(),))
    with pytest.raises(RoutingError, match="immutable"):
        registry.register(profile(quality_score=0.99))


def test_role_contracts_are_seven_distinct_least_authority_contracts() -> None:
    contracts = default_role_contracts()
    assert len(contracts) == 7
    assert len({item.role_id for item in contracts}) == 7
    assert all(item.version and item.input_schema and item.output_schema for item in contracts)
    assert len({item.authority for item in contracts}) == 7
    assert next(item for item in contracts if item.role_id == "routine_worker").required_tier == 0


def test_handoff_is_digest_bound_and_receiver_checks_input() -> None:
    record = create_handoff(
        task_id="task-1",
        sender_role="researcher",
        receiver_role="strategic_architect",
        input_digest=DIGEST,
        output_digest="e" * 64,
        model_profile_id="provider/model@revision",
        model_revision="revision",
        timestamp=NOW,
        result="research brief",
        validation_status="pending",
        evidence_refs=("evidence://run/1",),
    )
    assert verify_handoff(record, expected_input_digest="e" * 64)
    assert not verify_handoff(record, expected_input_digest=DIGEST)
    assert not verify_handoff(replace(record, result="tampered"), expected_input_digest=DIGEST)


def test_handoff_rejects_self_approval_identity() -> None:
    with pytest.raises(RoutingError, match="self-handoff"):
        create_handoff(
            task_id="task-1",
            sender_role="engineer",
            receiver_role="engineer",
            input_digest=DIGEST,
            output_digest="e" * 64,
            model_profile_id="provider/model@revision",
            model_revision="revision",
            timestamp=NOW,
            result="done",
            validation_status="accepted",
        )



def test_role_runtime_requires_distinct_handlers_and_keeps_outputs_untrusted() -> None:
    model = profile(
        tier=3,
        task_families=ROLE_NAMES,
        capabilities=tuple(ROLE_NAMES),
        tools=(),
    )
    handlers = {
        role: (lambda contract, selected, payload, role_id=role: {
            "role": role_id,
            "contract": contract.version,
            "model": selected.profile_id,
            "input": dict(payload),
        })
        for role in ROLE_NAMES
    }
    runtime = RoleRuntime(ModelRouter(ModelRegistry((model,))), handlers)
    result = runtime.execute(
        "researcher",
        request(
            role="researcher",
            task_family="researcher",
            required_tier=2,
            required_capabilities=("researcher",),
            allowed_tools=(),
        ),
        {"question": "measure transfer"},
        now=NOW,
    )
    assert result.status == "UNTRUSTED_OUTPUT"
    assert result.output is not None
    assert result.output["role"] == "researcher"


def test_role_runtime_blocks_below_role_floor_and_rejects_shared_handler() -> None:

    def shared(contract, selected, payload):
        return {"ok": True}

    with pytest.raises(RoutingError, match="distinct callables"):
        RoleRuntime(ModelRouter(ModelRegistry()), {role: shared for role in ROLE_NAMES})

    model = profile(tier=1, task_families=("strategic_architect",))
    handlers = {
        role: (lambda contract, selected, payload: {"role": contract.role_id})
        for role in ROLE_NAMES
    }
    runtime = RoleRuntime(ModelRouter(ModelRegistry((model,))), handlers)
    with pytest.raises(RoutingError, match="below the role"):
        runtime.execute(
            "strategic_architect",
            request(
                role="strategic_architect",
                task_family="strategic_architect",
                required_tier=1,
                required_capabilities=("research",),
                allowed_tools=(),
            ),
            {"goal": "design"},
            now=NOW,
        )



def _lifecycle_runtime(*, block_first_critic: bool = False) -> LifecycleOrchestrator:

    profiles = tuple(
        profile(
            provider=f"provider-{index}",
            model_id="qualified",
            revision=f"r{index}",
            tier=3,
            task_families=ROLE_NAMES,
            capabilities=ROLE_NAMES,
            tools=(),
            quality_score=0.95 - index * 0.05,
        )
        for index in range(3)
    )
    critic_calls = {"count": 0}

    def make_handler(role: str):
        def handler(contract, selected, payload):
            if role == "critic":
                critic_calls["count"] += 1
                if block_first_critic and critic_calls["count"] == 1:
                    return {"verdict": "block", "feedback": "add evidence"}
                return {"verdict": "approved", "evidence_refs": ["review://1"]}
            if role == "evaluator":
                return {"verdict": "passed", "evidence_refs": ["evaluation://1"]}
            if role == "coordinator":
                return {"status": "DONE"}
            return {"role": role, "input": dict(payload)}
        return handler

    handlers = {role: make_handler(role) for role in ROLE_NAMES}
    return LifecycleOrchestrator(RoleRuntime(ModelRouter(ModelRegistry(profiles)), handlers))


def test_lifecycle_runs_eight_stages_and_coordinator_cannot_self_certify() -> None:

    lifecycle = _lifecycle_runtime()
    result = lifecycle.run(
        "task-1",
        request(
            role="coordinator",
            task_family="coordinator",
            required_tier=3,
            required_capabilities=("coordinator",),
            allowed_tools=(),
        ),
        {"goal": "improve evidence traceability"},
        now=NOW,
    )
    assert result.status == "AWAITING_EXTERNAL_ACCEPTANCE"
    assert [item.role_id for item in result.events] == [
        "coordinator", "researcher", "strategic_architect", "critic",
        "engineer", "evaluator", "critic", "coordinator",
    ]
    assert result.external_acceptance_required is True
    assert result.events[-1].role_id == "coordinator"
    assert len(result.report_digest) == 64
    assert all(
        verify_handoff(item, expected_input_digest=item.output_digest)
        for item in result.handoffs
    )


def test_lifecycle_reworks_critic_rejection_and_bounds_retries() -> None:
    lifecycle = _lifecycle_runtime(block_first_critic=True)
    result = lifecycle.run(
        "task-1",
        request(
            role="coordinator",
            task_family="coordinator",
            required_tier=3,
            required_capabilities=("coordinator",),
            allowed_tools=(),
        ),
        {"goal": "test critic feedback loop"},
        now=NOW,
    )
    assert result.status == "AWAITING_EXTERNAL_ACCEPTANCE"
    assert result.rework_count == 1
    assert [item.stage for item in result.events].count("critic_pre") == 2


def test_lifecycle_blocks_when_independent_evaluator_profile_is_unavailable() -> None:
    from aether_genesis.model_orchestration import RoleRuntime

    single = profile(
        tier=3,
        task_families=ROLE_NAMES,
        capabilities=ROLE_NAMES,
        tools=(),
    )
    handlers = {
        role: (lambda contract, selected, payload, role_id=role: {
            "verdict": "passed" if role_id == "evaluator" else "approved",
            "role": role_id,
        })
        for role in ROLE_NAMES
    }
    lifecycle = LifecycleOrchestrator(RoleRuntime(ModelRouter(ModelRegistry((single,))), handlers))
    result = lifecycle.run(
        "task-1",
        request(
            role="coordinator",
            task_family="coordinator",
            required_tier=3,
            required_capabilities=("coordinator",),
            allowed_tools=(),
        ),
        {"goal": "require independent review"},
        now=NOW,
    )
    assert result.status == "BLOCKED_MODEL_CAPABILITY"
    assert any(item.stage == "evaluator" for item in result.events)



def test_committed_model_registry_is_empty_until_measured_profiles_exist() -> None:
    registry_path = Path(__file__).parents[1] / "config" / "model_profiles.json"
    registry = ModelRegistry.from_file(registry_path)
    assert registry.profiles() == ()
    decision = ModelRouter(registry).route(
        request(), now=NOW
    )
    assert decision.status == "BLOCKED_MODEL_CAPABILITY"


def test_model_registry_rejects_unknown_schema(tmp_path: Path) -> None:
    path = tmp_path / "registry.json"
    path.write_text('{"schema_version":"unknown","profiles":[]}', encoding="utf-8")
    with pytest.raises(RoutingError, match="unsupported"):
        ModelRegistry.from_file(path)


def test_shared_agent_contract_manifest_matches_genesis_runtime() -> None:
    manifest_path = Path(__file__).parents[1] / "config" / "agent-contract-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["schema_version"] == "aether-agent-contract-manifest@1"
    assert tuple(manifest["role_ids"]) == ROLE_NAMES
    assert manifest["execution_authority"] is False
    assert manifest["promotion_authority"] is False

    role_mapping = manifest["role_contract_field_mappings"]["genesis"]
    role_contracts = default_role_contracts()
    assert {item.role_id: item.required_tier for item in role_contracts} == (
        manifest["role_minimum_tiers"]
    )
    assert set(role_mapping) == set(manifest["role_contract_required_fields"])
    for contract in role_contracts:
        values = asdict(contract)
        assert all(values[actual] is not None for actual in role_mapping.values())

    model_mapping = manifest["model_profile_field_mappings"]["genesis"]
    assert set(model_mapping) == set(manifest["model_profile_required_fields"])
    assert set(model_mapping.values()) <= set(ModelProfile.__dataclass_fields__)
    assert "revision" in ModelProfile.__dataclass_fields__
    handoff_mapping = manifest["handoff_field_mappings"]["genesis"]
    assert set(handoff_mapping.values()) == set(HandoffRecord.__dataclass_fields__)
    assert tuple(role for role, _ in LifecycleOrchestrator._STAGES) == tuple(
        manifest["lifecycle_sequence"]
    )
