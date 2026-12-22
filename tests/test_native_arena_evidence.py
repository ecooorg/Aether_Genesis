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


def test_author_workflow_checks_out_lab_evaluator_version_source():
    workflow = Path(__file__).resolve().parents[1] / ".github" / "workflows" / "arena-patch.yml"
    assert "polygon" in workflow.read_text(encoding="utf-8")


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
