"""Fail-closed source-code growth guard for Aether_Genesis.

Counts tracked and non-ignored untracked working-tree file bytes, excluding .git.
The main tree (excluding both canonical twins) and aggregate twin payload
are measured separately. Combined tracked source payload must remain below the 20 MiB cap.
Aether-data is
measured from its default-branch Git tree, never from GitHub's repository-size
metadata. Missing remote evidence fails closed.
"""
from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MB = 1024 * 1024
REPO_CAP = 20 * MB
DATA_CAP = 500 * MB
DATA_REPO = "ecooorg/Aether-data"


def _tracked_paths(root: Path) -> list[str]:
    result = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        cwd=root,
        check=True,
        capture_output=True,
    )
    return [p for p in result.stdout.decode("utf-8").split("\0") if p]


def _bytes(root: Path, paths: list[str]) -> int:
    total = 0
    for name in paths:
        path = root / name
        if path.is_file():
            total += path.stat().st_size
    return total


def local_sizes(root: Path = ROOT) -> dict[str, int]:
    paths = _tracked_paths(root)
    twin_paths = [
        p for p in paths
        if p == "twin_genesis" or p.startswith("twin_genesis/")
        or p == "twin_revers" or p.startswith("twin_revers/")
    ]
    main_paths = [p for p in paths if p not in twin_paths]
    return {
        "main_bytes": _bytes(root, main_paths),
        "twin_bytes": _bytes(root, twin_paths),
        "combined_bytes": _bytes(root, paths),
    }


def data_tree_bytes(token: str) -> int:
    """Count private-repository blob sizes through Git trees without cloning or fetching blobs."""
    environment = dict(os.environ, GH_TOKEN=token)
    command_timeout = 60

    def tree(endpoint: str) -> dict:
        result = subprocess.run(
            ["gh", "api", endpoint],
            check=False,
            capture_output=True,
            text=True,
            timeout=command_timeout,
            env=environment,
        )
        if result.returncode:
            raise RuntimeError(
                "Aether-data Git tree API failed: " + result.stderr.strip()[:240]
            )
        payload = json.loads(result.stdout)
        if not isinstance(payload, dict) or not isinstance(payload.get("tree"), list):
            raise RuntimeError("Aether-data Git tree response is invalid")
        return payload

    # A single recursive tree request is both exact (when not truncated) and
    # substantially cheaper than one API request for every first-level folder.
    root = tree(f"repos/{DATA_REPO}/git/trees/main?recursive=1")
    if not root.get("truncated"):
        return sum(
            int(item.get("size", 0))
            for item in root["tree"]
            if item.get("type") == "blob"
        )

    # Very large repositories can exceed GitHub's 100k-entry recursive cap.
    # Fall back to per-directory traversal only in that exceptional case.
    root = tree(f"repos/{DATA_REPO}/git/trees/main")
    total = sum(
        int(item.get("size", 0))
        for item in root["tree"]
        if item.get("type") == "blob"
    )
    for item in root["tree"]:
        if item.get("type") != "tree":
            continue
        subtree = tree(f"repos/{DATA_REPO}/git/trees/{item['sha']}?recursive=1")
        if subtree.get("truncated"):
            raise RuntimeError(
                "Aether-data subtree listing was truncated; refusing an incomplete size measurement"
            )
        total += sum(
            int(row.get("size", 0))
            for row in subtree["tree"]
            if row.get("type") == "blob"
        )
    return total


def check(root: Path = ROOT, require_data: bool = True) -> dict:
    sizes = local_sizes(root)
    reasons = []
    if sizes["combined_bytes"] > REPO_CAP:
        reasons.append(f"combined main+twin pair {sizes['combined_bytes']} bytes >= {REPO_CAP}")
    if sizes["main_bytes"] > REPO_CAP:
        reasons.append(f"main {sizes['main_bytes']} bytes >= {REPO_CAP}")
    if sizes["twin_bytes"] > REPO_CAP:
        reasons.append(f"twin {sizes['twin_bytes']} bytes >= {REPO_CAP}")
    token = os.environ.get("ECOOORG_DATA_TOKEN", "")
    data_bytes = None
    if token:
        data_bytes = data_tree_bytes(token)
        if data_bytes > DATA_CAP:
            reasons.append(f"Aether-data source tree {data_bytes} bytes >= {DATA_CAP}")
    elif require_data:
        reasons.append("ECOOORG_DATA_TOKEN missing; Aether-data limit cannot be verified")
    return {
        "ok": not reasons,
        "main_mb": round(sizes["main_bytes"] / MB, 3),
        "twin_mb": round(sizes["twin_bytes"] / MB, 3),
        "combined_mb": round(sizes["combined_bytes"] / MB, 3),
        "data_tree_mb": None if data_bytes is None else round(data_bytes / MB, 3),
        "limits_mb": {"main": 20, "twin": 20, "combined": 20, "data_tree": 300},
        "reasons": reasons,
    }


def enforce(root: Path = ROOT, require_data: bool = True) -> dict:
    state = check(root, require_data=require_data)
    print(json.dumps(state, ensure_ascii=False, sort_keys=True))
    if not state["ok"]:
        raise SystemExit(3)
    return state


if __name__ == "__main__":
    enforce()
