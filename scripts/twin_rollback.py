#!/usr/bin/env python3
"""Undo one promotion of a twin: put back exactly the files that promotion changed.

Refuses when a file has changed since, when the commit is not a promotion, or when it touched
anything outside the twins. Later promotions of other files stay.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts")]
import twin_receipts  # noqa: E402

TWINS = ("twin_genesis", "twin_revers")
SUBJECT = "twin: promote"


class RollbackRefused(ValueError):
    pass


def _git(root: Path, *args: str) -> bytes:
    return subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True).stdout


def _at(root: Path, commit: str, path: str) -> bytes | None:
    done = subprocess.run(
        ["git", "-C", str(root), "show", f"{commit}:{path}"], check=False, capture_output=True,
    )
    return done.stdout if done.returncode == 0 else None


def rollback(root: Path, commit: str, reason: str = "rolled back by hand") -> dict:
    if not _git(root, "log", "-1", "--format=%s", commit).decode().startswith(SUBJECT):
        raise RollbackRefused("the commit is not a twin promotion")
    names = _git(root, "diff", "--name-only", f"{commit}^", commit).decode().split()
    receipts = tuple(twin_receipts.folder(twin) for twin in TWINS)
    names = [name for name in names if not name.startswith(receipts)]
    twins = {name.split("/", 1)[0] for name in names}
    if len(twins) != 1 or not twins <= set(TWINS):
        raise RollbackRefused("a promotion changes exactly one twin and nothing else")
    twin = twins.pop()
    files = [name for name in names if name != f"{twin}/MANIFEST.json"]
    if not files or any((root / n).read_bytes() != _at(root, commit, n) for n in files):
        raise RollbackRefused("a promoted file has changed since; roll back the later change first")
    path = root / twin / "MANIFEST.json"
    manifest = json.loads(path.read_text(encoding="utf-8"))
    promoted = json.loads(_at(root, commit, f"{twin}/MANIFEST.json") or b"{}")
    before = json.loads(_at(root, f"{commit}^", f"{twin}/MANIFEST.json") or b"{}")
    rows = {row["path"]: row for row in manifest["files"]}
    old = {row["path"]: row for row in before["files"]}
    for name in files:
        relative, data = name.split("/", 1)[1], _at(root, f"{commit}^", name)
        if data is None:
            (root / name).unlink()
            del rows[relative]
        else:
            (root / name).write_bytes(data)
            rows[relative] = old[relative]
    for relative, row in rows.items():
        if hashlib.sha256((root / twin / relative).read_bytes()).hexdigest() != row["sha256"]:
            raise RollbackRefused(f"manifest does not match after the rollback: {relative}")
    manifest["files"] = [rows[key] for key in sorted(rows)]
    manifest["total_bytes"] = sum(row["bytes"] for row in manifest["files"])
    path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    listed = sorted((row["path"], row["sha256"]) for row in promoted["files"])
    tree = hashlib.sha256(json.dumps(listed, separators=(",", ":")).encode()).hexdigest()
    twin_receipts.close(root, twin, tree, "rolled_back", reason)
    return {"status": "rolled_back", "twin": twin, "commit": commit, "files": files}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--commit", required=True)
    print(json.dumps(rollback(ROOT, parser.parse_args().commit), sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
