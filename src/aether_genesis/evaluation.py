"""Provider-neutral contracts for independent candidate evaluation."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Protocol

@dataclass(frozen=True, slots=True)
class EvaluationRequest:
    candidate_sha256: str
    task_set_id: str
    task_set_version: str
    seed: int
    protected_suite_version: str
    budget_seconds: int
    def __post_init__(self) -> None:
        for name in ("candidate_sha256", "task_set_id", "task_set_version", "protected_suite_version"):
            if not getattr(self, name).strip():
                raise ValueError(f"{name} must not be empty")
        if self.budget_seconds <= 0:
            raise ValueError("budget_seconds must be positive")

@dataclass(frozen=True, slots=True)
class EvaluationReport:
    evaluator_id: str
    evaluator_version: str
    request: EvaluationRequest
    status: str
    metrics: dict[str, float] = field(default_factory=dict)
    failures: tuple[str, ...] = ()
    def __post_init__(self) -> None:
        if not self.evaluator_id.strip() or not self.evaluator_version.strip():
            raise ValueError("evaluator identity and version are required")
        if self.status not in {"passed", "failed", "inconclusive", "timed_out"}:
            raise ValueError("invalid evaluation status")
        if any(not isinstance(value, (int, float)) for value in self.metrics.values()):
            raise ValueError("evaluation metrics must be numeric")
        if self.status == "passed" and self.failures:
            raise ValueError("a passed evaluation cannot contain failures")

class IndependentEvaluator(Protocol):
    """Evaluator implementation maintained outside the candidate trust domain."""
    evaluator_id: str
    evaluator_version: str
    def evaluate(self, request: EvaluationRequest) -> EvaluationReport:
        """Evaluate a content-addressed candidate against a versioned task suite."""
        ...
