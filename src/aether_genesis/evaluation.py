"""Provider-neutral contracts for independent candidate evaluation."""
from __future__ import annotations

import math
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
        required_fields = (
            "candidate_sha256",
            "task_set_id",
            "task_set_version",
            "protected_suite_version",
        )
        for name in required_fields:
            if not getattr(self, name).strip():
                raise ValueError(f"{name} must not be empty")
        digest = self.candidate_sha256
        if len(digest) != 64 or any(char not in "0123456789abcdef" for char in digest):
            raise ValueError("candidate_sha256 must be a lowercase SHA-256 hex digest")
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
        if self.status not in {"passed", "completed", "failed", "inconclusive", "timed_out"}:
            raise ValueError("invalid evaluation status")
        invalid_metric = any(
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not math.isfinite(value)
            for value in self.metrics.values()
        )
        if invalid_metric:
            raise ValueError("evaluation metrics must be finite numbers")
        if self.status in {"passed", "completed"} and "accuracy" not in self.metrics:
            raise ValueError("a completed evaluation requires an accuracy metric")
        if self.status == "passed" and self.failures:
            raise ValueError("a passed evaluation cannot contain failures")

class IndependentEvaluator(Protocol):
    """Evaluator implementation maintained outside the candidate trust domain."""
    evaluator_id: str
    evaluator_version: str
    def evaluate(self, request: EvaluationRequest) -> EvaluationReport:
        """Evaluate a content-addressed candidate against a versioned task suite."""
        ...
