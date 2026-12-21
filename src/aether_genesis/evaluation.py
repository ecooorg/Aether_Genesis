"""Provider-neutral contracts for independent candidate evaluation."""
from __future__ import annotations

import math
from collections.abc import Sequence
from dataclasses import dataclass, field
from statistics import fmean, stdev
from typing import Protocol

from .self_improvement_outcomes import OutcomeDecision, classify_outcome


def json_values_equal(left: object, right: object) -> bool:
    """Compare JSON-compatible values without Python's bool/int coercion."""
    import json

    try:
        left_json = json.dumps(
            left, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
            allow_nan=False,
        )
        right_json = json.dumps(
            right, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
            allow_nan=False,
        )
    except (TypeError, ValueError):
        return False
    return left_json == right_json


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

    def classify(self, *, identity_match: bool, authorized: bool = False) -> OutcomeDecision:
        """Normalize this report; callers must explicitly confirm candidate identity."""
        incomplete = self.status in {"failed", "inconclusive", "timed_out"}
        return classify_outcome(
            self.status,
            complete=not incomplete,
            identity_match=identity_match,
            authorized=authorized,
            evaluator_error=incomplete,
            failures=self.failures,
        )



@dataclass(frozen=True, slots=True)
class EvaluationPolicy:
    """Versioned hard floors for normalized candidate capability metrics."""

    policy_id: str
    version: str
    metric_floors: dict[str, float]
    max_new_failures: int = 0
    minimum_samples: int = 3
    minimum_accuracy_lower_bound: float | None = None

    def __post_init__(self) -> None:
        if not self.policy_id.strip() or not self.version.strip():
            raise ValueError("evaluation policy identity and version are required")
        if self.max_new_failures < 0:
            raise ValueError("max_new_failures must be non-negative")
        if self.minimum_samples < 2:
            raise ValueError("minimum_samples must be at least two")
        if self.minimum_accuracy_lower_bound is not None and (
            not math.isfinite(self.minimum_accuracy_lower_bound)
            or not 0.0 <= self.minimum_accuracy_lower_bound <= 1.0
        ):
            raise ValueError("minimum accuracy lower bound must be normalized to [0, 1]")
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

    def repeated_rejection_reasons(
        self, summary: RepeatedEvaluationSummary
    ) -> tuple[str, ...]:
        reasons: list[str] = []
        if summary.sample_count < self.minimum_samples:
            reasons.append("repeated evaluation sample count is below policy minimum")
        if (
            self.minimum_accuracy_lower_bound is not None
            and summary.confidence_95[0] < self.minimum_accuracy_lower_bound
        ):
            reasons.append("accuracy confidence lower bound is below policy minimum")
        return tuple(reasons)




@dataclass(frozen=True, slots=True)
class RepeatedEvaluationSummary:
    candidate_sha256: str
    task_set_id: str
    task_set_version: str
    evaluator_id: str
    evaluator_version: str
    seeds: tuple[int, ...]
    sample_count: int
    mean_accuracy: float
    sample_stddev: float
    confidence_95: tuple[float, float]


def aggregate_repeated_evaluations(
    reports: Sequence[EvaluationReport], *, minimum_samples: int = 3
) -> RepeatedEvaluationSummary:
    """Aggregate paired-seed reports with an approximate normal 95% interval."""
    if minimum_samples < 2:
        raise ValueError("minimum_samples must be at least two")
    if len(reports) < minimum_samples:
        raise ValueError("insufficient repeated evaluation samples")
    first = reports[0]
    identities = (
        first.request.candidate_sha256,
        first.request.task_set_id,
        first.request.task_set_version,
        first.request.protected_suite_version,
        first.request.budget_seconds,
        first.evaluator_id,
        first.evaluator_version,
    )
    seeds: list[int] = []
    accuracies: list[float] = []
    for report in reports:
        current = (
            report.request.candidate_sha256,
            report.request.task_set_id,
            report.request.task_set_version,
            report.request.protected_suite_version,
            report.request.budget_seconds,
            report.evaluator_id,
            report.evaluator_version,
        )
        if current != identities:
            raise ValueError("repeated evaluations must share candidate, suite and evaluator")
        if report.status not in {"passed", "completed"}:
            raise ValueError("repeated evaluation contains an incomplete or failed report")
        if "accuracy" not in report.metrics:
            raise ValueError("repeated evaluation report is missing accuracy")
        accuracy = report.metrics["accuracy"]
        if not 0.0 <= accuracy <= 1.0:
            raise ValueError("accuracy must be normalized to [0, 1]")
        seeds.append(report.request.seed)
        accuracies.append(accuracy)
    if len(set(seeds)) != len(seeds):
        raise ValueError("repeated evaluations require unique seeds")
    average = fmean(accuracies)
    deviation = stdev(accuracies)
    margin = 1.96 * deviation / math.sqrt(len(accuracies))
    return RepeatedEvaluationSummary(
        candidate_sha256=first.request.candidate_sha256,
        task_set_id=first.request.task_set_id,
        task_set_version=first.request.task_set_version,
        evaluator_id=first.evaluator_id,
        evaluator_version=first.evaluator_version,
        seeds=tuple(seeds),
        sample_count=len(accuracies),
        mean_accuracy=average,
        sample_stddev=deviation,
        confidence_95=(max(0.0, average - margin), min(1.0, average + margin)),
    )


class IndependentEvaluator(Protocol):
    """Evaluator implementation maintained outside the candidate trust domain."""
    evaluator_id: str
    evaluator_version: str
    def evaluate(self, request: EvaluationRequest) -> EvaluationReport:
        """Evaluate a content-addressed candidate against a versioned task suite."""
        ...
