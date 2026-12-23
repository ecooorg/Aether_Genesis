from __future__ import annotations

import hashlib
import json
from pathlib import Path

from scripts import twin_apply


def _twin(root: Path) -> None:
    root.mkdir()
    source = root / "module.py"
    source.write_text("VALUE = 1\n", encoding="utf-8")
    data = source.read_bytes()
    (root / "MANIFEST.json").write_text(
        json.dumps({
            "files": [{
                "path": "module.py",
                "bytes": len(data),
                "sha256": hashlib.sha256(data).hexdigest(),
            }],
            "total_bytes": len(data),
        }),
        encoding="utf-8",
    )


def test_reverse_twin_apply_updates_manifest_on_isolated_copy(tmp_path, monkeypatch):
    twin = tmp_path / "twin"
    _twin(twin)
    monkeypatch.setattr(
        twin_apply, "check",
        lambda require_data=False: {"ok": True, "reasons": []},
    )
    patch = {
        "schema": "arena-patch@1",
        "twin": "aether_reverse",
        "edits": [{"path": "module.py", "find": "VALUE = 1", "replace": "VALUE = 2"}],
    }
    assert twin_apply.apply_edits(twin, patch, "aether_reverse") is None
    assert (twin / "module.py").read_text(encoding="utf-8") == "VALUE = 2\n"
    manifest = json.loads((twin / "MANIFEST.json").read_text(encoding="utf-8"))
    assert manifest["files"][0]["sha256"] == hashlib.sha256(
        (twin / "module.py").read_bytes()
    ).hexdigest()


def test_reverse_twin_apply_rolls_back_exact_tree_when_size_guard_fails(tmp_path, monkeypatch):
    twin = tmp_path / "twin"
    _twin(twin)
    before = {
        path.relative_to(twin).as_posix(): path.read_bytes()
        for path in twin.iterdir()
    }
    monkeypatch.setattr(
        twin_apply, "check",
        lambda require_data=False: {"ok": False, "reasons": ["limit"]},
    )
    patch = {
        "schema": "arena-patch@1",
        "twin": "aether_reverse",
        "edits": [{"path": "module.py", "find": "VALUE = 1", "replace": "VALUE = 2"}],
    }
    result = twin_apply.apply_edits(twin, patch, "aether_reverse")
    assert result.startswith("size_guard_rollback:")
    after = {
        path.relative_to(twin).as_posix(): path.read_bytes()
        for path in twin.iterdir()
    }
    assert after == before
