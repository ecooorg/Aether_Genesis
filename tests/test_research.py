from __future__ import annotations

from aether_genesis.benchmark import DeterministicEvaluator
from aether_genesis.evaluation import EvaluationReport, EvaluationRequest
from aether_genesis.evidence import EvidenceLedger
from aether_genesis.fixtures import identity_suite
from aether_genesis.observation import Observation, SelfObservation
from aether_genesis.research import ResearchOrchestrator


def test_research_cycle_generates_goals_hypotheses_and_proposals(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "events.sqlite3")
    observer = SelfObservation(ledger)
    for index in range(3):
        observer.record(Observation("planning", "failure", 0.2, f"exp-{index}", {}))
    result = ResearchOrchestrator(ledger).run_cycle(["planning"])
    assert result.gaps_detected == 1
    assert result.goals_created == 1
    assert result.hypotheses_created == 3
    assert result.experiments_proposed == 3
    assert result.experiments_scheduled == 3
    assert ledger.verify() == []
    event_types = [event["event_type"] for event in ledger.events()]
    assert "research.goal.proposed" in event_types
    assert "research.hypothesis.proposed" in event_types
    assert "research.experiment.proposed" in event_types


def test_research_cycle_does_not_propose_without_evidence(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "events.sqlite3")
    result = ResearchOrchestrator(ledger).run_cycle(["unknown"])
    assert result.gaps_detected == 0
    assert result.experiments_proposed == 0
    assert result.experiments_scheduled == 0


def test_independent_evaluation_becomes_next_cycle_observation(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "events.sqlite3")
    orchestrator = ResearchOrchestrator(ledger)
    suite = identity_suite()
    request = EvaluationRequest(
        candidate_sha256="a" * 64,
        task_set_id=suite.suite_id,
        task_set_version=suite.version,
        seed=11,
        protected_suite_version="1",
        budget_seconds=5,
    )

    class Candidate:
        candidate_sha256 = "a" * 64

        def solve(self, value):
            return value

    report = DeterministicEvaluator().evaluate(request, Candidate(), suite)
    orchestrator.ingest_evaluation("identity", "exp-feedback-1", report)
    summary = orchestrator.observations.summary("identity")
    assert summary["observations"] == 1
    assert summary["successes"] == 1
    assert summary["mean_score"] == 1.0
    recorded = orchestrator.observations.observations("identity")[0]
    assert recorded["context"]["evaluator_version"] == "1.0"
    assert recorded["context"]["evaluation_status"] == "passed"
    assert recorded["context"]["metrics"]["accuracy"] == 1.0


def test_research_cycle_is_idempotent_until_new_evidence_arrives(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "events.sqlite3")
    observer = SelfObservation(ledger)
    for index in range(3):
        observer.record(Observation("memory", "failure", 0.1, f"exp-{index}", {}))
    orchestrator = ResearchOrchestrator(ledger)
    first = orchestrator.run_cycle(["memory"])
    repeated = orchestrator.run_cycle(["memory"])
    assert first.goals_created == 1
    assert repeated.gaps_detected == 1
    assert repeated.goals_created == 0
    observer.record(Observation("memory", "failure", 0.2, "exp-new", {}))
    changed = orchestrator.run_cycle(["memory"])
    assert changed.goals_created == 1


def test_successful_report_without_accuracy_is_not_observation(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "events.sqlite3")
    orchestrator = ResearchOrchestrator(ledger)
    request = EvaluationRequest(
        candidate_sha256="a" * 64,
        task_set_id="fixture",
        task_set_version="1",
        seed=1,
        protected_suite_version="1",
        budget_seconds=5,
    )
    report = EvaluationReport(
        evaluator_id="independent",
        evaluator_version="1",
        request=request,
        status="passed",
    )
    try:
        orchestrator.ingest_evaluation("reasoning", "exp-no-score", report)
    except ValueError as exc:
        assert "accuracy" in str(exc)
    else:
        raise AssertionError("unmeasured success must not enter observations")
