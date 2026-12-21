from __future__ import annotations

import hashlib
import json
from types import SimpleNamespace

import pytest

from aether_genesis.benchmark import TaskCase, TaskSuite
from aether_genesis.contracts import ResearchEvent
from aether_genesis.evaluation import EvaluationReport, EvaluationRequest
from aether_genesis.evidence import EvidenceLedger
from aether_genesis.experiment_queue import ExperimentQueue
from aether_genesis.research_controls import (
    AceCurriculumAdapter,
    CandidateAttemptRegistry,
    GeminiCodeProposalGenerator,
    ResearchProgressCollector,
    SearchSaturationController,
    TaskReadinessGate,
)


def _suite() -> TaskSuite:
    return TaskSuite(
        "controls.identity",
        "1",
        (
            TaskCase("int", 1, 1),
            TaskCase("string", "a", "a"),
            TaskCase("list", [1, 2], [1, 2]),
            TaskCase("negative", -2, -2),
        ),
    )


class _Identity:
    def solve(self, value):
        return value


def _baseline(suite: TaskSuite, accuracy: float = 0.5) -> EvaluationReport:
    request = EvaluationRequest("a" * 64, suite.suite_id, suite.version, 7, "1", 10)
    return EvaluationReport("test.baseline", "1", request, "completed", {"accuracy": accuracy}, ())


def test_readiness_gate_requires_ground_truth_and_improvement_headroom(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "evidence.db")
    gate = TaskReadinessGate(ledger, minimum_cases=3)
    report = gate.assess(_suite(), _baseline(_suite()), _Identity())
    assert report.ready
    assert report.reference_accuracy == 1.0
    assert report.distinct_outputs == 4
    assert report.headroom == 0.5
    assert ledger.events()[-1]["event_type"] == "research.task.readiness_assessed"
    assert ledger.verify() == []


def test_readiness_gate_rejects_protected_and_unsolved_tasks(tmp_path) -> None:
    suite = TaskSuite("protected", "1", _suite().cases, protected=True)
    gate = TaskReadinessGate(EvidenceLedger(tmp_path / "evidence.db"))
    report = gate.assess(suite, _baseline(suite), SimpleNamespace(solve=lambda _: None))
    assert not report.ready
    assert any("protected" in reason for reason in report.reasons)
    assert any("reference solver" in reason for reason in report.reasons)
    with pytest.raises(ValueError, match="readiness gate"):
        gate.require_ready(suite, _baseline(suite), SimpleNamespace(solve=lambda _: None))


def test_global_candidate_registry_blocks_rejected_source_retries(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "evidence.db")
    registry = CandidateAttemptRegistry(ledger)
    source = b"def solve(value): return value + 1\n"
    digest = registry.begin(
        source,
        experiment_id="trial-1",
        parent_sha256="a" * 64,
        suite_sha256="b" * 64,
        seed=1,
    )
    registry.finish(
        digest,
        experiment_id="trial-1",
        status="failed",
        accepted=False,
        quality_delta=-0.25,
    )
    with pytest.raises(ValueError, match="already attempted globally"):
        registry.begin(
            source,
            experiment_id="trial-2",
            parent_sha256="a" * 64,
            suite_sha256="b" * 64,
            seed=2,
        )
    summary = registry.summary()
    assert summary.unique_candidates == 1
    assert summary.total_attempts == 2
    assert summary.duplicate_attempts == 1
    assert summary.duplicate_rate == 0.5
    assert ledger.verify() == []


def test_unfinished_candidate_attempt_survives_restart_and_fails_closed(tmp_path) -> None:
    path = tmp_path / "evidence.db"
    first = CandidateAttemptRegistry(EvidenceLedger(path))
    source = b"def solve(value): return value\n"
    first.begin(
        source,
        experiment_id="crashed-trial",
        parent_sha256="a" * 64,
        suite_sha256="b" * 64,
        seed=3,
    )
    restarted = CandidateAttemptRegistry(EvidenceLedger(path))
    with pytest.raises(ValueError, match="status=running"):
        restarted.begin(
            source,
            experiment_id="retry",
            parent_sha256="a" * 64,
            suite_sha256="b" * 64,
            seed=3,
        )


def test_search_saturation_parks_and_requires_owner_to_resume(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "evidence.db")
    controller = SearchSaturationController(ledger, stale_window_limit=2)
    first = controller.observe_window("arithmetic", "w1", ["a" * 64], 0, [0.0])
    assert not first.parked
    second = controller.observe_window("arithmetic", "w2", ["b" * 64], 0, [0.0])
    assert second.parked
    assert controller.is_parked("arithmetic")
    with pytest.raises(RuntimeError, match="parked"):
        controller.observe_window("arithmetic", "w3", ["c" * 64], 0, [0.0])
    with pytest.raises(PermissionError):
        controller.resume("arithmetic", owner_authorized=False, reason="reviewed")
    controller.resume("arithmetic", owner_authorized=True, reason="new task family added")
    assert not controller.is_parked("arithmetic")
    assert ledger.verify() == []


def test_search_saturation_resets_after_measured_improvement(tmp_path) -> None:
    controller = SearchSaturationController(
        EvidenceLedger(tmp_path / "evidence.db"), stale_window_limit=2
    )
    controller.observe_window("direction", "w1", ["a" * 64], 0, [0.0])
    improved = controller.observe_window("direction", "w2", ["b" * 64], 1, [0.2])
    assert improved.stale_windows == 0
    next_window = controller.observe_window("direction", "w3", ["c" * 64], 0, [0.0])
    assert next_window.stale_windows == 1


def test_ace_adapter_pins_source_and_imports_only_bounded_json(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "evidence.db")
    adapter = AceCurriculumAdapter(ledger)
    document = {
        "schema_version": 1,
        "source_repository": "ecooorg/Cognitive_Lab",
        "source_commit_sha": "a" * 40,
        "partition": "train",
        "suite": {
            "suite_id": "arithmetic",
            "version": "7",
            "cases": [
                {"task_id": "one", "input": 1, "expected": 2},
                {"task_id": "two", "input": 2, "expected": 3},
            ],
        },
    }
    raw = json.dumps(document, separators=(",", ":"))
    imported = adapter.import_document(
        raw, expected_sha256=hashlib.sha256(raw.encode()).hexdigest()
    )
    assert imported.suite.suite_id == "ace.train.arithmetic"
    assert imported.source_commit_sha == "a" * 40
    assert ledger.events()[-1]["event_type"] == "integration.ace.curriculum.imported"
    with pytest.raises(ValueError, match="digest mismatch"):
        adapter.import_document(raw, expected_sha256="0" * 64)
    document["source_commit_sha"] = "main"
    with pytest.raises(ValueError, match="full commit SHA"):
        adapter.import_document(document)


def test_ace_split_is_deterministic_and_input_disjoint() -> None:
    suite = TaskSuite(
        "ace.curriculum",
        "1",
        tuple(TaskCase(f"case-{i}", i, i + 1) for i in range(20)),
    )
    train_a, holdout_a = AceCurriculumAdapter.split_cases(suite, holdout_fraction=0.25)
    train_b, holdout_b = AceCurriculumAdapter.split_cases(suite, holdout_fraction=0.25)
    assert train_a.digest == train_b.digest
    assert holdout_a.digest == holdout_b.digest
    train_inputs = {json.dumps(case.input_value) for case in train_a.cases}
    holdout_inputs = {json.dumps(case.input_value) for case in holdout_a.cases}
    assert train_inputs.isdisjoint(holdout_inputs)
    assert len(train_a.cases) + len(holdout_a.cases) == len(suite.cases)
    assert not train_a.holdout
    assert holdout_a.holdout


def test_gemini_code_generator_returns_inert_hashed_proposal(tmp_path) -> None:
    source = "def solve(value):\n    return value + 1\n"
    client = SimpleNamespace(
        generate=lambda *args, **kwargs: SimpleNamespace(
            text=json.dumps({"candidate_source": source, "rationale": "Increment the input."}),
            model="gemini-test",
            key_slot="GEMINI_API_KEY_1",
            total_tokens=32,
        )
    )
    ledger = EvidenceLedger(tmp_path / "model-proposals.db")
    proposal = GeminiCodeProposalGenerator(client, ledger=ledger).generate(
        objective="Increment integers", parent_source="def solve(value): return value"
    )
    assert proposal.candidate_sha256 == hashlib.sha256(source.encode()).hexdigest()
    assert proposal.model == "gemini-test"
    assert proposal.total_tokens == 32
    event = ledger.events()[-1]
    assert event["event_type"] == "generation.model_candidate.proposed"
    assert event["payload"]["total_tokens"] == 32
    assert event["payload"]["execution_performed"] is False


@pytest.mark.parametrize(
    "source",
    [
        "import os\ndef solve(value): return value\n",
        "def solve(value): return eval(value)\n",
        "def solve(value):\n    return value.__class__\n",
        "def solve(value): return value\n\ndef helper(): return 1\n",
    ],
)
def test_gemini_code_generator_rejects_obvious_unsafe_or_ambiguous_source(source: str) -> None:
    client = SimpleNamespace(
        generate=lambda *args, **kwargs: SimpleNamespace(
            text=json.dumps({"candidate_source": source, "rationale": "test"}),
            model="gemini-test",
            key_slot="slot",
            total_tokens=1,
        )
    )
    with pytest.raises(ValueError):
        GeminiCodeProposalGenerator(client).generate(
            objective="test", parent_source="def solve(value): return value"
        )


def test_readiness_gate_is_required_to_enqueue_and_binds_proof(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "evidence.db")
    queue = ExperimentQueue(ledger)
    gate = TaskReadinessGate(ledger)
    suite = _suite()
    report, task = gate.enqueue_if_ready(
        queue,
        "ready-task",
        {"objective": "improve identity transfer"},
        suite=suite,
        baseline=_baseline(suite),
        reference=_Identity(),
        priority=4,
    )
    assert report.ready
    assert task.payload["_aether_readiness"]["suite_sha256"] == suite.digest
    assert ledger.events()[-1]["event_type"] == "research.task.enqueued_after_readiness"
    with pytest.raises(ValueError, match="share one evidence ledger"):
        TaskReadinessGate(EvidenceLedger(tmp_path / "other.db")).enqueue_if_ready(
            queue,
            "wrong-ledger",
            {},
            suite=suite,
            baseline=_baseline(suite),
            reference=_Identity(),
        )


def test_saturation_window_replay_is_idempotent_even_after_parking(tmp_path) -> None:
    controller = SearchSaturationController(
        EvidenceLedger(tmp_path / "evidence.db"), stale_window_limit=1
    )
    original = controller.observe_window("direction", "batch-1", ["a" * 64], 0, [0.0])
    replay = controller.observe_window("direction", "batch-1", ["a" * 64], 0, [0.0])
    assert original == replay
    assert replay.parked


def test_candidate_registry_backfills_repeated_legacy_comparisons(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "evidence.db")
    digest = hashlib.sha256(b"legacy").hexdigest()
    for index in range(2):
        ledger.append(
            ResearchEvent(
                event_type="evolution.candidate.compared",
                payload={
                    "candidate_sha256": digest,
                    "experiment_id": f"legacy-{index}",
                    "candidate_status": "failed",
                },
            )
        )
    summary = CandidateAttemptRegistry(ledger).summary()
    assert summary.unique_candidates == 1
    assert summary.total_attempts == 2
    assert summary.duplicate_attempts == 1


def test_progress_collector_reports_unique_outcomes_transfer_and_model_cost(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "evidence.db")
    registry = CandidateAttemptRegistry(ledger)
    source = b"def solve(value): return value - 1\n"
    digest = registry.begin(
        source,
        experiment_id="metric-trial",
        parent_sha256="a" * 64,
        suite_sha256="b" * 64,
        seed=9,
    )
    registry.finish(
        digest,
        experiment_id="metric-trial",
        status="failed",
        accepted=False,
        quality_delta=-0.2,
    )
    ledger.append(
        ResearchEvent(
            event_type="evolution.candidate.compared",
            payload={
                "candidate_sha256": digest,
                "experiment_id": "metric-trial",
                "accepted": False,
                "quality_delta": -0.2,
                "budget_seconds": 12,
            },
        )
    )
    ledger.append(
        ResearchEvent(
            event_type="learning.skill.transfer_evaluated",
            payload={
                "target_accuracy": 0.75,
                "transfer_gap": -0.25,
                "retention_accuracy": 1.0,
            },
        )
    )
    ledger.append(
        ResearchEvent(
            event_type="generation.model_candidate.proposed",
            payload={"candidate_sha256": "c" * 64, "total_tokens": 321},
        )
    )
    metrics = ResearchProgressCollector(ledger).collect()
    assert metrics.unique_candidates == 1
    assert metrics.total_attempts == 1
    assert metrics.rejected_unique_candidates == 1
    assert metrics.regressions == 1
    assert metrics.allocated_budget_seconds == 12
    assert metrics.transfer_evaluations == 1
    assert metrics.mean_transfer_accuracy == 0.75
    assert metrics.mean_transfer_gap == -0.25
    assert metrics.mean_retention_accuracy == 1.0
    assert metrics.gemini_proposal_tokens == 321


def test_ace_holdout_import_is_marked_transfer_only(tmp_path) -> None:
    adapter = AceCurriculumAdapter(EvidenceLedger(tmp_path / "ace-holdout.db"))
    imported = adapter.import_document(
        {
            "schema_version": 1,
            "source_repository": "ecooorg/Cognitive_Lab",
            "source_commit_sha": "b" * 40,
            "partition": "holdout",
            "suite": {
                "suite_id": "world-model",
                "version": "2",
                "cases": [{"task_id": "held-1", "input": 3, "expected": 4}],
            },
        }
    )
    assert imported.suite.holdout
    assert not imported.suite.protected


def test_ace_skill_file_import_uses_immutable_source_and_verified_examples(
    tmp_path, monkeypatch
) -> None:
    adapter = AceCurriculumAdapter(EvidenceLedger(tmp_path / "ace-skill.db"))
    skill = {
        "skill_id": "sum_even",
        "task_name": "sum_even",
        "task_family": "aggregate",
        "version": 1,
        "status": "verified",
        "program": "(sum (filter_even x))",
        "evidence": {"learn_status": "converged"},
        "holdout": {"accuracy": 1.0, "size": 100},
        "training_examples": [
            {"input": [2, 4], "output": 6},
            {"input": [1, 3], "output": 0},
            {"input": [-2, 5], "output": -2},
        ],
    }
    raw = json.dumps(skill, separators=(",", ":")).encode()
    source = SimpleNamespace(
        content=raw,
        sha256=hashlib.sha256(raw).hexdigest(),
    )
    monkeypatch.setattr(
        adapter.github,
        "fetch_file",
        lambda repository, path, commit: source,
    )
    imported = adapter.import_skill_file(
        "state/examples/ledger/skills/sum_even.json",
        "d" * 40,
        partition="train",
    )
    assert imported.suite.suite_id == "ace.train.sum_even"
    assert len(imported.suite.cases) == 3
    assert not imported.suite.holdout
    with pytest.raises(ValueError, match="training examples only"):
        adapter.import_skill_file(
            "state/examples/ledger/skills/sum_even.json",
            "d" * 40,
            partition="holdout",
        )
    events = adapter.ledger.events()
    assert all(
        event["payload"]["source_code_executed"] is False
        for event in events
        if event["event_type"] == "integration.ace.skill_imported"
    )


def test_readiness_gate_accepts_an_imperfect_but_completed_baseline(tmp_path) -> None:
    suite = _suite()
    baseline = _baseline(suite)
    imperfect = EvaluationReport(
        baseline.evaluator_id,
        baseline.evaluator_version,
        baseline.request,
        "failed",
        {"accuracy": 0.5},
        ("baseline mismatch",),
    )
    report = TaskReadinessGate().assess(suite, imperfect, _Identity())
    assert report.ready


def test_readiness_gate_rejects_constant_expected_outputs(tmp_path) -> None:
    suite = TaskSuite(
        "constant-output",
        "1",
        (
            TaskCase("one", 1, 0),
            TaskCase("two", 2, 0),
            TaskCase("three", 3, 0),
        ),
    )
    report = TaskReadinessGate().assess(suite, _baseline(suite), SimpleNamespace(solve=lambda _: 0))
    assert not report.ready
    assert "task suite lacks expected-output diversity" in report.reasons


def test_candidate_registry_rejects_stale_head_race(tmp_path, monkeypatch) -> None:
    ledger = EvidenceLedger(tmp_path / "race.db")
    registry = CandidateAttemptRegistry(ledger)
    original_snapshot = ledger.snapshot

    def racing_snapshot():
        events, head_seq = original_snapshot()
        ledger.append(
            ResearchEvent(
                event_type="test.concurrent_writer",
                payload={"writer": "racing"},
            )
        )
        return events, head_seq

    monkeypatch.setattr(ledger, "snapshot", racing_snapshot)
    with pytest.raises(ValueError, match="head changed"):
        registry.begin(
            b"def solve(value): return value\n",
            experiment_id="race",
            parent_sha256="a" * 64,
            suite_sha256="b" * 64,
            seed=1,
        )
    assert not any(
        event["event_type"] == "evolution.candidate.attempt.started" for event in ledger.events()
    )
