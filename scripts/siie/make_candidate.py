#!/usr/bin/env python3
"""Turn a reviewed patch into the same inert twin candidate that strategic intake produces.

The patch is applied to a scratch copy of the twin, never to the twin itself. The result is a
``sei-tree-candidate@1`` proposal; ``apply_tree_candidate.prepare`` then builds the snapshot
for Lab.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "scripts" / "siie")]
from apply_tree_candidate import digest, prepare, tree_digest  # noqa: E402

TARGETS = {"twin_genesis": "genesis", "twin_revers": "reverse"}


def make_proposal(root: Path, twin: str, patch: Path, task_id: str, executor: str) -> dict:
    manifest = json.loads((root / twin / "MANIFEST.json").read_text(encoding="utf-8"))
    parent = {row["path"]: row["sha256"] for row in manifest["files"]}
    with tempfile.TemporaryDirectory() as tmp:
        copy = Path(tmp) / twin
        shutil.copytree(root / twin, copy)
        subprocess.run(["git", "init", "-q"], cwd=copy, check=True)
        subprocess.run(
            ["git", "apply", "--whitespace=nowarn", str(patch.resolve())], cwd=copy, check=True
        )
        shutil.rmtree(copy / ".git")
        now = {
            path.relative_to(copy).as_posix(): path.read_bytes()
            for path in copy.rglob("*")
            if path.is_file()
        }
    changes = []
    for name in sorted(set(parent) | set(now)):
        data = now.get(name)
        if name in ("MANIFEST.json", "README.md") and name not in parent:
            continue  # written by the snapshot publisher, not part of the twin's tree
        if data is None:
            raise ValueError(f"patch_deletes_a_file:{name}")
        if parent.get(name) == digest(data):
            continue
        changes.append(
            {
                "operation": "update" if name in parent else "create",
                "path": name,
                "parent_sha256": parent.get(name),
                "candidate_sha256": digest(data),
                "content": data.decode("utf-8"),
            }
        )
    if not changes:
        raise ValueError("patch_changes_nothing")
    tree = {**parent, **{change["path"]: change["candidate_sha256"] for change in changes}}
    return {
        "schema": "sei-tree-candidate@1",
        "executor": executor,
        "target": TARGETS[twin],
        "twin": twin,
        "package_id": "REVIEWED-PATCH-" + hashlib.sha256(patch.read_bytes()).hexdigest()[:12],
        "task_id": task_id,
        "rationale": f"Reviewed patch {patch.name}",
        "parent_tree_sha256": tree_digest(parent),
        "candidate_tree_sha256": tree_digest(tree),
        "changes": changes,
        "trust": {
            "candidate_executed": False,
            "independent_lab_review_required": True,
            "live_source_modified": False,
            "promotion": False,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--twin", choices=sorted(TARGETS), required=True)
    parser.add_argument("--patch", type=Path, required=True)
    parser.add_argument("--executor", choices=("genesis", "reverse"), required=True)
    args = parser.parse_args()
    task_id = args.patch.stem
    proposal = make_proposal(ROOT, args.twin, args.patch, task_id, args.executor)
    path = ROOT / "out/sei-proposals" / f"{task_id}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(proposal, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    result = prepare(path, ROOT, ROOT / "artifacts/siie-candidates" / task_id, args.executor)
    print(json.dumps({**result, "candidate_root": None, "task_id": task_id}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
