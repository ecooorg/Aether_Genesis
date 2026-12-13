from __future__ import annotations

import pytest

from aether_genesis.evidence import EvidenceLedger
from aether_genesis.meta_learning import (
    MetaLearningEngine,
    StrategyOutcome,
    StrategySummary,
)


def _outcome(
    experiment_id: str,
    strategy_id: str,
    seed: int,
    score: float | None,
    *,
    status: str = "passed",
    task_family: str = "arithmetic",
    cost: float = 2.0,
) -> StrategyOutcome:
    return StrategyOutcome(
        experiment_id=experiment_id,
        strategy_id=strategy_id,
        task_family=task_family,
        task_suite_version="v1",
        seed=seed,
        status=status,
        score=score,
        cost_seconds=cost,
        evaluator_version="checker-1",
    )


def test_strategy_outcomes_are_retrievable_and_incomplete_runs_are_excluded(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "meta.sqlite3")
    engine = MetaLearningEngine(ledger)
    engine.record_outcome(_outcome("a1", "adaptive", 1, 0.9))
    engine.record_outcome(_outcome("a2", "adaptive", 2, 0.7, status="failed", cost=4.0))
    engine.record_outcome(
        _outcome("a3", "adaptive", 3, None, status="inconclusive", cost=1.0)
    )
    retrieved = engine.retrieve_experiences("arithmetic", strategy_id="adaptive")
    summary = engine.summarize_strategy("adaptive", "arithmetic")
    assert len(retrieved) == 3
    assert summary.sample_count == 2
    assert summary.mean_score == pytest.approx(0.8)
    assert summary.success_rate == pytest.approx(0.5)
    assert summary.mean_cost_seconds == pytest.approx(7 / 3)
    assert ledger.verify() == []


def test_adaptive_budget_is_bounded_and_samples_each_feasible_strategy(tmp_path) -> None:
    engine = MetaLearningEngine(EvidenceLedger(tmp_path / "meta.sqlite3"))
    summaries = [
        StrategySummary("adaptive", "math", 0, 0.5, 0.5, 1.0),
        StrategySummary("fixed", "math", 12, 0.8, 0.8, 2.0),
    ]
    allocations = engine.allocate_budget(
        summaries,
        total_budget_seconds=12,
        max_experiments=6,
        exploration_weight=0.5,
    )
    assert {item.strategy_id for item in allocations} == {"adaptive", "fixed"}
    assert sum(item.experiments for item in allocations) <= 6
    assert sum(item.estimated_seconds for item in allocations) <= 12
    assert any(
        event["event_type"] == "meta.strategy.budget_allocated"
        for event in engine.ledger.events()
    )


def test_strategy_variants_change_parameters_not_trusted_source(tmp_path) -> None:
    engine = MetaLearningEngine(EvidenceLedger(tmp_path / "meta.sqlite3"))
    variants = engine.propose_strategy_variants(
        "ucb-parent", current_exploration_weight=0.5
    )
    assert {item.exploration_weight for item in variants} == {0.0, 0.25, 1.0, 1.5}
    event = engine.ledger.events()[-1]
    assert event["payload"]["source_code_modified"] is False


def test_matched_ablation_compares_paired_seeds_and_records_delta(tmp_path) -> None:
    engine = MetaLearningEngine(EvidenceLedger(tmp_path / "meta.sqlite3"))
    adaptive = [
        _outcome("a1", "adaptive", 1, 0.9),
        _outcome("a2", "adaptive", 2, 0.8),
        _outcome("a3", "adaptive", 3, 0.9),
    ]
    fixed = [
        _outcome("f1", "fixed", 1, 0.7),
        _outcome("f2", "fixed", 2, 0.8),
        _outcome("f3", "fixed", 3, 0.7),
    ]
    for outcome in adaptive + fixed:
        engine.record_outcome(outcome)
    report = engine.compare_matched(adaptive, fixed)
    assert report.mean_score_delta == pytest.approx(0.1333333)
    assert report.paired_win_rate == pytest.approx(2 / 3)
    assert report.seeds == (1, 2, 3)
    assert engine.ledger.events()[-1]["event_type"] == "meta.strategy.ablation.completed"


def test_matched_ablation_rejects_unpaired_seeds(tmp_path) -> None:
    engine = MetaLearningEngine(EvidenceLedger(tmp_path / "meta.sqlite3"))
    adaptive = _outcome("a1", "adaptive", 1, 0.9)
    fixed = _outcome("f2", "fixed", 2, 0.8)
    engine.record_outcome(adaptive)
    engine.record_outcome(fixed)
    with pytest.raises(ValueError, match="same seed set"):
        engine.compare_matched([adaptive], [fixed])


def test_incomplete_strategy_outcome_cannot_claim_a_score() -> None:
    with pytest.raises(ValueError, match="cannot contribute a score"):
        _outcome("timeout", "adaptive", 1, 0.5, status="timed_out")


def test_outcome_rejects_invalid_score_and_cost() -> None:
    with pytest.raises(ValueError, match="score in"):
        _outcome("bad", "adaptive", 1, 1.2)
    with pytest.raises(ValueError, match="cost"):
        _outcome("bad-cost", "adaptive", 1, 0.5, cost=0)
