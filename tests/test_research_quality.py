from __future__ import annotations

import json

import pytest

from aether_genesis.research_quality import (
    DUPLICATE_THRESHOLD,
    assess_proposals,
    load_history,
    save_history,
)


def _proposal(
    proposal_id: str = "one",
    *,
    title: str = "Repeated seed benchmark for capability transfer",
    hypothesis: str = "If repeated seeds reduce sampling noise, transfer accuracy will improve",
    intervention: str = "Run a fixed seed matrix and compare against the single-seed baseline",
) -> dict[str, str]:
    return {
        "id": proposal_id,
        "title": title,
        "problem": "Current evaluation can overestimate transfer from one favorable seed",
        "hypothesis": hypothesis,
        "intervention": intervention,
        "test_plan": (
            "Run 30 seeds, measure accuracy, compare confidence intervals "
            "and record variance"
        ),
        "success_metric": "Accuracy improves by at least 5 percent with lower variance",
        "falsification_condition": "Reject if accuracy does not improve or variance increases",
        "risk": (
            "The larger sample budget increases runtime and may expose "
            "fixture-specific overfitting"
        ),
        "prerequisites": "A fixed benchmark suite, deterministic seed list and baseline report",
    }


def test_quality_rubric_rewards_measurable_falsifiable_experiments() -> None:
    assessed, history = assess_proposals(
        [_proposal()], [], cycle_id="cycle-1", created_at="2026-12-13T00:00:00+00:00"
    )
    assert assessed[0]["quality_score"] == 100
    assert assessed[0]["disposition"] == "novel_review"
    assert len(history) == 1
    assert assessed[0]["quality_rubric_version"] == 1


def test_history_deduplicates_exact_and_near_duplicate_proposals() -> None:
    first, history = assess_proposals(
        [_proposal()], [], cycle_id="cycle-1", created_at="2026-12-13T00:00:00+00:00"
    )
    near = _proposal(
        "near",
        title="Repeated-seed benchmark for transfer capability",
        hypothesis="If multiple seeds reduce sampling noise, transfer accuracy should improve",
        intervention="Run a fixed seed matrix and compare it with a single-seed baseline",
    )
    assessed, updated = assess_proposals(
        [_proposal("exact"), near],
        history,
        cycle_id="cycle-2",
        created_at="2026-12-14T00:00:00+00:00",
    )
    assert first[0]["disposition"] == "novel_review"
    assert assessed[0]["disposition"] == "duplicate"
    assert assessed[0]["duplicate_similarity"] == 1.0
    assert assessed[1]["disposition"] == "duplicate"
    assert assessed[1]["duplicate_similarity"] >= DUPLICATE_THRESHOLD
    assert len(updated) == 1


def test_history_round_trip_and_malformed_history_fails_closed(tmp_path) -> None:
    _, history = assess_proposals(
        [_proposal()], [], cycle_id="cycle-1", created_at="2026-12-13T00:00:00+00:00"
    )
    path = tmp_path / "history.json"
    save_history(path, history)
    assert load_history(path) == history
    path.write_text(json.dumps({"schema_version": 999, "entries": []}), encoding="utf-8")
    with pytest.raises(ValueError, match="unsupported schema"):
        load_history(path)


def test_history_rejects_malformed_entries(tmp_path) -> None:
    path = tmp_path / "history.json"
    path.write_text(json.dumps({"schema_version": 1, "entries": [{"fingerprint": "bad"}]}))
    with pytest.raises(ValueError, match="failed validation"):
        load_history(path)
