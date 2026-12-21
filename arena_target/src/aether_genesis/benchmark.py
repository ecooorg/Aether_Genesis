"""Deterministic, offline benchmark contracts and reference evaluator."""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from typing import Any, Protocol

from .evaluation import EvaluationReport, EvaluationRequest, json_values_equal


@dataclass(frozen=True, slots=True)
class TaskCase:
    task_id: str
    input_value: Any
    expected_value: Any

    def __post_init__(self) -> None:
        if not self.task_id.strip():
            raise ValueError("task_id is required")
        json.dumps(self.input_value, sort_keys=True, allow_nan=False)
        json.dumps(self.expected_value, sort_keys=True, allow_nan=False)


@dataclass(frozen=True, slots=True)
class TaskSuite:
    suite_id: str
    version: str
    cases: tuple[TaskCase, ...]
    protected: bool = False
    holdout: bool = False

    def __post_init__(self) -> None:
        if not self.suite_id.strip() or not self.version.strip() or not self.cases:
            raise ValueError("suite identity and at least one task case are required")
        if self.protected and self.holdout:
            raise ValueError("a task suite cannot be both protected and holdout")
        ids = [case.task_id for case in self.cases]
        if len(ids) != len(set(ids)):
            raise ValueError("task IDs must be unique")

    @property
    def digest(self) -> str:
        payload = {
            "suite_id": self.suite_id,
            "version": self.version,
            "protected": self.protected,
            "holdout": self.holdout,
            "cases": [
                {"task_id": c.task_id, "input": c.input_value, "expected": c.expected_value}
                for c in self.cases
            ],
        }
        encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"), allow_nan=False)
        return hashlib.sha256(encoded.encode()).hexdigest()


class TrustedCandidate(Protocol):
    """Trusted fixture with a declared digest; never loaded from candidate code."""

    candidate_sha256: str

    def solve(self, value: Any) -> Any: ...


class DeterministicEvaluator:
    """Offline evaluator for trusted fixtures; not a sandbox for untrusted candidate code."""

    evaluator_id = "genesis.deterministic-fixtures"
    evaluator_version = "1.0"

    def evaluate(
        self,
        request: EvaluationRequest,
        candidate: TrustedCandidate,
        suite: TaskSuite,
    ) -> EvaluationReport:
        if request.candidate_sha256 != candidate.candidate_sha256:
            raise ValueError("evaluation request does not pin the supplied candidate")
        if request.task_set_id != suite.suite_id or request.task_set_version != suite.version:
            raise ValueError("evaluation request does not pin the supplied task suite")
        if suite.protected and request.protected_suite_version != suite.version:
            raise ValueError("evaluation request does not pin the protected suite version")
        failures: list[str] = []
        passed = 0
        for case in suite.cases:
            try:
                actual = candidate.solve(case.input_value)
                if json_values_equal(actual, case.expected_value):
                    passed += 1
                else:
                    failures.append(f"{case.task_id}: output mismatch")
            except Exception as exc:
                failures.append(f"{case.task_id}: {type(exc).__name__}")
        accuracy = passed / len(suite.cases)
        status = "passed" if not failures else "failed"
        return EvaluationReport(
            evaluator_id=self.evaluator_id,
            evaluator_version=self.evaluator_version,
            request=request,
            status=status,
            metrics={
                "accuracy": accuracy,
                "passed": float(passed),
                "total": float(len(suite.cases)),
            },
            failures=tuple(failures),
        )


def suite_digest_is_valid(suite: TaskSuite, expected_digest: str) -> bool:
    return len(expected_digest) == 64 and suite.digest == expected_digest
