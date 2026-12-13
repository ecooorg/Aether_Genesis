from __future__ import annotations

import pytest

from aether_genesis.evidence import EvidenceLedger
from aether_genesis.experiments import ExperimentRegistry, ExperimentSpec


def spec() -> ExperimentSpec:
    return ExperimentSpec(
        experiment_id="exp-001",
        objective="improve held-out accuracy",
        config_sha256="a" * 64,
        seed=7,
        budget_seconds=20,
    )


def test_experiment_lifecycle_is_rebuilt_from_ledger(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "evidence.sqlite3")
    registry = ExperimentRegistry(ledger)
    registry.create(spec())
    assert registry.status("exp-001") == "proposed"
    registry.start("exp-001")
    assert registry.status("exp-001") == "running"
    registry.finish(
        "exp-001",
        status="passed",
        evaluator_version="independent-v1",
        metrics={"accuracy": 1.0},
    )
    assert registry.status("exp-001") == "passed"
    assert ledger.verify() == []


def test_experiment_cannot_skip_lifecycle_states(tmp_path) -> None:
    registry = ExperimentRegistry(EvidenceLedger(tmp_path / "evidence.sqlite3"))
    with pytest.raises(ValueError, match="only a proposed"):
        registry.start("missing")


def test_passed_experiment_requires_evaluator_version(tmp_path) -> None:
    registry = ExperimentRegistry(EvidenceLedger(tmp_path / "evidence.sqlite3"))
    registry.create(spec())
    registry.start("exp-001")
    with pytest.raises(ValueError, match="evaluator version"):
        registry.finish(
            "exp-001",
            status="passed",
            evaluator_version=None,
            metrics={"accuracy": 1.0},
        )


def test_stale_ledger_head_rejects_transition(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "evidence.sqlite3")
    registry = ExperimentRegistry(ledger)
    registry.create(spec())
    history, observed_head = registry._snapshot("exp-001")
    assert registry._status(history) == "proposed"
    from aether_genesis.contracts import ResearchEvent

    ledger.append(ResearchEvent(event_type="observation", payload={"source": "other-writer"}))
    with pytest.raises(ValueError, match="head changed"):
        ledger.append(
            ResearchEvent(event_type="experiment.started", payload={"experiment_id": "exp-001"}),
            expected_head_seq=observed_head,
        )
