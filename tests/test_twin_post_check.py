"""A promotion stays only with Lab's answer about exactly the resulting twin."""
from __future__ import annotations

import json
import subprocess
import sys
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "scripts"), str(ROOT / "tests")]
import twin_receipts  # noqa: E402
from sync_twin_pair import renewable  # noqa: E402
from test_twin_promote import _fits, _setup  # noqa: E402
from twin_post_check import settle, tree_digest  # noqa: E402

from scripts.twin_promote import PromotionRefused, promote  # noqa: E402

NOW = datetime.now(UTC)
TWIN = "twin_revers"
PLAN = f"{TWIN}/aether/core/planner.py"


def _git(root: Path, *args: str) -> None:
    who = ["-c", "user.name=t", "-c", "user.email=t@t"]
    subprocess.run(["git", "-C", str(root), *who, *args], check=True, capture_output=True)


def _promoted(root: Path) -> tuple[dict, tuple]:
    _, proposal, static, behavior = _setup(root)
    _git(root, "init", "-q")
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "start")
    promote(root, proposal, static, behavior, _fits)
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "twin: promote a candidate Lab measured as improved [skip ci]")
    receipt = twin_receipts.pending(root, TWIN)
    assert receipt and tree_digest(root / TWIN) == receipt["candidate_tree_sha256"]
    return receipt, (proposal, static, behavior)


def _answer(receipt: dict, status: str, **changes: str) -> dict:
    later = (NOW + timedelta(hours=1)).isoformat()
    keys = ("twin", "candidate_tree_sha256")
    return {"schema": "lab-siie-post-check@1", "status": status, "judged_at": later,
            **{key: receipt[key] for key in keys}, **changes}


def _state(root: Path) -> str:
    path = next((root / twin_receipts.folder(TWIN)).glob("*.json"))
    return json.loads(path.read_text())["post_check"]


def test_a_passed_check_keeps_the_promotion(tmp_path: Path) -> None:
    receipt, _ = _promoted(tmp_path)
    assert settle(tmp_path, [_answer(receipt, "PASSED")], NOW)[0]["outcome"] == "passed"
    assert (tmp_path / PLAN).read_text() == "x = 2\n" and _state(tmp_path) == "passed"
    assert settle(tmp_path, [], NOW + timedelta(days=9)) == []


@pytest.mark.parametrize("status", ["FAILED", None])
def test_a_failed_or_missing_check_undoes_the_promotion(tmp_path: Path, status: str | None) -> None:
    receipt, _ = _promoted(tmp_path)
    answers = [_answer(receipt, "PASSED"), _answer(receipt, status)] if status else []
    result = settle(tmp_path, answers, NOW + timedelta(hours=49 if status is None else 2))
    assert result[0]["outcome"] == "rolled_back"
    assert (tmp_path / PLAN).read_text() == "x = 1\n" and _state(tmp_path) == "rolled_back"


def test_answers_about_something_else_do_not_count(tmp_path: Path) -> None:
    receipt, _ = _promoted(tmp_path)
    old = (NOW - timedelta(days=1)).isoformat()
    foreign = [
        _answer(receipt, "PASSED", candidate_tree_sha256="0" * 64),
        _answer(receipt, "PASSED", judged_at=old),
        _answer(receipt, "PASSED", schema="lab-siie-behavior-verdict@1"),
    ]
    assert settle(tmp_path, foreign, NOW + timedelta(hours=2))[0]["outcome"] == "waiting"


def test_a_waiting_twin_takes_no_other_change(tmp_path: Path) -> None:
    _, evidence = _promoted(tmp_path)
    with pytest.raises(PromotionRefused, match="post-check"):
        promote(tmp_path, *evidence, _fits)
    assert not renewable(tmp_path, TWIN, NOW + timedelta(days=30), force=True)
    settle(tmp_path, [], NOW + timedelta(days=3))
    assert renewable(tmp_path, TWIN, NOW + timedelta(days=30), force=False)
