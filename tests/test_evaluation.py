from __future__ import annotations

import pytest

from aether_genesis.evaluation import EvaluationReport, EvaluationRequest


def make_request() -> EvaluationRequest:
    return EvaluationRequest(
        candidate_sha256="a" * 64,
        task_set_id="core-smoke",
        task_set_version="1",
        seed=17,
        protected_suite_version="1",
        budget_seconds=30,
    )


def test_evaluation_requires_versioned_independent_identity() -> None:
    report = EvaluationReport(
        evaluator_id="baseline-evaluator",
        evaluator_version="1",
        request=make_request(),
        status="passed",
        metrics={"accuracy": 1.0},
    )
    assert report.status == "passed"


def test_passed_report_cannot_hide_failures() -> None:
    with pytest.raises(ValueError, match="cannot contain failures"):
        EvaluationReport(
            evaluator_id="baseline-evaluator",
            evaluator_version="1",
            request=make_request(),
            status="passed",
            failures=("regression",),
        )


def test_evaluation_request_requires_positive_budget() -> None:
    with pytest.raises(ValueError, match="positive"):
        EvaluationRequest(
            candidate_sha256="a" * 64,
            task_set_id="core",
            task_set_version="1",
            seed=1,
            protected_suite_version="1",
            budget_seconds=0,
        )


def test_evaluation_rejects_invalid_candidate_digest() -> None:
    with pytest.raises(ValueError, match="SHA-256"):
        EvaluationRequest(
            candidate_sha256="not-a-digest",
            task_set_id="core",
            task_set_version="1",
            seed=1,
            protected_suite_version="1",
            budget_seconds=1,
        )


def test_evaluation_rejects_non_finite_metrics() -> None:
    with pytest.raises(ValueError, match="finite"):
        EvaluationReport(
            evaluator_id="baseline",
            evaluator_version="1",
            request=make_request(),
            status="passed",
            metrics={"accuracy": float("nan")},
        )


def test_repeated_evaluation_aggregation_requires_paired_unique_seeds() -> None:
    from aether_genesis.evaluation import aggregate_repeated_evaluations

    digest = "a" * 64
    reports = [
        EvaluationReport(
            "independent-evaluator",
            "2",
            EvaluationRequest(digest, "suite", "1", seed, "protected-1", 10),
            "passed",
            {"accuracy": score},
            (),
        )
        for seed, score in ((11, 0.6), (12, 0.8), (13, 0.7))
    ]
    summary = aggregate_repeated_evaluations(reports, minimum_samples=3)
    assert summary.sample_count == 3
    assert summary.mean_accuracy == pytest.approx(0.7)
    assert summary.confidence_95[0] <= 0.7 <= summary.confidence_95[1]

    duplicate_seed = [reports[0], reports[1], reports[1]]
    with pytest.raises(ValueError, match="unique seeds"):
        aggregate_repeated_evaluations(duplicate_seed)


def test_repeated_evaluation_rejects_mixed_candidate_or_failed_report() -> None:
    from aether_genesis.evaluation import aggregate_repeated_evaluations

    reports = [
        EvaluationReport(
            "evaluator",
            "1",
            EvaluationRequest("a" * 64, "suite", "1", seed, "p1", 10),
            "passed",
            {"accuracy": 0.8},
            (),
        )
        for seed in (1, 2)
    ]
    other = EvaluationReport(
        "evaluator",
        "1",
        EvaluationRequest("b" * 64, "suite", "1", 3, "p1", 10),
        "passed",
        {"accuracy": 0.8},
        (),
    )
    with pytest.raises(ValueError, match="share candidate"):
        aggregate_repeated_evaluations([*reports, other])

    failed = EvaluationReport(
        "evaluator",
        "1",
        EvaluationRequest("a" * 64, "suite", "1", 3, "p1", 10),
        "failed",
        {},
        ("runner failure",),
    )
    with pytest.raises(ValueError, match="incomplete or failed"):
        aggregate_repeated_evaluations([*reports, failed])


def test_evaluation_request_rejects_negative_seed() -> None:
    with pytest.raises(ValueError, match="non-negative"):
        EvaluationRequest("a" * 64, "suite", "1", -1, "protected", 5)


def test_repeated_evaluation_rejects_unnormalized_accuracy() -> None:
    from aether_genesis.evaluation import aggregate_repeated_evaluations

    reports = [
        EvaluationReport(
            "evaluator",
            "1",
            EvaluationRequest("a" * 64, "suite", "1", seed, "protected", 5),
            "passed",
            {"accuracy": value},
            (),
        )
        for seed, value in ((1, 1.1), (2, 0.8), (3, 0.9))
    ]
    with pytest.raises(ValueError, match="normalized"):
        aggregate_repeated_evaluations(reports)


def test_evaluation_policy_enforces_repeated_sample_and_confidence_gates() -> None:
    from aether_genesis.evaluation import (
        EvaluationPolicy,
        aggregate_repeated_evaluations,
    )

    reports = [
        EvaluationReport(
            "independent-evaluator",
            "2",
            EvaluationRequest("a" * 64, "suite", "1", seed, "protected-1", 10),
            "passed",
            {"accuracy": score, "capability": 0.9},
            (),
        )
        for seed, score in ((21, 0.55), (22, 0.65), (23, 0.6))
    ]
    summary = aggregate_repeated_evaluations(reports, minimum_samples=3)
    policy = EvaluationPolicy(
        policy_id="promotion",
        version="2",
        metric_floors={"capability": 0.8},
        minimum_samples=5,
        minimum_accuracy_lower_bound=0.7,
    )
    reasons = policy.repeated_rejection_reasons(summary)
    assert "repeated evaluation sample count is below policy minimum" in reasons
    assert "accuracy confidence lower bound is below policy minimum" in reasons
    assert policy.rejection_reasons(reports[0]) == ()


def test_evaluation_policy_rejects_invalid_statistical_thresholds() -> None:
    from aether_genesis.evaluation import EvaluationPolicy

    with pytest.raises(ValueError, match="at least two"):
        EvaluationPolicy("policy", "1", {"accuracy": 0.5}, minimum_samples=1)
    with pytest.raises(ValueError, match="normalized"):
        EvaluationPolicy(
            "policy",
            "1",
            {"accuracy": 0.5},
            minimum_accuracy_lower_bound=1.1,
        )


def test_json_value_comparison_preserves_json_types() -> None:
    from aether_genesis.evaluation import json_values_equal

    assert not json_values_equal(True, 1)
    assert not json_values_equal(1, 1.0)
    assert json_values_equal({"value": [True, 1]}, {"value": [True, 1]})
    assert not json_values_equal({"value": True}, {"value": 1})
