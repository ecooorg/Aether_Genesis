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
        if self.seed < 0:
            raise ValueError("seed must be non-negative")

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
        if self.status == "passed" and self.failures:
            raise ValueError("a passed evaluation cannot contain failures")
        if self.status == "completed" and "accuracy" not in self.metrics:
            raise ValueError("a completed evaluation requires an accuracy metric")



@dataclass(frozen=True, slots=True)
class EvaluationPolicy:
    """Versioned hard floors for normalized candidate capability metrics."""

    policy_id: str
    version: str
    metric_floors: dict[str, float]
    max_new_failures: int = 0

    def __post_init__(self) -> None:
        if not self.policy_id.strip() or not self.version.strip():
            raise ValueError("evaluation policy identity and version are required")
        if self.max_new_failures < 0:
            raise ValueError("max_new_failures must be non-negative")
        if not self.metric_floors:
            raise ValueError("at least one hard metric floor is required")
        for metric, floor in self.metric_floors.items():
            if not metric.strip() or not math.isfinite(floor) or not 0.0 <= floor <= 1.0:
                raise ValueError("metric floors must be named, finite and normalized to [0, 1]")

    def rejection_reasons(self, report: EvaluationReport) -> tuple[str, ...]:
        reasons: list[str] = []
        for metric, floor in sorted(self.metric_floors.items()):
            value = report.metrics.get(metric)
            if value is None:
                reasons.append(f"required capability metric is missing: {metric}")
            elif value < floor:
                reasons.append(f"capability metric below hard floor: {metric}")
        return tuple(reasons)


class IndependentEvaluator(Protocol):
    """Evaluator implementation maintained outside the candidate trust domain."""
    evaluator_id: str
    evaluator_version: str
    def evaluate(self, request: EvaluationRequest) -> EvaluationReport:
        """Evaluate a content-addressed candidate against a versioned task suite."""
        ...
