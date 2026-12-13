from __future__ import annotations

import pytest

from aether_genesis.evaluation import EvaluationReport, EvaluationRequest


def make_request() -> EvaluationRequest:
    return EvaluationRequest(candidate_sha256="a" * 64, task_set_id="core-smoke",
        task_set_version="1", seed=17, protected_suite_version="1", budget_seconds=30)

def test_evaluation_requires_versioned_independent_identity() -> None:
    report = EvaluationReport(evaluator_id="baseline-evaluator", evaluator_version="1",
        request=make_request(), status="passed", metrics={"accuracy": 1.0})
    assert report.status == "passed"

def test_passed_report_cannot_hide_failures() -> None:
    with pytest.raises(ValueError, match="cannot contain failures"):
        EvaluationReport(evaluator_id="baseline-evaluator", evaluator_version="1",
            request=make_request(), status="passed", failures=("regression",))

def test_evaluation_request_requires_positive_budget() -> None:
    with pytest.raises(ValueError, match="positive"):
        EvaluationRequest(candidate_sha256="a" * 64, task_set_id="core",
            task_set_version="1", seed=1, protected_suite_version="1", budget_seconds=0)

def test_evaluation_rejects_invalid_candidate_digest() -> None:
    with pytest.raises(ValueError, match="SHA-256"):
        EvaluationRequest(candidate_sha256="not-a-digest", task_set_id="core",
            task_set_version="1", seed=1, protected_suite_version="1", budget_seconds=1)


def test_evaluation_rejects_non_finite_metrics() -> None:
    with pytest.raises(ValueError, match="finite"):
        EvaluationReport(evaluator_id="baseline", evaluator_version="1",
            request=make_request(), status="passed", metrics={"accuracy": float("nan")})
