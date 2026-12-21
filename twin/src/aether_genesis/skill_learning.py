"""Checker-backed declarative skill acquisition, refinement and transfer evaluation."""
from __future__ import annotations

import hashlib
import json
import math
from collections import defaultdict
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Any, Protocol

from .benchmark import TaskSuite
from .contracts import ResearchEvent
from .evaluation import json_values_equal
from .evidence import EvidenceLedger


@dataclass(frozen=True, slots=True)
class SkillDefinition:
    """A small declarative skill; it cannot contain or execute arbitrary source code."""

    skill_id: str
    version: str
    capability: str
    operation: str
    description: str
    parameter: int | float | None = None
    preconditions: tuple[str, ...] = ()
    postconditions: tuple[str, ...] = ()

    OPERATIONS = frozenset({
        "identity", "increment", "add_constant", "lowercase", "reverse", "sort_numbers",
        "ace_count_above_2", "ace_sorted_unique", "ace_sum_even",
        "ace_sum_top3_unique", "ace_top3_desc", "ace_value_span",
    })

    def __post_init__(self) -> None:
        if any(not value.strip() for value in (
            self.skill_id, self.version, self.capability, self.description
        )):
            raise ValueError("skill identity, capability and description are required")
        if self.operation not in self.OPERATIONS:
            raise ValueError("skill operation is not in the declarative allowlist")
        if self.operation == "add_constant":
            if (
                isinstance(self.parameter, bool)
                or not isinstance(self.parameter, (int, float))
                or not math.isfinite(self.parameter)
            ):
                raise ValueError("add_constant requires a finite numeric parameter")
        elif self.parameter is not None:
            raise ValueError("this skill operation does not accept a parameter")
        if any(not item.strip() for item in self.preconditions + self.postconditions):
            raise ValueError("skill conditions must not be empty")
        json.dumps(self.to_dict(), sort_keys=True, allow_nan=False)

    def to_dict(self) -> dict[str, Any]:
        return {
            "skill_id": self.skill_id,
            "version": self.version,
            "capability": self.capability,
            "operation": self.operation,
            "description": self.description,
            "parameter": self.parameter,
            "preconditions": list(self.preconditions),
            "postconditions": list(self.postconditions),
        }

    @property
    def digest(self) -> str:
        encoded = json.dumps(
            self.to_dict(), sort_keys=True, separators=(",", ":"), allow_nan=False
        )
        return hashlib.sha256(encoded.encode("utf-8")).hexdigest()

    def apply(self, value: Any) -> Any:
        """Interpret one allowlisted operation; no imports, eval or generated source."""
        if self.operation == "identity":
            return value
        if self.operation in {"increment", "add_constant"}:
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise TypeError("numeric skill received a non-numeric input")
            if self.operation == "increment":
                return value + 1
            assert self.parameter is not None
            return value + self.parameter
        if self.operation == "lowercase":
            if not isinstance(value, str):
                raise TypeError("lowercase skill received a non-string input")
            return value.lower()
        if self.operation == "reverse":
            if isinstance(value, str):
                return value[::-1]
            if isinstance(value, list):
                return list(reversed(value))
            raise TypeError("reverse skill requires a string or list")
        if self.operation == "sort_numbers":
            if not isinstance(value, list) or any(
                isinstance(item, bool) or not isinstance(item, (int, float))
                for item in value
            ):
                raise TypeError("sort_numbers skill requires a numeric list")
            return sorted(value)
        if self.operation.startswith("ace_"):
            if not isinstance(value, list) or len(value) > 12 or any(
                isinstance(item, bool) or not isinstance(item, int) or not -9 <= item <= 9
                for item in value
            ):
                raise TypeError("ACE list skill requires at most 12 integers in [-9, 9]")
            if self.operation == "ace_count_above_2":
                return sum(item > 2 for item in value)
            if self.operation == "ace_sorted_unique":
                return sorted(set(value))
            if self.operation == "ace_sum_even":
                return sum(item for item in value if item % 2 == 0)
            if self.operation == "ace_sum_top3_unique":
                return sum(sorted(set(value), reverse=True)[:3])
            if self.operation == "ace_top3_desc":
                return sorted(value, reverse=True)[:3]
            if self.operation == "ace_value_span":
                if not value:
                    raise ValueError("ACE value_span requires a non-empty list")
                return max(value) - min(value)
        raise ValueError("unsupported skill operation")


@dataclass(frozen=True, slots=True)
class SkillCounterexample:
    task_id: str
    input_value: Any
    expected_value: Any
    actual_value: Any
    error: str | None = None


@dataclass(frozen=True, slots=True)
class SkillEvaluationReport:
    skill_sha256: str
    suite_id: str
    suite_version: str
    suite_sha256: str
    checker_id: str
    checker_version: str
    passed_count: int
    total_count: int
    accuracy: float
    counterexamples: tuple[SkillCounterexample, ...]

    @property
    def verified(self) -> bool:
        return self.passed_count == self.total_count and not self.counterexamples


class SkillChecker(Protocol):
    checker_id: str
    checker_version: str

    def evaluate(
        self, skill: SkillDefinition, suite: TaskSuite
    ) -> SkillEvaluationReport: ...


class DeterministicSkillChecker:
    """Known-answer checker for public fixtures; not a sandbox or hidden evaluator."""

    checker_id = "genesis.declarative-skill-checker"
    checker_version = "1.0"

    def evaluate(
        self, skill: SkillDefinition, suite: TaskSuite
    ) -> SkillEvaluationReport:
        if suite.protected:
            raise ValueError("skill acquisition only accepts public task suites")
        if suite.holdout:
            raise ValueError("holdout task suites are reserved for transfer evaluation")
        return self._evaluate_suite(skill, suite)

    def evaluate_holdout(
        self, skill: SkillDefinition, suite: TaskSuite
    ) -> SkillEvaluationReport:
        if suite.protected or not suite.holdout:
            raise ValueError("transfer evaluation requires a non-protected holdout suite")
        return self._evaluate_suite(skill, suite)

    def _evaluate_suite(
        self, skill: SkillDefinition, suite: TaskSuite
    ) -> SkillEvaluationReport:
        counterexamples: list[SkillCounterexample] = []
        passed = 0
        for case in suite.cases:
            try:
                actual = skill.apply(case.input_value)
                error = None
            except Exception as exc:
                actual = None
                error = type(exc).__name__
            if error is None and json_values_equal(actual, case.expected_value):
                passed += 1
            else:
                counterexamples.append(
                    SkillCounterexample(
                        task_id=case.task_id,
                        input_value=case.input_value,
                        expected_value=case.expected_value,
                        actual_value=actual,
                        error=error,
                    )
                )
        return SkillEvaluationReport(
            skill_sha256=skill.digest,
            suite_id=suite.suite_id,
            suite_version=suite.version,
            suite_sha256=suite.digest,
            checker_id=self.checker_id,
            checker_version=self.checker_version,
            passed_count=passed,
            total_count=len(suite.cases),
            accuracy=passed / len(suite.cases),
            counterexamples=tuple(counterexamples),
        )


class SkillRefiner(Protocol):
    def refine(
        self,
        skill: SkillDefinition,
        counterexamples: tuple[SkillCounterexample, ...],
    ) -> SkillDefinition: ...


class ConstantOffsetRefiner:
    """Derive a constant numeric offset from consistent counterexamples."""

    def refine(
        self,
        skill: SkillDefinition,
        counterexamples: tuple[SkillCounterexample, ...],
    ) -> SkillDefinition:
        if skill.operation not in {"increment", "add_constant"} or not counterexamples:
            return skill
        offsets: list[int | float] = []
        for example in counterexamples:
            source = example.input_value
            expected = example.expected_value
            if (
                isinstance(source, bool)
                or not isinstance(source, (int, float))
                or isinstance(expected, bool)
                or not isinstance(expected, (int, float))
            ):
                return skill
            offsets.append(expected - source)
        if not offsets or any(value != offsets[0] for value in offsets[1:]):
            return skill
        return SkillDefinition(
            skill_id=skill.skill_id,
            version=f"{skill.version}.cegis",
            capability=skill.capability,
            operation="add_constant",
            description=f"Counterexample-refined constant offset for {skill.description}",
            parameter=offsets[0],
            preconditions=skill.preconditions,
            postconditions=skill.postconditions,
        )


@dataclass(frozen=True, slots=True)
class SkillRefinementResult:
    skill: SkillDefinition
    report: SkillEvaluationReport
    iterations: int
    status: str


@dataclass(frozen=True, slots=True)
class TransferReport:
    skill_sha256: str
    source_suite_id: str
    target_suite_id: str
    source_accuracy: float
    target_accuracy: float
    retention_accuracy: float
    transfer_gap: float
    retention_delta: float


class SkillLearningEngine:
    """Acquire only checker-verified declarative skills and preserve every outcome."""

    def __init__(
        self,
        ledger: EvidenceLedger,
        checker: SkillChecker | None = None,
    ) -> None:
        self.ledger = ledger
        self.checker = checker or DeterministicSkillChecker()

    def _record_evaluation(
        self, skill: SkillDefinition, report: SkillEvaluationReport, iteration: int
    ) -> None:
        self.ledger.append(
            ResearchEvent(
                event_type="learning.skill.evaluated",
                payload={
                    "skill_id": skill.skill_id,
                    "skill_version": skill.version,
                    "skill_sha256": skill.digest,
                    "suite_id": report.suite_id,
                    "suite_version": report.suite_version,
                    "suite_sha256": report.suite_sha256,
                    "checker_id": report.checker_id,
                    "checker_version": report.checker_version,
                    "passed_count": report.passed_count,
                    "total_count": report.total_count,
                    "accuracy": report.accuracy,
                    "iteration": iteration,
                    "counterexamples": [
                        {
                            "task_id": item.task_id,
                            "input": item.input_value,
                            "expected": item.expected_value,
                            "actual": item.actual_value,
                            "error": item.error,
                        }
                        for item in report.counterexamples
                    ],
                },
            )
        )

    def acquire(
        self, skill: SkillDefinition, suite: TaskSuite
    ) -> SkillEvaluationReport:
        report = self.checker.evaluate(skill, suite)
        self._record_evaluation(skill, report, iteration=0)
        event_type = "learning.skill.verified" if report.verified else "learning.skill.rejected"
        self.ledger.append(
            ResearchEvent(
                event_type=event_type,
                payload={
                    "skill": skill.to_dict(),
                    "skill_sha256": skill.digest,
                    "suite_id": suite.suite_id,
                    "suite_version": suite.version,
                    "suite_sha256": suite.digest,
                    "checker_id": report.checker_id,
                    "checker_version": report.checker_version,
                    "accuracy": report.accuracy,
                },
            )
        )
        return report

    def is_verified(self, skill: SkillDefinition, source_suite: TaskSuite) -> bool:
        if self.ledger.verify():
            return False
        return any(
            event.get("event_type") == "learning.skill.verified"
            and event.get("payload", {}).get("skill_sha256") == skill.digest
            and event.get("payload", {}).get("suite_sha256") == source_suite.digest
            for event in self.ledger.events()
        )

    def refine(
        self,
        skill: SkillDefinition,
        suite: TaskSuite,
        refiner: SkillRefiner | None = None,
        *,
        max_iterations: int = 3,
    ) -> SkillRefinementResult:
        if not 0 <= max_iterations <= 5:
            raise ValueError("max_iterations must be between zero and five")
        strategy = refiner or ConstantOffsetRefiner()
        current = skill
        report: SkillEvaluationReport | None = None
        iterations = 0
        for iteration in range(max_iterations + 1):
            report = self.checker.evaluate(current, suite)
            self._record_evaluation(current, report, iteration=iteration)
            if report.verified:
                self.ledger.append(
                    ResearchEvent(
                        event_type="learning.skill.verified",
                        payload={
                            "skill": current.to_dict(),
                            "skill_sha256": current.digest,
                            "suite_id": suite.suite_id,
                            "suite_version": suite.version,
                            "suite_sha256": suite.digest,
                            "checker_id": report.checker_id,
                            "checker_version": report.checker_version,
                            "accuracy": report.accuracy,
                            "refinement_iterations": iterations,
                        },
                    )
                )
                status = "verified"
                break
            if iteration >= max_iterations:
                status = "unresolved"
                break
            refined = strategy.refine(current, report.counterexamples)
            if refined.digest == current.digest:
                status = "stalled"
                break
            current = refined
            iterations += 1
        assert report is not None
        if status != "verified":
            self.ledger.append(
                ResearchEvent(
                    event_type="learning.skill.rejected",
                    payload={
                        "skill_sha256": current.digest,
                        "suite_sha256": suite.digest,
                        "accuracy": report.accuracy,
                        "reason": status,
                        "refinement_iterations": iterations,
                    },
                )
            )
        self.ledger.append(
            ResearchEvent(
                event_type="learning.skill.refinement.completed",
                payload={
                    "initial_skill_sha256": skill.digest,
                    "final_skill_sha256": current.digest,
                    "suite_sha256": suite.digest,
                    "iterations": iterations,
                    "status": status,
                    "final_accuracy": report.accuracy,
                },
            )
        )
        return SkillRefinementResult(current, report, iterations, status)

    def evaluate_transfer(
        self,
        skill: SkillDefinition,
        source_suite: TaskSuite,
        target_suite: TaskSuite,
    ) -> TransferReport:
        if source_suite.suite_id == target_suite.suite_id:
            raise ValueError("transfer benchmark requires a different target task family")
        if not self.is_verified(skill, source_suite):
            raise ValueError("skill must be verified against the source suite first")
        if target_suite.holdout:
            evaluate_holdout = getattr(self.checker, "evaluate_holdout", None)
            if not callable(evaluate_holdout):
                raise ValueError("configured checker does not support transfer-only holdout suites")
            target = evaluate_holdout(skill, target_suite)
        else:
            target = self.checker.evaluate(skill, target_suite)
        source_before = self.checker.evaluate(skill, source_suite)
        source_after = self.checker.evaluate(skill, source_suite)
        report = TransferReport(
            skill_sha256=skill.digest,
            source_suite_id=source_suite.suite_id,
            target_suite_id=target_suite.suite_id,
            source_accuracy=source_before.accuracy,
            target_accuracy=target.accuracy,
            retention_accuracy=source_after.accuracy,
            transfer_gap=target.accuracy - source_before.accuracy,
            retention_delta=source_after.accuracy - source_before.accuracy,
        )
        self.ledger.append(
            ResearchEvent(
                event_type="learning.skill.transfer_evaluated",
                payload={
                    "skill_sha256": report.skill_sha256,
                    "source_suite_id": report.source_suite_id,
                    "target_suite_id": report.target_suite_id,
                    "source_accuracy": report.source_accuracy,
                    "target_accuracy": report.target_accuracy,
                    "retention_accuracy": report.retention_accuracy,
                    "transfer_gap": report.transfer_gap,
                    "retention_delta": report.retention_delta,
                    "checker_id": self.checker.checker_id,
                    "checker_version": self.checker.checker_version,
                },
            )
        )
        return report


@dataclass(frozen=True, slots=True)
class CurriculumProposal:
    suite_id: str
    suite_version: str
    objective: str
    priority: float
    estimated_difficulty: float
    evidence_samples: int
    previous_accuracy: float | None


class CurriculumPlanner:
    """Deterministically prioritize weak or unmeasured public task families."""

    def __init__(self, ledger: EvidenceLedger) -> None:
        self.ledger = ledger

    def propose(
        self,
        suites: Sequence[TaskSuite],
        reports: Sequence[SkillEvaluationReport],
        *,
        max_proposals: int = 10,
    ) -> tuple[CurriculumProposal, ...]:
        if max_proposals <= 0 or max_proposals > 50:
            raise ValueError("curriculum proposal limit must be between one and fifty")
        by_suite: dict[tuple[str, str], list[float]] = defaultdict(list)
        for report in reports:
            by_suite[(report.suite_id, report.suite_version)].append(report.accuracy)
        proposals: list[CurriculumProposal] = []
        for suite in suites:
            if suite.protected or suite.holdout:
                continue
            scores = by_suite.get((suite.suite_id, suite.version), [])
            average = sum(scores) / len(scores) if scores else None
            if average is not None and average >= 1.0:
                continue
            priority = 0.5 if average is None else 1.0 - average
            difficulty = min(1.0, 0.1 + len(suite.cases) / 20.0)
            proposals.append(
                CurriculumProposal(
                    suite_id=suite.suite_id,
                    suite_version=suite.version,
                    objective="Acquire a checker-verified skill with full task-suite accuracy",
                    priority=priority,
                    estimated_difficulty=difficulty,
                    evidence_samples=len(scores),
                    previous_accuracy=average,
                )
            )
        selected = tuple(sorted(
            proposals,
            key=lambda item: (-item.priority, item.suite_id, item.suite_version),
        )[:max_proposals])
        self.ledger.append(
            ResearchEvent(
                event_type="learning.curriculum.proposed",
                payload={
                    "max_proposals": max_proposals,
                    "selected": [
                        {
                            "suite_id": item.suite_id,
                            "suite_version": item.suite_version,
                            "objective": item.objective,
                            "priority": item.priority,
                            "estimated_difficulty": item.estimated_difficulty,
                            "evidence_samples": item.evidence_samples,
                            "previous_accuracy": item.previous_accuracy,
                        }
                        for item in selected
                    ],
                },
            )
        )
        return selected
