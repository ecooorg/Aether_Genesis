from __future__ import annotations

import json
from dataclasses import asdict, replace
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

from aether.core.model_orchestration import (
    ROLES,
    ModelProfile,
    ModelRegistry,
    ModelRouter,
    Handoff,
    LifecycleOrchestrator,
    ModelRoutingError,
    RoleRuntime,
    TaskRequest,
    make_handoff,
    role_contracts,
    verify_handoff,
)

NOW = datetime(2026, 12, 22, 12, tzinfo=UTC)
SHA = "a" * 64


def model(**changes):
    values = {
        "provider": "gemini",
        "model": "gemini-test",
        "revision": "2026-12-01",
        "tier": 2,
        "task_families": ("research", "analysis", *ROLES),
        "capabilities": ("research", "critique", *ROLES),
        "modalities": ("text",),
        "tools": ("search",),
        "data_classes": ("public", "internal"),
        "context_tokens": 32000,
        "input_limit": 16000,
        "output_limit": 4000,
        "quality": 0.9,
        "reliability": 0.98,
        "latency_ms": 800,
        "cost_per_1k": 0.02,
        "available": True,
        "evaluated_at": NOW - timedelta(days=1),
        "expires_at": NOW + timedelta(days=7),
        "suite_sha256": SHA,
        "evaluator_sha256": "b" * 64,
        "prompt_sha256": "c" * 64,
        "config_sha256": "d" * 64,
        "config_version": "aether-router@1",
        "evidence_ids": ("ev-1",),
    }
    values.update(changes)
    return ModelProfile(**values)


def task(**changes):
    values = {
        "task_id": "task-1",
        "task_sha256": SHA,
        "family": "research",
        "role": "researcher",
        "required_tier": 2,
        "data_class": "internal",
        "capabilities": ("research",),
        "modalities": ("text",),
        "tools": ("search",),
        "input_tokens": 1000,
        "output_tokens": 500,
        "latency_budget_ms": 2000,
        "cost_budget_per_1k": 0.05,
        "quality_floor": 0.8,
        "reliability_floor": 0.95,
    }
    values.update(changes)
    return TaskRequest(**values)


def test_router_selects_best_qualified_revision_and_audits_decision():
    best = model(provider="provider-a", quality=0.95)
    other = model(provider="provider-b", quality=0.85)
    result = ModelRouter(ModelRegistry((best, other))).route(task(), now=NOW)
    assert result.status == "ROUTED"
    assert result.profile_key == best.key
    assert len(result.decision_sha256) == 64


@pytest.mark.parametrize(
    ("change", "reason"),
    [
        ({"tier": 1}, "below_minimum_tier"),
        ({"available": False}, "unavailable"),
        ({"task_families": ("coding",)}, "task_family_not_measured"),
        ({"capabilities": ("coding",)}, "capability_missing"),
        ({"data_classes": ("public",)}, "data_policy_mismatch"),
        ({"tools": ()}, "tool_policy_mismatch"),
        ({"quality": 0.4}, "quality_below_floor"),
        ({"reliability": 0.4}, "reliability_below_floor"),
        ({"expires_at": NOW}, "stale_or_future_measurement"),
    ],
)
def test_router_blocks_unqualified_or_downgraded_profiles(change, reason):
    result = ModelRouter(ModelRegistry((model(**change),))).route(task(), now=NOW)
    assert result.status == "BLOCKED_MODEL_CAPABILITY"
    assert result.profile_key is None
    assert result.rejection_reasons[0][1] == reason


def test_model_profile_requires_measurement_provenance():
    with pytest.raises(ModelRoutingError, match="SHA-256"):
        ModelRegistry((model(suite_sha256="unverified"),))


def test_role_contracts_are_distinct_and_complete():
    contracts = role_contracts()
    assert len(contracts) == 7
    assert {item.role_id for item in contracts} == set(ROLES)
    assert len({item.authority for item in contracts}) == 7
    assert all(item.input_schema and item.output_schema and item.audit_events for item in contracts)


def test_handoff_integrity_and_receiver_input_binding():
    record = make_handoff(
        "task-1", "researcher", "strategic_architect", SHA, "e" * 64,
        "gemini/model@rev", "rev", NOW, evidence_ids=("ev-1",),
    )
    assert verify_handoff(record, "e" * 64)
    assert not verify_handoff(record, SHA)
    assert not verify_handoff(replace(record, model_revision="tampered"), SHA)


def test_role_runtime_uses_distinct_adapters_and_untrusted_output():
    profile = model(tier=3)
    handlers = {
        role: (lambda contract, selected, payload, role_id=role: {
            "role": role_id, "model": selected.key, "contract": contract.version,
        })
        for role in ROLES
    }
    runtime = RoleRuntime(ModelRouter(ModelRegistry((profile,))), handlers)
    result = runtime.execute(
        "researcher", task(role="researcher", family="research"), {"query": "evidence"}, now=NOW
    )
    assert result.status == "UNTRUSTED_OUTPUT"
    assert result.output and result.output["role"] == "researcher"


def test_role_runtime_rejects_shared_handler_and_low_role_tier():
    def shared(contract, selected, payload):
        return {"ok": True}

    with pytest.raises(ModelRoutingError, match="distinct callables"):
        RoleRuntime(ModelRouter(ModelRegistry()), {role: shared for role in ROLES})

    runtime = RoleRuntime(
        ModelRouter(ModelRegistry((model(tier=1),))),
        {
            role: (lambda contract, selected, payload: {"role": contract.role_id})
            for role in ROLES
        },
    )
    with pytest.raises(ModelRoutingError, match="below role minimum"):
        runtime.execute(
            "strategic_architect",
            task(role="strategic_architect", required_tier=1),
            {"goal": "architecture"},
            now=NOW,
        )



def _lifecycle_runtime(*, block_first_critic: bool = False) -> LifecycleOrchestrator:
    from aether.core.model_orchestration import RoleRuntime

    profiles = tuple(
        model(
            provider=f"provider-{index}",
            model=f"qualified-{index}",
            revision=f"r{index}",
            tier=3,
            task_families=ROLES,
            capabilities=ROLES,
            tools=(),
            quality=0.95 - index * 0.05,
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

    handlers = {role: make_handler(role) for role in ROLES}
    return LifecycleOrchestrator(RoleRuntime(ModelRouter(ModelRegistry(profiles)), handlers))


def test_lifecycle_runs_eight_stages_and_requires_external_acceptance():
    lifecycle = _lifecycle_runtime()
    result = lifecycle.run(
        "task-1",
        task(
            role="coordinator",
            family="coordinator",
            required_tier=3,
            capabilities=("coordinator",),
            tools=(),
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
    assert len(result.report_sha256) == 64
    assert all(
        verify_handoff(item, item.output_sha256)
        for item in result.handoffs
    )


def test_lifecycle_reworks_critic_rejection_and_bounds_retries():
    result = _lifecycle_runtime(block_first_critic=True).run(
        "task-1",
        task(
            role="coordinator",
            family="coordinator",
            required_tier=3,
            capabilities=("coordinator",),
            tools=(),
        ),
        {"goal": "test critic feedback loop"},
        now=NOW,
    )
    assert result.status == "AWAITING_EXTERNAL_ACCEPTANCE"
    assert result.rework_count == 1
    assert sum(item.stage == "critic_pre" for item in result.events) == 2


def test_lifecycle_blocks_if_evaluator_cannot_use_an_independent_model():
    from aether.core.model_orchestration import RoleRuntime

    single = model(tier=3, task_families=ROLES, capabilities=ROLES, tools=())
    handlers = {
        role: (lambda contract, selected, payload, role_id=role: {
            "verdict": "passed" if role_id == "evaluator" else "approved",
            "role": role_id,
        })
        for role in ROLES
    }
    lifecycle = LifecycleOrchestrator(RoleRuntime(ModelRouter(ModelRegistry((single,))), handlers))
    result = lifecycle.run(
        "task-1",
        task(
            role="coordinator",
            family="coordinator",
            required_tier=3,
            capabilities=("coordinator",),
            tools=(),
        ),
        {"goal": "require independent evaluation"},
        now=NOW,
    )
    assert result.status == "BLOCKED_MODEL_CAPABILITY"
    assert any(item.stage == "evaluator" for item in result.events)



def test_committed_model_registry_is_empty_until_measurement_evidence_exists():
    registry_path = Path(__file__).parents[2] / "config" / "model_profiles.json"
    registry = ModelRegistry.from_file(registry_path)
    assert registry.values() == ()
    result = ModelRouter(registry).route(task(), now=NOW)
    assert result.status == "BLOCKED_MODEL_CAPABILITY"


def test_model_registry_rejects_unknown_file_schema(tmp_path):
    path = tmp_path / "registry.json"
    path.write_text('{"schema_version":"unknown","profiles":[]}', encoding="utf-8")
    with pytest.raises(ModelRoutingError, match="unsupported"):
        ModelRegistry.from_file(path)


def test_shared_agent_contract_manifest_matches_reverse_runtime():
    manifest_path = Path(__file__).parents[2] / "config" / "agent-contract-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["schema_version"] == "aether-agent-contract-manifest@1"
    assert tuple(manifest["role_ids"]) == ROLES
    assert manifest["execution_authority"] is False
    assert manifest["promotion_authority"] is False

    role_mapping = manifest["role_contract_field_mappings"]["reverse"]
    contracts = role_contracts()
    assert {item.role_id: item.minimum_tier for item in contracts} == (
        manifest["role_minimum_tiers"]
    )
    assert set(role_mapping) == set(manifest["role_contract_required_fields"])
    for contract in contracts:
        values = asdict(contract)
        assert all(values[actual] is not None for actual in role_mapping.values())

    model_mapping = manifest["model_profile_field_mappings"]["reverse"]
    assert set(model_mapping) == set(manifest["model_profile_required_fields"])
    assert set(model_mapping.values()) <= set(ModelProfile.__dataclass_fields__)
    assert "revision" in ModelProfile.__dataclass_fields__
    handoff_mapping = manifest["handoff_field_mappings"]["reverse"]
    assert set(handoff_mapping.values()) == set(Handoff.__dataclass_fields__)
    assert tuple(role for role, _ in LifecycleOrchestrator._STAGES) == tuple(
        manifest["lifecycle_sequence"]
    )
