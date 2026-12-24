from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

from scripts.twin_promote import PromotionRefused, promote

PLAN = "aether/core/planner.py"


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def _tree(rows: dict[str, str]) -> str:
    return _sha(json.dumps(sorted(rows.items()), separators=(",", ":")))


def _setup(root: Path, path: str = PLAN):
    old, new = "x = 1\n", "x = 2\n"
    twin = root / "twin_revers"
    (twin / path).parent.mkdir(parents=True)
    (twin / path).write_text(old)
    (twin / "MANIFEST.json").write_text(json.dumps({
        "schema": "arena-twin-manifest@1", "repository": "ecooorg/Aether_Reverse",
        "source_commit": "a" * 40, "total_bytes": len(old),
        "files": [{"path": path, "bytes": len(old), "sha256": _sha(old), "base_sha256": _sha(old)}],
    }))
    proposal = {
        "schema": "sei-tree-candidate@1", "executor": "reverse", "target": "reverse",
        "twin": "twin_revers", "task_id": "T", "package_id": "P",
        "parent_tree_sha256": _tree({path: _sha(old)}),
        "candidate_tree_sha256": _tree({path: _sha(new)}),
        "changes": [{
            "operation": "update", "path": path, "parent_sha256": _sha(old), "content": new,
        }],
    }
    (root / "proposal.json").write_text(json.dumps(proposal))
    keys = ("twin", "task_id", "package_id", "parent_tree_sha256", "candidate_tree_sha256")
    bound = {key: proposal[key] for key in keys}
    static = {
        **bound, "schema": "lab-siie-independent-verdict@1", "status": "VALIDATED_FOR_SANDBOX",
    }
    behavior = {**bound, "schema": "lab-siie-behavior-verdict@1", "status": "IMPROVED"}
    return twin, root / "proposal.json", static, behavior


def _fits(**_: object) -> dict:
    return {"ok": True, "reasons": []}


def test_promotion_keeps_the_base_so_the_next_generation_carries_it(tmp_path: Path):
    twin, proposal, static, behavior = _setup(tmp_path)
    promote(tmp_path, proposal, static, behavior, _fits)
    row = json.loads((twin / "MANIFEST.json").read_text())["files"][0]
    assert (twin / PLAN).read_text() == "x = 2\n"
    assert row["sha256"] == _sha("x = 2\n") and row["base_sha256"] == _sha("x = 1\n")


def test_static_verdict_alone_is_not_enough(tmp_path: Path):
    twin, proposal, static, _ = _setup(tmp_path)
    with pytest.raises(PromotionRefused):
        promote(tmp_path, proposal, static, static, _fits)
    assert (twin / PLAN).read_text() == "x = 1\n"


def test_rewriting_a_test_is_refused(tmp_path: Path):
    _, proposal, static, behavior = _setup(tmp_path, "tests/test_plan.py")
    with pytest.raises(PromotionRefused):
        promote(tmp_path, proposal, static, behavior, _fits)


def test_failed_size_check_restores_the_twin(tmp_path: Path):
    twin, proposal, static, behavior = _setup(tmp_path)
    before = (twin / "MANIFEST.json").read_bytes()
    with pytest.raises(PromotionRefused):
        promote(tmp_path, proposal, static, behavior, lambda **_: {"ok": False, "reasons": ["big"]})
    assert (twin / PLAN).read_text() == "x = 1\n"
    assert (twin / "MANIFEST.json").read_bytes() == before
