from __future__ import annotations

import pytest

from aether_genesis.benchmark import DeterministicEvaluator
from aether_genesis.evaluation import EvaluationRequest
from aether_genesis.fixtures import identity_suite, increment_suite


class IdentityCandidate:
    candidate_sha256 = "a" * 64

    def solve(self, value):
        return value


class IncrementCandidate:
    candidate_sha256 = "a" * 64

    def solve(self, value):
        return value + 1


class BrokenCandidate:
    candidate_sha256 = "a" * 64

    def solve(self, value):
        raise RuntimeError("expected test failure")


def request(suite):
    return EvaluationRequest(
        candidate_sha256="a" * 64,
        task_set_id=suite.suite_id,
        task_set_version=suite.version,
        seed=3,
        protected_suite_version="1",
        budget_seconds=5,
    )


def test_deterministic_evaluator_passes_identity_fixture() -> None:
    suite = identity_suite()
    report = DeterministicEvaluator().evaluate(request(suite), IdentityCandidate(), suite)
    assert report.status == "passed"
    assert report.metrics["accuracy"] == 1.0


def test_deterministic_evaluator_passes_increment_fixture() -> None:
    suite = increment_suite()
    report = DeterministicEvaluator().evaluate(request(suite), IncrementCandidate(), suite)
    assert report.status == "passed"


def test_deterministic_evaluator_reports_candidate_errors() -> None:
    suite = identity_suite(protected=True)
    report = DeterministicEvaluator().evaluate(request(suite), BrokenCandidate(), suite)
    assert report.status == "failed"
    assert len(report.failures) == 3


def test_evaluator_rejects_candidate_digest_mismatch() -> None:
    class DifferentCandidate:
        candidate_sha256 = "b" * 64

        def solve(self, value):
            return value

    suite = identity_suite()
    try:
        DeterministicEvaluator().evaluate(request(suite), DifferentCandidate(), suite)
    except ValueError as exc:
        assert "candidate" in str(exc)
    else:
        raise AssertionError("candidate digest mismatch must be rejected")


@pytest.mark.parametrize(
    ("expected", "actual"),
    [(1, True), (1, 1.0), (False, 0), (0, False)],
)
def test_deterministic_evaluator_preserves_json_scalar_types(expected, actual) -> None:
    from aether_genesis.benchmark import TaskCase, TaskSuite

    class TypedCandidate:
        candidate_sha256 = "a" * 64

        def solve(self, value):
            return actual

    suite = TaskSuite("typed-values", "v1", (TaskCase("typed", None, expected),))
    report = DeterministicEvaluator().evaluate(request(suite), TypedCandidate(), suite)
    assert report.status == "failed"
    assert report.metrics["accuracy"] == 0.0
