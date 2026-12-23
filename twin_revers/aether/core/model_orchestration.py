"""Independent Aether model-routing and role contracts.

This implementation is intentionally separate from Genesis. It does not call providers,
execute candidates, grant permissions, or turn model output into evaluation evidence.
"""
from __future__ import annotations

import hashlib
import json
from collections.abc import Callable, Mapping
from dataclasses import asdict, dataclass, replace
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

TIERS = frozenset({0, 1, 2, 3})
ROLES = (
    "strategic_architect", "researcher", "engineer", "critic",
    "evaluator", "coordinator", "routine_worker",
)
DATA_CLASSES = frozenset({"public", "internal", "confidential", "protected"})


class ModelRoutingError(ValueError):
    """Invalid profile, request, role, or handoff contract."""


def _sha(value: str) -> bool:
    return len(value) == 64 and all(char in "0123456789abcdef" for char in value)


def _utc(value: datetime) -> datetime:
    if value.tzinfo is None or value.utcoffset() is None:
        raise ModelRoutingError("timestamps must be timezone-aware")
    return value.astimezone(UTC)


def _hash(value: Any) -> str:
    body = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(body.encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class ModelProfile:
    provider: str
    model: str
    revision: str
    tier: int
    task_families: tuple[str, ...]
    capabilities: tuple[str, ...]
    modalities: tuple[str, ...]
    tools: tuple[str, ...]
    data_classes: tuple[str, ...]
    context_tokens: int
    input_limit: int
    output_limit: int
    quality: float
    reliability: float
    latency_ms: int
    cost_per_1k: float
    available: bool
    evaluated_at: datetime
    expires_at: datetime
    suite_sha256: str
    evaluator_sha256: str
    prompt_sha256: str
    config_sha256: str
    config_version: str
    evidence_ids: tuple[str, ...]

    @property
    def key(self) -> str:
        return f"{self.provider}/{self.model}@{self.revision}"

    def validate(self) -> None:
        if not all((self.provider, self.model, self.revision, self.config_version)):
            raise ModelRoutingError("provider, model, revision and config_version are required")
        if self.tier not in TIERS:
            raise ModelRoutingError("model tier must be MR0 through MR3")
        if not self.task_families or not self.capabilities or not self.modalities:
            raise ModelRoutingError("task families, capabilities and modalities are required")
        if not self.data_classes or not set(self.data_classes) <= DATA_CLASSES:
            raise ModelRoutingError("model data classifications are invalid")
        if min(self.context_tokens, self.input_limit, self.output_limit, self.latency_ms) <= 0:
            raise ModelRoutingError("context, token and latency limits must be positive")
        if self.input_limit > self.context_tokens:
            raise ModelRoutingError("input_limit exceeds context_tokens")
        if not 0 <= self.quality <= 1 or not 0 <= self.reliability <= 1:
            raise ModelRoutingError("quality and reliability must be in [0, 1]")
        if self.cost_per_1k < 0:
            raise ModelRoutingError("cost cannot be negative")
        if _utc(self.expires_at) <= _utc(self.evaluated_at):
            raise ModelRoutingError("profile expiry must follow evaluation")
        for field in (
            self.suite_sha256, self.evaluator_sha256, self.prompt_sha256, self.config_sha256
        ):
            if not _sha(field):
                raise ModelRoutingError("measurement provenance requires SHA-256 digests")
        if not self.evidence_ids or not all(item.strip() for item in self.evidence_ids):
            raise ModelRoutingError("model qualification requires evidence IDs")


class ModelRegistry:
    """Immutable registry keyed by exact provider/model/revision."""

    def __init__(self, profiles: tuple[ModelProfile, ...] = ()) -> None:
        self._profiles: dict[str, ModelProfile] = {}
        for item in profiles:
            self.add(item)

    @classmethod
    def from_file(cls, path: Path) -> ModelRegistry:
        """Load only committed, provenance-qualified profiles; empty registry blocks routing."""
        try:
            document = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ModelRoutingError("model profile registry could not be read") from exc
        if (
            not isinstance(document, dict)
            or document.get("schema_version") != "model-profile-registry@1"
            or not isinstance(document.get("profiles"), list)
        ):
            raise ModelRoutingError("unsupported model profile registry schema")
        profiles: list[ModelProfile] = []
        tuple_fields = (
            "task_families", "capabilities", "modalities", "tools",
            "data_classes", "evidence_ids",
        )
        for item in document["profiles"]:
            if not isinstance(item, dict):
                raise ModelRoutingError("model profile entry must be an object")
            values = dict(item)
            for field in tuple_fields:
                if not isinstance(values.get(field), list):
                    raise ModelRoutingError(f"model profile {field} must be a list")
                values[field] = tuple(values[field])
            for field in ("evaluated_at", "expires_at"):
                try:
                    values[field] = datetime.fromisoformat(values[field])
                except (KeyError, TypeError, ValueError) as exc:
                    raise ModelRoutingError(f"model profile {field} must be ISO-8601") from exc
            try:
                profiles.append(ModelProfile(**values))
            except TypeError as exc:
                raise ModelRoutingError("model profile fields do not match registry schema") from exc
        return cls(tuple(profiles))

    def add(self, profile: ModelProfile) -> None:
        profile.validate()
        old = self._profiles.get(profile.key)
        if old is not None and old != profile:
            raise ModelRoutingError("model profile revisions are immutable")
        self._profiles[profile.key] = profile

    def values(self) -> tuple[ModelProfile, ...]:
        return tuple(self._profiles[key] for key in sorted(self._profiles))


@dataclass(frozen=True, slots=True)
class TaskRequest:
    task_id: str
    task_sha256: str
    family: str
    role: str
    required_tier: int
    data_class: str
    capabilities: tuple[str, ...]
    modalities: tuple[str, ...]
    tools: tuple[str, ...]
    input_tokens: int
    output_tokens: int
    latency_budget_ms: int
    cost_budget_per_1k: float
    quality_floor: float
    reliability_floor: float
    excluded_profile_ids: tuple[str, ...] = ()

    def validate(self) -> None:
        if not self.task_id or not self.family or self.role not in ROLES:
            raise ModelRoutingError("task identity and registered role are required")
        if not _sha(self.task_sha256):
            raise ModelRoutingError("task_sha256 must be a SHA-256 digest")
        if self.required_tier not in TIERS:
            raise ModelRoutingError("required tier must be MR0 through MR3")
        if self.data_class not in DATA_CLASSES:
            raise ModelRoutingError("unknown task data classification")
        if not self.capabilities or not self.modalities:
            raise ModelRoutingError("required capabilities and modalities must be explicit")
        if min(self.input_tokens, self.output_tokens, self.latency_budget_ms) <= 0:
            raise ModelRoutingError("token and latency budgets must be positive")
        if self.cost_budget_per_1k < 0:
            raise ModelRoutingError("cost budget cannot be negative")
        if not 0 <= self.quality_floor <= 1 or not 0 <= self.reliability_floor <= 1:
            raise ModelRoutingError("quality and reliability floors must be in [0, 1]")
        if len(set(self.excluded_profile_ids)) != len(self.excluded_profile_ids):
            raise ModelRoutingError("excluded profile IDs must be unique")


@dataclass(frozen=True, slots=True)
class RouteDecision:
    status: str
    profile_key: str | None
    required_tier: int
    rejection_reasons: tuple[tuple[str, str], ...]
    created_at: datetime
    decision_sha256: str


class ModelRouter:
    """Rank only profiles that meet every capability, privacy and budget constraint."""

    def __init__(self, registry: ModelRegistry) -> None:
        self.registry = registry

    def route(self, request: TaskRequest, *, now: datetime | None = None) -> RouteDecision:
        request.validate()
        instant = _utc(now or datetime.now(UTC))
        eligible: list[ModelProfile] = []
        rejected: list[tuple[str, str]] = []
        for profile in self.registry.values():
            reason = self._reason(profile, request, instant)
            if reason:
                rejected.append((profile.key, reason))
            else:
                eligible.append(profile)
        eligible.sort(
            key=lambda item: (
                -item.quality, -item.reliability, item.latency_ms,
                item.cost_per_1k, item.key,
            )
        )
        winner = eligible[0] if eligible else None
        body = {
            "task_id": request.task_id,
            "task_sha256": request.task_sha256,
            "tier": request.required_tier,
            "winner": winner.key if winner else None,
            "rejected": rejected,
            "created_at": instant.isoformat(),
        }
        return RouteDecision(
            status="ROUTED" if winner else "BLOCKED_MODEL_CAPABILITY",
            profile_key=winner.key if winner else None,
            required_tier=request.required_tier,
            rejection_reasons=tuple(rejected),
            created_at=instant,
            decision_sha256=_hash(body),
        )

    @staticmethod
    def _reason(
        profile: ModelProfile, request: TaskRequest, now: datetime
    ) -> str | None:
        if profile.key in request.excluded_profile_ids:
            return "profile_excluded_for_independent_review"
        if not profile.available:
            return "unavailable"
        if profile.tier < request.required_tier:
            return "below_minimum_tier"
        if now < _utc(profile.evaluated_at) or now >= _utc(profile.expires_at):
            return "stale_or_future_measurement"
        if request.family not in profile.task_families:
            return "task_family_not_measured"
        if not set(request.capabilities) <= set(profile.capabilities):
            return "capability_missing"
        if not set(request.modalities) <= set(profile.modalities):
            return "modality_missing"
        if request.data_class not in profile.data_classes:
            return "data_policy_mismatch"
        if not set(request.tools) <= set(profile.tools):
            return "tool_policy_mismatch"
        if request.input_tokens > profile.input_limit:
            return "input_budget_exceeded"
        if request.output_tokens > profile.output_limit:
            return "output_budget_exceeded"
        if profile.latency_ms > request.latency_budget_ms:
            return "latency_budget_exceeded"
        if profile.cost_per_1k > request.cost_budget_per_1k:
            return "cost_budget_exceeded"
        if profile.quality < request.quality_floor:
            return "quality_below_floor"
        if profile.reliability < request.reliability_floor:
            return "reliability_below_floor"
        return None


@dataclass(frozen=True, slots=True)
class RoleContract:
    role_id: str
    version: str
    purpose: str
    input_schema: str
    output_schema: str
    authority: tuple[str, ...]
    minimum_tier: int
    context_policy: str
    handoff_policy: str
    error_policy: str
    timeout_seconds: int
    retry_limit: int
    audit_events: tuple[str, ...]
    unit_test_contract: str
    integration_test_contract: str


_PURPOSES = {
    "strategic_architect": "Propose source-grounded architecture decisions and constraints.",
    "researcher": "Produce cited findings, falsifiable hypotheses and uncertainty.",
    "engineer": "Implement bounded changes with tests and revision provenance.",
    "critic": "Challenge unsupported claims, threats and regressions independently.",
    "evaluator": "Measure outcomes against pinned baselines and trusted criteria.",
    "coordinator": "Route work and enforce lifecycle transitions without self-certification.",
    "routine_worker": "Perform deterministic work within narrow acceptance criteria.",
}
_AUTHORITIES = {
    "strategic_architect": ("propose_architecture", "define_constraints"),
    "researcher": ("read_approved_sources", "propose_hypotheses"),
    "engineer": ("write_authorized_paths", "run_authorized_tests"),
    "critic": ("block_critical_findings", "request_revision"),
    "evaluator": ("run_pinned_evaluation", "issue_verdict"),
    "coordinator": ("route_tasks", "advance_validated_transitions"),
    "routine_worker": ("execute_bounded_task", "return_validated_schema"),
}


def role_contracts() -> tuple[RoleContract, ...]:
    return tuple(
        RoleContract(
            role_id=role,
            version="1.0.0",
            purpose=_PURPOSES[role],
            input_schema=f"{role}.input@1",
            output_schema=f"{role}.output@1",
            authority=_AUTHORITIES[role],
            minimum_tier=3 if role == "strategic_architect" else
            2 if role in {"researcher", "critic", "evaluator", "coordinator"} else
            1 if role == "engineer" else 0,
            context_policy="task-scoped; no implicit private cross-role context",
            handoff_policy="receiver verifies task and content digests",
            error_policy="fail closed; incomplete and evaluator errors are not success",
            timeout_seconds=300 if role != "routine_worker" else 60,
            retry_limit=1,
            audit_events=("role.started", "role.completed", "role.failed", "handoff.created"),
            unit_test_contract=f"tests/aether/{role}",
            integration_test_contract=f"tests/aether/integration/{role}",
        )
        for role in ROLES
    )


@dataclass(frozen=True, slots=True)
class Handoff:
    task_id: str
    sender_role: str
    receiver_role: str
    input_sha256: str
    output_sha256: str
    model_profile: str
    model_revision: str
    created_at: datetime
    validation_state: str
    result: str
    evidence_ids: tuple[str, ...]
    record_sha256: str


def make_handoff(
    task_id: str,
    sender_role: str,
    receiver_role: str,
    input_sha256: str,
    output_sha256: str,
    model_profile: str,
    model_revision: str,
    created_at: datetime,
    validation_state: str = "pending",
    result: str = "",
    evidence_ids: tuple[str, ...] = (),
) -> Handoff:
    if sender_role not in ROLES or receiver_role not in ROLES or sender_role == receiver_role:
        raise ModelRoutingError("handoff requires two distinct registered roles")
    if not task_id or not model_profile or not model_revision:
        raise ModelRoutingError("handoff identity fields are required")
    if not _sha(input_sha256) or not _sha(output_sha256):
        raise ModelRoutingError("handoff digests must be SHA-256")
    if validation_state not in {"pending", "accepted", "rejected", "needs_review"}:
        raise ModelRoutingError("invalid handoff state")
    instant = _utc(created_at)
    body = {
        "task_id": task_id, "sender_role": sender_role, "receiver_role": receiver_role,
        "input_sha256": input_sha256, "output_sha256": output_sha256,
        "model_profile": model_profile, "model_revision": model_revision,
        "created_at": instant.isoformat(), "validation_state": validation_state,
        "result": result, "evidence_ids": evidence_ids,
    }
    return Handoff(
        task_id=task_id,
        sender_role=sender_role,
        receiver_role=receiver_role,
        input_sha256=input_sha256,
        output_sha256=output_sha256,
        model_profile=model_profile,
        model_revision=model_revision,
        created_at=instant,
        validation_state=validation_state,
        result=result,
        evidence_ids=evidence_ids,
        record_sha256=_hash(body),
    )


def verify_handoff(handoff: Handoff, expected_input_sha256: str) -> bool:
    if (
        handoff.sender_role not in ROLES
        or handoff.receiver_role not in ROLES
        or handoff.sender_role == handoff.receiver_role
        or handoff.output_sha256 != expected_input_sha256
        or not _sha(handoff.input_sha256)
        or not _sha(handoff.output_sha256)
    ):
        return False
    body = asdict(handoff)
    claimed = body.pop("record_sha256")
    body["created_at"] = handoff.created_at.isoformat()
    return _hash(body) == claimed


@dataclass(frozen=True, slots=True)
class RoleExecution:
    role_id: str
    status: str
    model_profile: str | None
    input_sha256: str
    output_sha256: str | None
    output: dict[str, Any] | None
    route_sha256: str
    error_code: str | None


class RoleRuntime:
    """Run seven distinct role adapters after model qualification; outputs remain untrusted."""

    def __init__(
        self,
        router: ModelRouter,
        handlers: Mapping[
            str, Callable[[RoleContract, ModelProfile, Mapping[str, Any]], Mapping[str, Any]]
        ],
    ) -> None:
        contracts = {item.role_id: item for item in role_contracts()}
        if set(handlers) != set(contracts):
            raise ModelRoutingError("all seven role handlers must be supplied")
        if len({id(handler) for handler in handlers.values()}) != len(handlers):
            raise ModelRoutingError("role handlers must be distinct callables")
        self.router = router
        self.contracts = contracts
        self.handlers = dict(handlers)

    def execute(
        self, role: str, request: TaskRequest, payload: Mapping[str, Any],
        *, now: datetime | None = None,
        exclude_profile_ids: tuple[str, ...] = (),
    ) -> RoleExecution:
        if role not in self.contracts or request.role != role:
            raise ModelRoutingError("task and role identity mismatch")
        contract = self.contracts[role]
        if request.required_tier < contract.minimum_tier:
            raise ModelRoutingError("task tier is below role minimum")
        instant = _utc(now or datetime.now(UTC))
        input_sha = _hash(dict(payload))
        routed_request = replace(request, excluded_profile_ids=exclude_profile_ids)
        decision = self.router.route(routed_request, now=instant)
        if decision.profile_key is None:
            return RoleExecution(
                role, "BLOCKED_MODEL_CAPABILITY", None, input_sha, None, None,
                decision.decision_sha256, "BLOCKED_MODEL_CAPABILITY",
            )
        profile = next(
            (item for item in self.router.registry.values() if item.key == decision.profile_key),
            None,
        )
        if profile is None:
            raise ModelRoutingError("qualified model profile disappeared")
        try:
            output = self.handlers[role](contract, profile, payload)
            if not isinstance(output, Mapping):
                raise ModelRoutingError("role output must be a mapping")
            clean = dict(output)
            return RoleExecution(
                role, "UNTRUSTED_OUTPUT", profile.key, input_sha, _hash(clean), clean,
                decision.decision_sha256, None,
            )
        except Exception as exc:
            return RoleExecution(
                role, "FAILED", profile.key, input_sha, None, None,
                decision.decision_sha256, type(exc).__name__,
            )



@dataclass(frozen=True, slots=True)
class LifecycleEvent:
    stage: str
    role_id: str
    status: str
    model_profile: str | None
    input_sha256: str
    output_sha256: str | None
    route_sha256: str
    verdict: str | None


@dataclass(frozen=True, slots=True)
class LifecycleResult:
    task_id: str
    status: str
    events: tuple[LifecycleEvent, ...]
    handoffs: tuple[Handoff, ...]
    rework_count: int
    final_output: dict[str, Any] | None
    external_acceptance_required: bool
    report_sha256: str


class LifecycleOrchestrator:
    """Run the bounded role lifecycle; receiver checks every transfer and Coordinator cannot self-certify."""

    _STAGES = (
        ("coordinator", "coordinator"),
        ("researcher", "researcher"),
        ("strategic_architect", "architect"),
        ("critic", "critic_pre"),
        ("engineer", "engineer"),
        ("evaluator", "evaluator"),
        ("critic", "critic_post"),
        ("coordinator", "coordinator_final"),
    )

    def __init__(self, runtime: RoleRuntime, *, max_rework_cycles: int = 2) -> None:
        if not 0 <= max_rework_cycles <= 3:
            raise ModelRoutingError("max_rework_cycles must be between zero and three")
        self.runtime = runtime
        self.max_rework_cycles = max_rework_cycles

    def _result(
        self,
        task_id: str,
        status: str,
        events: list[LifecycleEvent],
        handoffs: list[Handoff],
        rework_count: int,
        output: dict[str, Any] | None,
    ) -> LifecycleResult:
        body = {
            "task_id": task_id,
            "status": status,
            "events": [asdict(item) for item in events],
            "handoffs": [
                {**asdict(item), "created_at": item.created_at.isoformat()}
                for item in handoffs
            ],
            "rework_count": rework_count,
            "final_output": output,
            "external_acceptance_required": True,
        }
        return LifecycleResult(
            task_id=task_id,
            status=status,
            events=tuple(events),
            handoffs=tuple(handoffs),
            rework_count=rework_count,
            final_output=output,
            external_acceptance_required=True,
            report_sha256=_hash(body),
        )

    def run(
        self,
        task_id: str,
        base_request: TaskRequest,
        initial_payload: dict[str, Any],
        *,
        now: datetime | None = None,
    ) -> LifecycleResult:
        if task_id != base_request.task_id:
            raise ModelRoutingError("lifecycle task identity mismatch")
        instant = _utc(now or datetime.now(UTC))
        events: list[LifecycleEvent] = []
        handoffs: list[Handoff] = []
        payload = dict(initial_payload)
        stage_index = 0
        rework_count = 0
        engineer_profile: str | None = None
        evaluator_profile: str | None = None

        while stage_index < len(self._STAGES):
            role, stage = self._STAGES[stage_index]
            if handoffs and not verify_handoff(
                handoffs[-1], expected_input_sha256=_hash(payload)
            ):
                return self._result(
                    task_id, "BLOCKED_INVALID_HANDOFF", events, handoffs,
                    rework_count, None,
                )
            contract = self.runtime.contracts[role]
            excluded: tuple[str, ...] = ()
            if stage == "evaluator" and engineer_profile:
                excluded = (engineer_profile,)
            elif stage == "critic_post":
                excluded = tuple(
                    item for item in (engineer_profile, evaluator_profile) if item
                )
            request = replace(
                base_request,
                role=role,
                family=role,
                required_tier=max(base_request.required_tier, contract.minimum_tier),
                capabilities=(role,),
                task_sha256=_hash({
                    "task_id": task_id,
                    "stage": stage,
                    "input_sha256": _hash(payload),
                }),
            )
            execution = self.runtime.execute(
                role, request, payload, now=instant, exclude_profile_ids=excluded
            )
            verdict = None
            if execution.output is not None:
                raw = execution.output.get("verdict")
                if isinstance(raw, str):
                    verdict = raw.casefold()
                elif execution.output.get("approved") is True:
                    verdict = "approved"
                elif execution.output.get("passed") is True:
                    verdict = "passed"
            events.append(
                LifecycleEvent(
                    stage, role, execution.status, execution.model_profile,
                    execution.input_sha256, execution.output_sha256,
                    execution.route_sha256, verdict,
                )
            )
            if execution.status != "UNTRUSTED_OUTPUT" or execution.output is None:
                return self._result(
                    task_id, execution.status, events, handoffs, rework_count, None
                )
            if role == "critic" and verdict not in {"approved", "accept", "pass"}:
                if rework_count >= self.max_rework_cycles:
                    return self._result(
                        task_id, "BLOCKED_CRITIC", events, handoffs,
                        rework_count, execution.output,
                    )
                rework_count += 1
                next_index = 2 if stage == "critic_pre" else 4
            elif role == "evaluator" and verdict not in {"passed", "accepted"}:
                if rework_count >= self.max_rework_cycles:
                    return self._result(
                        task_id, "BLOCKED_EVALUATION", events, handoffs,
                        rework_count, execution.output,
                    )
                rework_count += 1
                next_index = 4
            else:
                next_index = stage_index + 1
            if role == "engineer":
                engineer_profile = execution.model_profile
            elif role == "evaluator":
                evaluator_profile = execution.model_profile
            if next_index >= len(self._STAGES):
                return self._result(
                    task_id, "AWAITING_EXTERNAL_ACCEPTANCE", events, handoffs,
                    rework_count, execution.output,
                )
            receiver_role = self._STAGES[next_index][0]
            model_profile = next(
                (item for item in self.runtime.router.registry.values()
                 if item.key == execution.model_profile),
                None,
            )
            if model_profile is None or execution.output_sha256 is None:
                return self._result(
                    task_id, "BLOCKED_INVALID_HANDOFF", events, handoffs,
                    rework_count, None,
                )
            handoff = make_handoff(
                task_id=task_id,
                sender_role=role,
                receiver_role=receiver_role,
                input_sha256=execution.input_sha256,
                output_sha256=execution.output_sha256,
                model_profile=model_profile.key,
                model_revision=model_profile.revision,
                created_at=instant,
                validation_state="pending",
                result=json.dumps(execution.output, sort_keys=True, ensure_ascii=False),
                evidence_ids=tuple(
                    str(item) for item in execution.output.get("evidence_refs", [])
                    if isinstance(item, str)
                ),
            )
            if not verify_handoff(handoff, execution.output_sha256):
                return self._result(
                    task_id, "BLOCKED_INVALID_HANDOFF", events, handoffs,
                    rework_count, None,
                )
            handoffs.append(handoff)
            payload = execution.output
            stage_index = next_index
        return self._result(
            task_id, "BLOCKED_INVALID_LIFECYCLE", events, handoffs,
            rework_count, None,
        )
