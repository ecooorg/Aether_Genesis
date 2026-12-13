from __future__ import annotations

from aether_genesis.evidence import EvidenceLedger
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
    assert result.experiments_scheduled == 1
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
