"""Fail-closed source-code growth guard for Aether_Genesis.

Counts tracked and non-ignored untracked working-tree file bytes, excluding .git.
The main tree (excluding both canonical twins) and aggregate twin payload are measured separately; their combined
tracked source payload must remain below the 20 MiB hard cap. Aether-data is
measured from its default-branch Git tree, never from GitHub's repository-size
metadata. Missing remote evidence fails closed.
"""
from __future__ import annotations

import json
import os
import subprocess
import urllib.request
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
    """Count private-repository blob sizes without downloading blob contents."""
    import time
    from urllib.error import HTTPError

    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
    }

    def fetch(tree_id: str, recursive: bool) -> dict:
        suffix = "?recursive=1" if recursive else ""
        request = urllib.request.Request(
            f"https://api.github.com/repos/{DATA_REPO}/git/trees/{tree_id}{suffix}",
            headers=headers,
        )
        for attempt in range(4):
            try:
                with urllib.request.urlopen(request, timeout=30) as response:
                    return json.load(response)
            except HTTPError as error:
                if error.code not in {403, 429} or attempt == 3:
                    raise
                reset = error.headers.get("X-RateLimit-Reset")
                delay = min(30, max(2, int(reset) - int(time.time()))) if reset else 3 * (attempt + 1)
                time.sleep(delay)
        raise RuntimeError("Aether-data Git tree request exhausted retries")

    repo_request = urllib.request.Request(
        f"https://api.github.com/repos/{DATA_REPO}", headers=headers,
    )
    with urllib.request.urlopen(repo_request, timeout=30) as response:
        repository = json.load(response)
    branch_request = urllib.request.Request(
        f"https://api.github.com/repos/{DATA_REPO}/branches/{repository['default_branch']}",
        headers=headers,
    )
    with urllib.request.urlopen(branch_request, timeout=30) as response:
        commit_sha = json.load(response)["commit"]["sha"]
    commit_request = urllib.request.Request(
        f"https://api.github.com/repos/{DATA_REPO}/git/commits/{commit_sha}",
        headers=headers,
    )
    with urllib.request.urlopen(commit_request, timeout=30) as response:
        root_tree = json.load(response)["tree"]["sha"]

    def walk(tree_id: str, depth: int = 0) -> int:
        if depth > 64:
            raise RuntimeError("Aether-data tree nesting exceeds safe limit")
        recursive_tree = fetch(tree_id, True)
        if not recursive_tree.get("truncated"):
            return sum(
                int(item.get("size", 0))
                for item in recursive_tree.get("tree", [])
                if item.get("type") == "blob"
            )
        # Split only truncated subtrees; this avoids a request for every directory.
        shallow_tree = fetch(tree_id, False)
        if shallow_tree.get("truncated"):
            raise RuntimeError("Aether-data directory itself exceeds GitHub tree API limit")
        total = 0
        for item in shallow_tree.get("tree", []):
            if item.get("type") == "blob":
                total += int(item.get("size", 0))
            elif item.get("type") == "tree":
                total += walk(item["sha"], depth + 1)
        return total

    return walk(root_tree)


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
