from __future__ import annotations

import math

import pytest

from aether_genesis.evidence import EvidenceLedger
from aether_genesis.scheduler import BudgetScheduler, ScheduledExperiment


def test_scheduler_respects_total_budget_and_is_deterministic(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "events.sqlite3")
    scheduler = BudgetScheduler(ledger)
    proposals = [
        ScheduledExperiment("slow", priority=2, budget_seconds=8),
        ScheduledExperiment("best", priority=10, budget_seconds=5),
        ScheduledExperiment("cheap", priority=4, budget_seconds=3),
    ]
    first = scheduler.schedule(proposals, total_budget_seconds=8, max_experiments=2)
    assert [item.experiment_id for item in first] == ["best", "cheap"]
    assert sum(item.budget_seconds for item in first) <= 8
    assert ledger.verify() == []


def test_scheduler_rejects_non_finite_priority() -> None:
    with pytest.raises(ValueError, match="finite"):
        ScheduledExperiment("bad", priority=math.nan, budget_seconds=1)
