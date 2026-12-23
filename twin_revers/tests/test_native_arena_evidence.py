from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import native_arena  # noqa: E402


class _Runner:
    @staticmethod
    def evaluator_provenance():
        return {"evaluator_revision": "b" * 40, "evaluator_version": "0.14.18"}


def test_author_report_binds_source_and_lab_evaluator_revisions(monkeypatch):
    monkeypatch.setenv("GITHUB_SHA", "a" * 40)
    assert native_arena._evaluator_evidence(_Runner()) == {
        "source_commit": "a" * 40,
        "evaluator_revision": "b" * 40,
        "evaluator_version": "0.14.18",
    }


def test_author_report_fails_closed_without_source_sha(monkeypatch):
    monkeypatch.delenv("GITHUB_SHA", raising=False)
    with pytest.raises(RuntimeError, match="source_commit_missing_or_invalid"):
        native_arena._evaluator_evidence(_Runner())


def test_author_report_fails_closed_without_lab_evaluator_provenance(monkeypatch):
    monkeypatch.setenv("GITHUB_SHA", "a" * 40)

    class MissingProvenance:
        @staticmethod
        def evaluator_provenance():
            return {"evaluator_revision": "bad", "evaluator_version": ""}

    with pytest.raises(RuntimeError, match="lab_evaluator_provenance_invalid"):
        native_arena._evaluator_evidence(MissingProvenance())


def test_single_edit_expands_context_until_repeated_literal_is_unique():
    before = "limit = 9\\nfallback = 9\\n"
    after = "limit = 10\\nfallback = 9\\n"
    edit = native_arena._single_edit(before, after)
    assert edit is not None
    assert before.count(edit["find"]) == 1
    assert before.replace(edit["find"], edit["replace"], 1) == after


def test_single_edit_fails_closed_when_unique_context_exceeds_limit():
    before = "a" * 20000
    after = "b" + "a" * 19999
    assert native_arena._single_edit(before, after) is None


def test_cross_evolution_objective_binds_seed_and_two_stream_threshold():
    expected_effect, risks = native_arena._cross_evolution_objective(0.005052, 12345)
    assert "hidden-anchor" in expected_effect
    assert "fresh-set" in expected_effect
    assert "0.010104" in expected_effect
    assert "12345" in expected_effect
    assert "per-stream minimum gain threshold: 0.010104" in risks


def test_cross_evolution_intervention_is_target_causal():
    intervention = native_arena._cross_evolution_intervention()
    assert "selected source file" in intervention
    assert "directly influences parent selection" in intervention
    assert "Do not change unrelated files" in intervention


def test_author_report_target_label_uses_exact_receiver_path():
    assert native_arena._target_label(Path("twin_genesis")) == "twin_genesis"



def test_targeted_candidate_plan_repeats_only_lab_measured_parent_selector():
    plan = native_arena._targeted_candidate_plan(500, 8)
    assert len(plan) == 8
    assert [row["search_seed"] for row in plan] == list(range(500, 508))
    assert {row["target"] for row in plan} == {native_arena.PARENT_SELECTION_TARGET}
    assert all(row["max_files"] == 1 for row in plan)


def test_targeted_candidate_plan_rejects_unbounded_requests():
    with pytest.raises(ValueError, match="invalid_targeted_candidate_plan"):
        native_arena._targeted_candidate_plan(500, 9)
