from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

import pytest

from scripts.siie.apply_tree_candidate import prepare
from scripts.siie.make_candidate import make_proposal
from scripts.twin_rollback import RollbackRefused, rollback

PATCH = """--- a/scripts/a.py
+++ b/scripts/a.py
@@ -1 +1 @@
-x = 1
+x = 2
--- /dev/null
+++ b/scripts/new.py
@@ -0,0 +1 @@
+y = 1
"""


def _git(root: Path, *args: str) -> str:
    who = ["-c", "user.name=t", "-c", "user.email=t@t"]
    return subprocess.run(
        ["git", "-C", str(root), *who, *args],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


def _write(root: Path, files: dict[str, str]) -> None:
    rows = []
    for name, text in sorted(files.items()):
        path = root / "twin_genesis" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        sha = hashlib.sha256(text.encode()).hexdigest()
        rows.append({"path": name, "bytes": len(text), "sha256": sha, "base_sha256": sha})
    (root / "twin_genesis/MANIFEST.json").write_text(
        json.dumps(
            {
                "schema": "arena-twin-manifest@1",
                "repository": "ecooorg/Aether_Genesis",
                "source_commit": "a" * 40,
                "total_bytes": sum(row["bytes"] for row in rows),
                "files": rows,
            }
        )
    )


def _repo(root: Path) -> str:
    _git(root, "init", "-q")
    _write(root, {"scripts/a.py": "x = 1\n", "scripts/b.py": "b = 1\n"})
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "start")
    _write(
        root, {"scripts/a.py": "x = 2\n", "scripts/b.py": "b = 1\n", "scripts/new.py": "y = 1\n"}
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "twin: promote a candidate Lab measured as improved [skip ci]")
    return _git(root, "rev-parse", "HEAD")


def test_rollback_restores_the_files_and_the_manifest(tmp_path: Path) -> None:
    commit = _repo(tmp_path)
    result = rollback(tmp_path, commit)
    twin = tmp_path / "twin_genesis"
    manifest = json.loads((twin / "MANIFEST.json").read_text())
    assert result["status"] == "rolled_back"
    assert (twin / "scripts/a.py").read_text() == "x = 1\n"
    assert not (twin / "scripts/new.py").exists()
    assert [row["path"] for row in manifest["files"]] == ["scripts/a.py", "scripts/b.py"]
    assert manifest["total_bytes"] == 12


def test_rollback_refuses_other_commits_and_later_changes(tmp_path: Path) -> None:
    commit = _repo(tmp_path)
    with pytest.raises(RollbackRefused):
        rollback(tmp_path, f"{commit}^")
    (tmp_path / "twin_genesis/scripts/a.py").write_text("x = 3\n")
    with pytest.raises(RollbackRefused):
        rollback(tmp_path, commit)
    assert (tmp_path / "twin_genesis/scripts/a.py").read_text() == "x = 3\n"


def test_a_patch_becomes_a_candidate_without_touching_the_twin(tmp_path: Path) -> None:
    _write(tmp_path, {"scripts/a.py": "x = 1\n", "scripts/b.py": "b = 1\n"})
    patch = tmp_path / "better.patch"
    patch.write_text(PATCH)
    proposal = make_proposal(tmp_path, "twin_genesis", patch, "better", "genesis")
    path = tmp_path / "proposal.json"
    path.write_text(json.dumps(proposal))
    target = tmp_path / "artifacts/siie-candidates/better"
    assert prepare(path, tmp_path, target, "genesis")["status"] == "candidate_snapshot_prepared"
    assert (target / "scripts/a.py").read_text() == "x = 2\n"
    assert (tmp_path / "twin_genesis/scripts/a.py").read_text() == "x = 1\n"
    assert [c["operation"] for c in proposal["changes"]] == ["update", "create"]
