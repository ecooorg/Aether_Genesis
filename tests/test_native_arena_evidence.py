from __future__ import annotations

import hashlib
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


def test_legacy_arena_workflow_is_retired_and_siie_intake_is_inert():
    root = Path(__file__).resolve().parents[1]
    legacy = (root / ".github" / "workflows" / "arena-patch.yml").read_text(encoding="utf-8")
    intake = (
        root / ".github" / "workflows" / "strategic-injection-intake.yml"
    ).read_text(encoding="utf-8")
    assert "RETIRED" in legacy
    assert "workflow_dispatch" in legacy
    assert "arena_target" in legacy
    assert "candidate code is never executed" in intake or "candidate_executed" in intake
    assert "scripts/arena_patch.py task" in intake
    assert "scripts/siie/apply_tree_candidate.py" in intake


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


def test_author_report_target_label_uses_exact_receiver_path():
    assert native_arena._target_label(Path("reverse/arena_target")) == "reverse/arena_target"



def test_metric_target_seed_prioritizes_lab_measured_reverse_dependencies(tmp_path):
    root = tmp_path / "twin"
    targets = [
        "aether/core/outcome_predictor.py",
        "aether/core/evolution_fitness.py",
    ]
    paths = targets + [f"aether/core/unrelated_{index}.py" for index in range(12)]
    for relative in paths:
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("# source\\n", encoding="utf-8")
    for target in targets:
        seed = native_arena._metric_target_seed(root, 37, target)
        ordered = sorted(
            paths,
            key=lambda relative: hashlib.sha256(f"{seed}:{relative}".encode()).digest(),
        )
        assert ordered[0] == target


def test_metric_target_seed_fails_closed_when_measured_module_is_missing(tmp_path):
    with pytest.raises(ValueError, match="metric_target_missing"):
        native_arena._metric_target_seed(tmp_path, 37, "aether/core/outcome_predictor.py")
