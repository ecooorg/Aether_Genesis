"""Evidence-backed model routing and role handoff contracts.

The module is provider-neutral and performs no inference, network access, or execution.
A model is eligible only when its exact revision has fresh, provenance-bound measurements.
"""
from __future__ import annotations

import hashlib
import json
from collections.abc import Callable, Iterable, Mapping
from dataclasses import asdict, dataclass, replace
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

TIERS = frozenset({0, 1, 2, 3})
DIGEST_LENGTH = 64
DATA_CLASSES = frozenset({"public", "internal", "confidential", "protected"})
ROLE_NAMES = (
    "strategic_architect",
    "researcher",
    "engineer",
    "critic",
    "evaluator",
    "coordinator",
    "routine_worker",
)


class RoutingError(ValueError):
    """Invalid routing profile, request, role contract, or handoff."""


def _digest(value: str) -> bool:
    return len(value) == DIGEST_LENGTH and all(c in "0123456789abcdef" for c in value)


def _now(value: datetime | None = None) -> datetime:
    result = value or datetime.now(UTC)
    if result.tzinfo is None or result.utcoffset() is None:
        raise RoutingError("timestamps must be timezone-aware")
    return result.astimezone(UTC)


def _canonical_digest(value: Any) -> str:
    payload = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class ModelProfile:
    provider: str
    model_id: str
    revision: str
    tier: int
    capabilities: tuple[str, ...]
    task_families: tuple[str, ...]
    limitations: tuple[str, ...]
    config_version: str
    modalities: tuple[str, ...]
    tools: tuple[str, ...]
    context_window: int
    quality_score: float
    reliability: float
    latency_ms: int
    cost_per_1k_tokens: float
    max_input_tokens: int
    max_output_tokens: int
    available: bool
    data_classifications: tuple[str, ...]
    evaluated_at: datetime
    expires_at: datetime
    suite_digest: str
    evaluator_digest: str
    prompt_digest: str
    config_digest: str
    run_id: str

    @property
    def profile_id(self) -> str:
        return f"{self.provider}/{self.model_id}@{self.revision}"

    def validate(self) -> None:
        if not self.provider.strip() or not self.model_id.strip() or not self.revision.strip():
            raise RoutingError("provider, model_id and revision are required")
        if self.tier not in TIERS:
            raise RoutingError("tier must be between MR0 and MR3")
        if not self.capabilities or not self.task_families or not self.modalities:
            raise RoutingError("capabilities, task_families and modalities must be explicit")
        if not self.config_version.strip():
            raise RoutingError("config_version is required")
        if self.context_window <= 0 or self.max_input_tokens <= 0 or self.max_output_tokens <= 0:
            raise RoutingError("context and token limits must be positive")
        if self.max_input_tokens > self.context_window:
            raise RoutingError("max_input_tokens cannot exceed context_window")
        if not 0 <= self.quality_score <= 1 or not 0 <= self.reliability <= 1:
            raise RoutingError("quality_score and reliability must be in [0, 1]")
        if self.latency_ms <= 0 or self.cost_per_1k_tokens < 0:
            raise RoutingError("latency must be positive and cost cannot be negative")
        if not self.data_classifications or not set(self.data_classifications) <= DATA_CLASSES:
            raise RoutingError("profile data classifications are invalid")
        evaluated = _now(self.evaluated_at)
        expires = _now(self.expires_at)
        if expires <= evaluated:
            raise RoutingError("profile expiry must be later than evaluation")
        for name in ("suite_digest", "evaluator_digest", "prompt_digest", "config_digest"):
            if not _digest(getattr(self, name)):
                raise RoutingError(f"{name} must be a lowercase SHA-256 digest")
        if not self.run_id.strip():
            raise RoutingError("run_id is required for measurement provenance")


class ModelRegistry:
    """In-memory immutable-profile registry; persistence belongs to the caller."""

    def __init__(self, profiles: Iterable[ModelProfile] = ()) -> None:
        self._profiles: dict[str, ModelProfile] = {}
        for profile in profiles:
            self.register(profile)

    @classmethod
    def from_file(cls, path: Path) -> ModelRegistry:
        """Load committed qualification evidence; an empty registry fails routing closed."""
        try:
            document = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise RoutingError("model profile registry could not be read") from exc
        if (
            not isinstance(document, dict)
            or document.get("schema_version") != "model-profile-registry@1"
            or not isinstance(document.get("profiles"), list)
        ):
            raise RoutingError("unsupported model profile registry schema")
        profiles: list[ModelProfile] = []
        tuple_fields = (
            "capabilities", "task_families", "limitations", "modalities",
            "tools", "data_classifications",
        )
        for item in document["profiles"]:
            if not isinstance(item, dict):
                raise RoutingError("model profile entry must be an object")
            values = dict(item)
            for field in tuple_fields:
                if not isinstance(values.get(field), list):
                    raise RoutingError(f"model profile {field} must be a list")
                values[field] = tuple(values[field])
            for field in ("evaluated_at", "expires_at"):
                try:
                    values[field] = datetime.fromisoformat(values[field])
                except (KeyError, TypeError, ValueError) as exc:
                    raise RoutingError(f"model profile {field} must be ISO-8601") from exc
            try:
                profiles.append(ModelProfile(**values))
            except TypeError as exc:
                raise RoutingError("model profile fields do not match the registry schema") from exc
        return cls(tuple(profiles))

    def register(self, profile: ModelProfile) -> None:
        profile.validate()
        existing = self._profiles.get(profile.profile_id)
        if existing is not None and existing != profile:
            raise RoutingError("an exact provider/model/revision profile is immutable")
        self._profiles[profile.profile_id] = profile

    def get(self, profile_id: str) -> ModelProfile | None:
        return self._profiles.get(profile_id)

    def profiles(self) -> tuple[ModelProfile, ...]:
        return tuple(self._profiles[key] for key in sorted(self._profiles))


@dataclass(frozen=True, slots=True)
class TaskRequest:
    task_id: str
    task_digest: str
    task_family: str
    required_tier: int
    role: str
    data_classification: str
    required_capabilities: tuple[str, ...]
    required_modalities: tuple[str, ...]
    allowed_tools: tuple[str, ...]
    input_tokens: int
    output_tokens: int
    max_latency_ms: int
    max_cost_per_1k_tokens: float
    min_quality: float
    min_reliability: float
    excluded_profile_ids: tuple[str, ...] = ()

    def validate(self) -> None:
        if not self.task_id.strip() or not self.task_family.strip() or not self.role.strip():
            raise RoutingError("task_id, task_family and role are required")
        if not _digest(self.task_digest):
            raise RoutingError("task_digest must be a lowercase SHA-256 digest")
        if self.required_tier not in TIERS:
            raise RoutingError("required_tier must be between MR0 and MR3")
        if self.data_classification not in DATA_CLASSES:
            raise RoutingError("unknown data classification")
        if not self.required_capabilities or not self.required_modalities:
            raise RoutingError("required capabilities and modalities must be explicit")
        if min(self.input_tokens, self.output_tokens, self.max_latency_ms) <= 0:
            raise RoutingError("token and latency budgets must be positive")
        if self.max_cost_per_1k_tokens < 0 or not 0 <= self.min_quality <= 1:
            raise RoutingError("cost and quality budget is invalid")
        if not 0 <= self.min_reliability <= 1:
            raise RoutingError("min_reliability must be in [0, 1]")
        if len(set(self.excluded_profile_ids)) != len(self.excluded_profile_ids):
            raise RoutingError("excluded profile IDs must be unique")


@dataclass(frozen=True, slots=True)
class RouteDecision:
    status: str
    selected_profile_id: str | None
    required_tier: int
    considered_profile_ids: tuple[str, ...]
    rejected: tuple[tuple[str, str], ...]
    reason: str
    created_at: datetime
    decision_digest: str


class ModelRouter:
    """Deterministic, auditable routing with a strict minimum-tier floor."""

    def __init__(self, registry: ModelRegistry) -> None:
        self.registry = registry

    def route(self, request: TaskRequest, *, now: datetime | None = None) -> RouteDecision:
        request.validate()
        instant = _now(now)
        considered: list[str] = []
        rejected: list[tuple[str, str]] = []
        eligible: list[ModelProfile] = []
        for profile in self.registry.profiles():
            considered.append(profile.profile_id)
            reason = self._rejection_reason(profile, request, instant)
            if reason:
                rejected.append((profile.profile_id, reason))
            else:
                eligible.append(profile)
        eligible.sort(
            key=lambda item: (
                -item.quality_score,
                -item.reliability,
                item.latency_ms,
                item.cost_per_1k_tokens,
                item.profile_id,
            )
        )
        selected = eligible[0] if eligible else None
        payload = {
            "task_id": request.task_id,
            "task_digest": request.task_digest,
            "required_tier": request.required_tier,
            "selected": selected.profile_id if selected else None,
            "considered": considered,
            "rejected": rejected,
            "created_at": instant.isoformat(),
        }
        return RouteDecision(
            status="ROUTED" if selected else "BLOCKED_MODEL_CAPABILITY",
            selected_profile_id=selected.profile_id if selected else None,
            required_tier=request.required_tier,
            considered_profile_ids=tuple(considered),
            rejected=tuple(rejected),
            reason="highest-ranked qualified profile" if selected else
            "no current profile satisfies tier, capability, data, tool and budget constraints",
            created_at=instant,
            decision_digest=_canonical_digest(payload),
        )

    @staticmethod
    def _rejection_reason(
        profile: ModelProfile, request: TaskRequest, now: datetime
    ) -> str | None:
        if profile.profile_id in request.excluded_profile_ids:
            return "profile_excluded_for_independent_review"
        if not profile.available:
            return "unavailable"
        if profile.tier < request.required_tier:
            return "below_minimum_tier"
        if now < _now(profile.evaluated_at) or now >= _now(profile.expires_at):
            return "measurement_not_current"
        if request.task_family not in profile.task_families:
            return "task_family_not_measured"
        if not set(request.required_capabilities) <= set(profile.capabilities):
            return "missing_capability"
        if not set(request.required_modalities) <= set(profile.modalities):
            return "missing_modality"
        if request.data_classification not in profile.data_classifications:
            return "data_policy_mismatch"
        if not set(request.allowed_tools) <= set(profile.tools):
            return "tool_policy_mismatch"
        if request.input_tokens > profile.max_input_tokens:
            return "input_limit_exceeded"
        if request.output_tokens > profile.max_output_tokens:
            return "output_limit_exceeded"
        if profile.latency_ms > request.max_latency_ms:
            return "latency_budget_exceeded"
        if profile.cost_per_1k_tokens > request.max_cost_per_1k_tokens:
            return "cost_budget_exceeded"
        if profile.quality_score < request.min_quality:
            return "quality_below_floor"
        if profile.reliability < request.min_reliability:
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
    required_tier: int
    context_policy: str
    handoff_policy: str
    error_policy: str
    timeout_seconds: int
    max_retries: int
    audit_events: tuple[str, ...]
    unit_test_contract: str
    integration_test_contract: str


_ROLE_PURPOSES = {
    "strategic_architect": (
        "Produce source-grounded architecture decisions and measurable constraints."
    ),
    "researcher": "Produce source-backed findings, hypotheses, confidence and uncertainties.",
    "engineer": "Implement bounded changes with tests and exact-revision provenance.",
    "critic": "Independently identify blockers, threats, regressions and unsupported claims.",
    "evaluator": "Measure against pinned trusted baselines and return explicit verdicts.",
    "coordinator": (
        "Classify, route, sequence and record lifecycle state without self-certification."
    ),
    "routine_worker": "Perform narrow deterministic work under explicit acceptance criteria.",
}
_ROLE_AUTHORITY = {
    "strategic_architect": ("propose_architecture", "define_technical_constraints"),
    "researcher": ("read_approved_sources", "propose_hypotheses"),
    "engineer": ("write_authorized_paths", "run_authorized_tests"),
    "critic": ("block_on_critical_findings", "request_revision"),
    "evaluator": ("run_pinned_evaluations", "issue_evaluation_verdict"),
    "coordinator": ("route_tasks", "advance_validated_transitions"),
    "routine_worker": ("execute_bounded_task", "return_schema_valid_result"),
}


def default_role_contracts() -> tuple[RoleContract, ...]:
    """Return seven distinct contracts; these contracts do not create OS permissions."""
    contracts: list[RoleContract] = []
    for role in ROLE_NAMES:
        contracts.append(
            RoleContract(
                role_id=role,
                version="1.0.0",
                purpose=_ROLE_PURPOSES[role],
                input_schema=f"{role}.input@1",
                output_schema=f"{role}.output@1",
                authority=_ROLE_AUTHORITY[role],
                required_tier=3 if role == "strategic_architect" else
                2 if role in {"researcher", "critic", "evaluator", "coordinator"} else
                1 if role == "engineer" else 0,
                context_policy="task-scoped; no implicit cross-role private context",
                handoff_policy="digest-bound; receiver validates sender output and task identity",
                error_policy="fail closed; timeout, malformed and incomplete are not success",
                timeout_seconds=300 if role != "routine_worker" else 60,
                max_retries=1,
                audit_events=("role.started", "role.completed", "role.failed", "handoff.created"),
                unit_test_contract=f"tests/{role}_contract",
                integration_test_contract=f"tests/integration/{role}",
            )
        )
    return tuple(contracts)


@dataclass(frozen=True, slots=True)
class HandoffRecord:
    task_id: str
    sender_role: str
    receiver_role: str
    input_digest: str
    output_digest: str
    model_profile_id: str
    model_revision: str
    timestamp: datetime
    result: str
    validation_status: str
    evidence_refs: tuple[str, ...]
    record_digest: str


def create_handoff(
    *,
    task_id: str,
    sender_role: str,
    receiver_role: str,
    input_digest: str,
    output_digest: str,
    model_profile_id: str,
    model_revision: str,
    timestamp: datetime,
    result: str,
    validation_status: str,
    evidence_refs: tuple[str, ...] = (),
) -> HandoffRecord:
    if sender_role not in ROLE_NAMES or receiver_role not in ROLE_NAMES:
        raise RoutingError("handoff roles must be registered roles")
    if sender_role == receiver_role:
        raise RoutingError("self-handoff is not permitted")
    if not task_id.strip() or not model_profile_id.strip() or not model_revision.strip():
        raise RoutingError("handoff identity fields are required")
    if not _digest(input_digest) or not _digest(output_digest):
        raise RoutingError("handoff input and output digests must be SHA-256")
    if validation_status not in {"pending", "accepted", "rejected", "needs_review"}:
        raise RoutingError("invalid handoff validation status")
    instant = _now(timestamp)
    payload = {
        "task_id": task_id, "sender_role": sender_role, "receiver_role": receiver_role,
        "input_digest": input_digest, "output_digest": output_digest,
        "model_profile_id": model_profile_id, "model_revision": model_revision,
        "timestamp": instant.isoformat(), "result": result,
        "validation_status": validation_status, "evidence_refs": evidence_refs,
    }
    return HandoffRecord(
        task_id=task_id,
        sender_role=sender_role,
        receiver_role=receiver_role,
        input_digest=input_digest,
        output_digest=output_digest,
        model_profile_id=model_profile_id,
        model_revision=model_revision,
        timestamp=instant,
        result=result,
        validation_status=validation_status,
        evidence_refs=evidence_refs,
        record_digest=_canonical_digest(payload),
    )


def verify_handoff(record: HandoffRecord, *, expected_input_digest: str) -> bool:
    """Verify that the digest received by the next role equals the sender output digest."""
    if record.sender_role not in ROLE_NAMES or record.receiver_role not in ROLE_NAMES:
        return False
    if record.sender_role == record.receiver_role or record.output_digest != expected_input_digest:
        return False
    if not _digest(record.output_digest) or not _digest(record.input_digest):
        return False
    if record.validation_status not in {"pending", "accepted", "rejected", "needs_review"}:
        return False
    payload = asdict(record)
    claimed = payload.pop("record_digest")
    if not isinstance(claimed, str):
        return False
    payload["timestamp"] = record.timestamp.isoformat()
    return _canonical_digest(payload) == claimed


@dataclass(frozen=True, slots=True)
class RoleExecution:
    role_id: str
    status: str
    profile_id: str | None
    input_digest: str
    output_digest: str | None
    output: dict[str, Any] | None
    route_decision_digest: str
    occurred_at: datetime
    error_code: str | None


class RoleRuntime:
    """Execute role-specific handlers only after the MR floor is qualified.

    Handlers are injected adapters. They receive a distinct role contract and selected
    model profile; their output is always untrusted and cannot approve itself.
    """

    def __init__(
        self,
        router: ModelRouter,
        handlers: Mapping[
            str, Callable[[RoleContract, ModelProfile, Mapping[str, Any]], Mapping[str, Any]]
        ],
    ) -> None:
        contracts = {item.role_id: item for item in default_role_contracts()}
        if set(handlers) != set(contracts):
            raise RoutingError("a distinct handler is required for each of the seven roles")
        if len({id(handler) for handler in handlers.values()}) != len(handlers):
            raise RoutingError("role handlers must be distinct callables")
        self.router = router
        self.contracts = contracts
        self.handlers = dict(handlers)

    def execute(
        self,
        role_id: str,
        request: TaskRequest,
        input_payload: Mapping[str, Any],
        *,
        now: datetime | None = None,
        exclude_profile_ids: tuple[str, ...] = (),
    ) -> RoleExecution:
        if role_id not in self.contracts:
            raise RoutingError("unknown role")
        contract = self.contracts[role_id]
        if request.role != role_id:
            raise RoutingError("task role does not match executing role")
        if request.required_tier < contract.required_tier:
            raise RoutingError("task tier is below the role's minimum model requirement")
        input_digest = _canonical_digest(dict(input_payload))
        instant = _now(now)
        routed_request = replace(request, excluded_profile_ids=exclude_profile_ids)
        decision = self.router.route(routed_request, now=instant)
        if decision.status != "ROUTED" or decision.selected_profile_id is None:
            return RoleExecution(
                role_id=role_id,
                status="BLOCKED_MODEL_CAPABILITY",
                profile_id=None,
                input_digest=input_digest,
                output_digest=None,
                output=None,
                route_decision_digest=decision.decision_digest,
                occurred_at=instant,
                error_code="BLOCKED_MODEL_CAPABILITY",
            )
        profile = self.router.registry.get(decision.selected_profile_id)
        if profile is None:
            raise RoutingError("selected model profile disappeared from registry")
        try:
            raw_output = self.handlers[role_id](contract, profile, input_payload)
            if not isinstance(raw_output, Mapping):
                raise RoutingError("role handler output must be a mapping")
            output = dict(raw_output)
            output_digest = _canonical_digest(output)
            return RoleExecution(
                role_id=role_id,
                status="UNTRUSTED_OUTPUT",
                profile_id=profile.profile_id,
                input_digest=input_digest,
                output_digest=output_digest,
                output=output,
                route_decision_digest=decision.decision_digest,
                occurred_at=instant,
                error_code=None,
            )
        except Exception as exc:
            return RoleExecution(
                role_id=role_id,
                status="FAILED",
                profile_id=profile.profile_id,
                input_digest=input_digest,
                output_digest=None,
                output=None,
                route_decision_digest=decision.decision_digest,
                occurred_at=instant,
                error_code=type(exc).__name__,
            )


@dataclass(frozen=True, slots=True)
class LifecycleEvent:
    stage: str
    role_id: str
    status: str
    profile_id: str | None
    input_digest: str
    output_digest: str | None
    route_decision_digest: str
    verdict: str | None


@dataclass(frozen=True, slots=True)
class LifecycleResult:
    task_id: str
    status: str
    events: tuple[LifecycleEvent, ...]
    handoffs: tuple[HandoffRecord, ...]
    rework_count: int
    final_output: dict[str, Any] | None
    external_acceptance_required: bool
    report_digest: str


class LifecycleOrchestrator:
    """Run the bounded eight-stage role lifecycle with receiver-verified handoffs.

    The coordinator never self-certifies completion. Evaluator and final Critic routing
    exclude the Engineer's selected model profile to require independent review.
    """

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
            raise RoutingError("max_rework_cycles must be between zero and three")
        self.runtime = runtime
        self.max_rework_cycles = max_rework_cycles

    def _result(
        self,
        task_id: str,
        status: str,
        events: list[LifecycleEvent],
        handoffs: list[HandoffRecord],
        rework_count: int,
        output: dict[str, Any] | None,
        external_required: bool,
    ) -> LifecycleResult:
        body = {
            "task_id": task_id,
            "status": status,
            "events": [asdict(item) for item in events],
            "handoffs": [
                {**asdict(item), "timestamp": item.timestamp.isoformat()}
                for item in handoffs
            ],
            "rework_count": rework_count,
            "final_output": output,
            "external_acceptance_required": external_required,
        }
        return LifecycleResult(
            task_id=task_id,
            status=status,
            events=tuple(events),
            handoffs=tuple(handoffs),
            rework_count=rework_count,
            final_output=output,
            external_acceptance_required=external_required,
            report_digest=_canonical_digest(body),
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
            raise RoutingError("lifecycle task identity mismatch")
        instant = _now(now)
        events: list[LifecycleEvent] = []
        handoffs: list[HandoffRecord] = []
        payload = dict(initial_payload)
        stage_index = 0
        rework_count = 0
        engineer_profile_id: str | None = None
        evaluator_profile_id: str | None = None

        while stage_index < len(self._STAGES):
            role_id, stage = self._STAGES[stage_index]
            if handoffs:
                expected = _canonical_digest(payload)
                if not verify_handoff(handoffs[-1], expected_input_digest=expected):
                    return self._result(
                        task_id, "BLOCKED_INVALID_HANDOFF", events, handoffs,
                        rework_count, None, True,
                    )
            contract = self.runtime.contracts[role_id]
            excluded: tuple[str, ...] = ()
            if stage == "evaluator" and engineer_profile_id:
                excluded = (engineer_profile_id,)
            elif stage == "critic_post":
                excluded = tuple(
                    item for item in (engineer_profile_id, evaluator_profile_id) if item
                )
            request = replace(
                base_request,
                role=role_id,
                task_family=role_id,
                required_tier=max(base_request.required_tier, contract.required_tier),
                required_capabilities=(role_id,),
                task_digest=_canonical_digest({
                    "task_id": task_id,
                    "stage": stage,
                    "input_digest": _canonical_digest(payload),
                }),
            )
            execution = self.runtime.execute(
                role_id, request, payload, now=instant, exclude_profile_ids=excluded
            )
            verdict_value = None
            if execution.output is not None:
                raw_verdict = execution.output.get("verdict")
                if isinstance(raw_verdict, str):
                    verdict_value = raw_verdict.casefold()
                elif execution.output.get("approved") is True:
                    verdict_value = "approved"
                elif execution.output.get("passed") is True:
                    verdict_value = "passed"
            events.append(
                LifecycleEvent(
                    stage=stage,
                    role_id=role_id,
                    status=execution.status,
                    profile_id=execution.profile_id,
                    input_digest=execution.input_digest,
                    output_digest=execution.output_digest,
                    route_decision_digest=execution.route_decision_digest,
                    verdict=verdict_value,
                )
            )
            if execution.status != "UNTRUSTED_OUTPUT" or execution.output is None:
                return self._result(
                    task_id, execution.status, events, handoffs,
                    rework_count, None, True,
                )
            if role_id == "critic" and verdict_value not in {"approved", "accept", "pass"}:
                if rework_count >= self.max_rework_cycles:
                    return self._result(
                        task_id, "BLOCKED_CRITIC", events, handoffs,
                        rework_count, execution.output, True,
                    )
                rework_count += 1
                next_index = 2 if stage == "critic_pre" else 4
            elif role_id == "evaluator" and verdict_value not in {"passed", "accepted"}:
                if rework_count >= self.max_rework_cycles:
                    return self._result(
                        task_id, "BLOCKED_EVALUATION", events, handoffs,
                        rework_count, execution.output, True,
                    )
                rework_count += 1
                next_index = 4
            else:
                next_index = stage_index + 1

            if role_id == "engineer":
                engineer_profile_id = execution.profile_id
            elif role_id == "evaluator":
                evaluator_profile_id = execution.profile_id

            if next_index >= len(self._STAGES):
                return self._result(
                    task_id, "AWAITING_EXTERNAL_ACCEPTANCE", events, handoffs,
                    rework_count, execution.output, True,
                )
            receiver_role = self._STAGES[next_index][0]
            profile = self.runtime.router.registry.get(execution.profile_id or "")
            if profile is None or execution.output_digest is None:
                return self._result(
                    task_id, "BLOCKED_INVALID_HANDOFF", events, handoffs,
                    rework_count, None, True,
                )
            handoff = create_handoff(
                task_id=task_id,
                sender_role=role_id,
                receiver_role=receiver_role,
                input_digest=execution.input_digest,
                output_digest=execution.output_digest,
                model_profile_id=profile.profile_id,
                model_revision=profile.revision,
                timestamp=instant,
                result=json.dumps(execution.output, sort_keys=True, ensure_ascii=False),
                validation_status="pending",
                evidence_refs=tuple(
                    str(item) for item in execution.output.get("evidence_refs", [])
                    if isinstance(item, str)
                ),
            )
            if not verify_handoff(handoff, expected_input_digest=execution.output_digest):
                return self._result(
                    task_id, "BLOCKED_INVALID_HANDOFF", events, handoffs,
                    rework_count, None, True,
                )
            handoffs.append(handoff)
            payload = execution.output
            stage_index = next_index
        return self._result(
            task_id, "BLOCKED_INVALID_LIFECYCLE", events, handoffs,
            rework_count, None, True,
        )
