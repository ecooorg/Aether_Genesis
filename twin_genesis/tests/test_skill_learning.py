from __future__ import annotations

import pytest

from aether_genesis.benchmark import TaskCase, TaskSuite
from aether_genesis.evidence import EvidenceLedger
from aether_genesis.fixtures import identity_suite, increment_suite
from aether_genesis.skill_learning import (
    ConstantOffsetRefiner,
    CurriculumPlanner,
    SkillDefinition,
    SkillLearningEngine,
)


def test_skill_definition_is_a_bounded_declarative_program() -> None:
    skill = SkillDefinition(
        skill_id="string-lowercase",
        version="1",
        capability="text-normalization",
        operation="lowercase",
        description="Normalize a string to lowercase",
    )
    assert skill.apply("AeThEr") == "aether"
    assert len(skill.digest) == 64
    with pytest.raises(ValueError, match="allowlist"):
        SkillDefinition(
            skill_id="unsafe",
            version="1",
            capability="unsafe",
            operation="python-eval",
            description="Must be rejected",
        )
    with pytest.raises(ValueError, match="numeric parameter"):
        SkillDefinition(
            skill_id="bad-offset",
            version="1",
            capability="arithmetic",
            operation="add_constant",
            description="Invalid offset",
            parameter=True,
        )


def test_checker_backed_skill_acquisition_records_verified_evidence(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "skills.sqlite3")
    learner = SkillLearningEngine(ledger)
    suite = increment_suite()
    skill = SkillDefinition(
        skill_id="increment",
        version="1",
        capability="arithmetic",
        operation="increment",
        description="Add one to a number",
    )
    report = learner.acquire(skill, suite)
    assert report.verified
    assert report.accuracy == 1.0
    assert learner.is_verified(skill, suite)
    assert ledger.verify() == []


def test_failed_skill_is_rejected_with_counterexamples(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "skills.sqlite3")
    learner = SkillLearningEngine(ledger)
    suite = increment_suite()
    skill = SkillDefinition(
        skill_id="wrong-offset",
        version="1",
        capability="arithmetic",
        operation="add_constant",
        description="Add two",
        parameter=2,
    )
    report = learner.acquire(skill, suite)
    assert not report.verified
    assert len(report.counterexamples) == len(suite.cases)
    assert not learner.is_verified(skill, suite)
    assert any(event["event_type"] == "learning.skill.rejected" for event in ledger.events())


def test_counterexample_guided_refinement_derives_correct_offset(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "skills.sqlite3")
    learner = SkillLearningEngine(ledger)
    suite = TaskSuite(
        suite_id="genesis.add-two",
        version="1",
        cases=(
            TaskCase("zero", 0, 2),
            TaskCase("positive", 5, 7),
            TaskCase("negative", -3, -1),
        ),
    )
    initial = SkillDefinition(
        skill_id="add-two",
        version="1",
        capability="arithmetic",
        operation="increment",
        description="Initial hypothesis: add one",
    )
    result = learner.refine(initial, suite, ConstantOffsetRefiner(), max_iterations=2)
    assert result.status == "verified"
    assert result.iterations == 1
    assert result.skill.operation == "add_constant"
    assert result.skill.parameter == 2
    assert result.report.accuracy == 1.0
    assert learner.is_verified(result.skill, suite)
    assert ledger.verify() == []


def test_refinement_stops_when_counterexamples_are_inconsistent(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "skills.sqlite3")
    learner = SkillLearningEngine(ledger)
    suite = TaskSuite(
        suite_id="genesis.inconsistent",
        version="1",
        cases=(
            TaskCase("first", 0, 2),
            TaskCase("second", 2, 9),
        ),
    )
    initial = SkillDefinition(
        skill_id="increment",
        version="1",
        capability="arithmetic",
        operation="add_constant",
        description="Wrong constant offset",
        parameter=1,
    )
    result = learner.refine(initial, suite, max_iterations=3)
    assert result.status == "stalled"
    assert result.iterations == 0
    assert result.report.accuracy == 0.0


def test_cross_task_transfer_and_retention_require_verified_source_skill(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "skills.sqlite3")
    learner = SkillLearningEngine(ledger)
    source = increment_suite()
    target = TaskSuite(
        suite_id="genesis.increment-transfer",
        version="1",
        cases=(
            TaskCase("other-positive", 9, 10),
            TaskCase("other-negative", -9, -8),
        ),
    )
    skill = SkillDefinition(
        skill_id="increment",
        version="1",
        capability="arithmetic",
        operation="increment",
        description="Increment any numeric input",
    )
    with pytest.raises(ValueError, match="verified"):
        learner.evaluate_transfer(skill, source, target)
    learner.acquire(skill, source)
    report = learner.evaluate_transfer(skill, source, target)
    assert report.source_accuracy == 1.0
    assert report.target_accuracy == 1.0
    assert report.retention_accuracy == 1.0
    assert report.transfer_gap == 0.0
    assert report.retention_delta == 0.0
    assert any(
        event["event_type"] == "learning.skill.transfer_evaluated" for event in ledger.events()
    )


def test_curriculum_prioritizes_weak_and_unmeasured_task_families(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "skills.sqlite3")
    planner = CurriculumPlanner(ledger)
    weak = increment_suite()
    strong = identity_suite()
    reports = [
        SkillLearningEngine(ledger).checker.evaluate(
            SkillDefinition(
                skill_id="weak",
                version="1",
                capability="arithmetic",
                operation="identity",
                description="Wrong arithmetic hypothesis",
            ),
            weak,
        )
    ]
    proposals = planner.propose([weak, strong], reports)
    assert len(proposals) == 2
    assert proposals[0].suite_id == weak.suite_id
    assert proposals[0].priority > proposals[1].priority
    assert any(event["event_type"] == "learning.curriculum.proposed" for event in ledger.events())


def test_skill_checker_rejects_protected_suites(tmp_path) -> None:
    learner = SkillLearningEngine(EvidenceLedger(tmp_path / "skills.sqlite3"))
    skill = SkillDefinition(
        skill_id="identity",
        version="1",
        capability="identity",
        operation="identity",
        description="Return input unchanged",
    )
    with pytest.raises(ValueError, match="public"):
        learner.acquire(skill, identity_suite(protected=True))


def test_holdout_suites_are_excluded_from_acquisition_but_allowed_for_transfer(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "holdout.db")
    learner = SkillLearningEngine(ledger)
    source = increment_suite()
    holdout = TaskSuite(
        "genesis.increment.holdout",
        "1",
        (
            TaskCase("unseen-positive", 11, 12),
            TaskCase("unseen-negative", -11, -10),
        ),
        holdout=True,
    )
    skill = SkillDefinition(
        skill_id="increment",
        version="1",
        capability="arithmetic",
        operation="increment",
        description="Increment numeric values",
    )
    with pytest.raises(ValueError, match="holdout"):
        learner.acquire(skill, holdout)
    learner.acquire(skill, source)
    report = learner.evaluate_transfer(skill, source, holdout)
    assert report.target_accuracy == 1.0
    assert report.retention_accuracy == 1.0


@pytest.mark.parametrize(
    ("operation", "value", "expected"),
    [
        ("ace_count_above_2", [3, 2, -4, 9], 2),
        ("ace_sorted_unique", [2, -1, 2, 0], [-1, 0, 2]),
        ("ace_sum_even", [-4, 3, 2, 2], 0),
        ("ace_sum_top3_unique", [4, 4, -2, 9, 7], 20),
        ("ace_top3_desc", [4, 4, -2, 9, 7], [9, 7, 4]),
        ("ace_value_span", [-9, 4, 1], 13),
    ],
)
def test_ace_skill_operations_are_allowlisted_and_bounded(
    operation: str, value: list[int], expected: object
) -> None:
    skill = SkillDefinition(
        skill_id=operation,
        version="1",
        capability="ace-list-operations",
        operation=operation,
        description="Bounded allowlisted ACE task implementation",
    )
    assert skill.apply(value) == expected
    with pytest.raises(TypeError, match="ACE list skill"):
        skill.apply([10])
    if operation == "ace_value_span":
        with pytest.raises(ValueError, match="non-empty"):
            skill.apply([])


@pytest.mark.parametrize(
    ("operation", "examples"),
    [
        ("ace_count_above_2", [([3, 6, 9], 3), ([6], 1), ([-9], 0)]),
        ("ace_sorted_unique", [([5, -9, 6, 0, -2, 9, 7, 7], [-9, -2, 0, 5, 6, 7, 9])]),
        (
            "ace_sum_even",
            [
                ([-7, 6, -5, 7, 3, -9, -1, -6, -9, -2, 3], -2),
                ([9, -6, 2, 2], -2),
                ([-2, -7, -1], -2),
            ],
        ),
        (
            "ace_sum_top3_unique",
            [([-2, -7], -9), ([-6, -8, 7, -5, 1, 0], 8), ([4, 4, -2, -3, 8], 10)],
        ),
        (
            "ace_top3_desc",
            [([-6, 6, 5, -4, 9, -5, 0, 7], [9, 7, 6]), ([1, 6, 1, 7, 6, -3], [7, 6, 6])],
        ),
        ("ace_value_span", [([5, 3, 5, -6, -9, 9], 18), ([8, -7], 15), ([6, -2, -1], 8)]),
    ],
)
def test_ace_skill_operations_reproduce_predecessor_training_examples(
    operation: str, examples: list[tuple[list[int], object]]
) -> None:
    skill = SkillDefinition(
        skill_id=operation,
        version="1",
        capability="ace-list-operations",
        operation=operation,
        description="Reproduce published ACE examples with a bounded Genesis operator",
    )
    for input_value, expected in examples:
        assert skill.apply(input_value) == expected
