"""Fail-closed source-code growth guard for Aether_Genesis.

Counts tracked and non-ignored untracked working-tree file bytes, excluding .git.
The main tree (excluding both canonical twins) and aggregate twin payload
are measured separately. Combined tracked source payload must remain below the 20 MiB cap.
Aether-data is
measured from its default-branch Git tree, never from GitHub's repository-size
metadata. Missing remote evidence fails closed.
"""
from __future__ import annotations

import base64
import json
import os
import subprocess
import tempfile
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
    """Count private-repository blob sizes from Git tree objects, without REST API quota."""
    basic = base64.b64encode(f"x-access-token:{token}".encode()).decode("ascii")
    environment = dict(
        os.environ,
        GIT_TERMINAL_PROMPT="0",
        GIT_CONFIG_COUNT="1",
        GIT_CONFIG_KEY_0="http.https://github.com/.extraheader",
        GIT_CONFIG_VALUE_0=f"AUTHORIZATION: basic {basic}",
    )
    with tempfile.TemporaryDirectory(prefix="aether-data-size-") as temporary:
        checkout = Path(temporary) / "data"
        try:
            subprocess.run(
                [
                    "git", "clone", "--quiet", "--depth=1",
                    "--no-checkout", f"https://github.com/{DATA_REPO}.git", str(checkout),
                ],
                check=True,
                capture_output=True,
                timeout=120,
                env=environment,
            )
            listing = subprocess.run(
                ["git", "-C", str(checkout), "ls-tree", "-r", "-l", "-z", "origin/main"],
                check=True,
                capture_output=True,
                timeout=120,
                env=environment,
            ).stdout
        except (OSError, subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
            raise RuntimeError(
                "Aether-data Git tree could not be read through authenticated Git: "
                + type(exc).__name__
            ) from None

    total = 0
    for record in listing.decode("utf-8").split("\0"):
        if not record:
            continue
        tab = record.find("\t")
        if tab < 0:
            raise RuntimeError("Aether-data Git tree returned a malformed entry")
        fields = record[:tab].split(" ")
        if len(fields) < 3:
            raise RuntimeError("Aether-data Git tree returned an invalid object record")
        _, object_type, _ = fields[:3]
        if object_type != "blob":
            continue
        if len(fields) != 4:
            raise RuntimeError("Aether-data Git tree returned an invalid blob record")
        try:
            total += int(fields[3])
        except ValueError:
            raise RuntimeError("Aether-data Git tree returned an invalid blob size") from None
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
