"""Fail-closed source payload size gate for Genesis main and twin."""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

from source_size_guard import check

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config" / "size-limits.json"
TITLE = "Aether paused: source payload size limit reached"


def limits() -> dict[str, float]:
    values = {"repo_mb": 20.0, "data_repo_mb": 200.0}
    if CONFIG.is_file():
        try:
            configured = json.loads(CONFIG.read_text(encoding="utf-8"))
            for key in values:
                candidate = configured.get(key)
                if isinstance(candidate, (int, float)) and candidate > 0:
                    values[key] = min(float(candidate), values[key])
        except (OSError, ValueError):
            pass
    return values


def tracked_mb() -> float:
    result = subprocess.run(
        ["git", "ls-files", "--cached", "-z"],
        cwd=ROOT,
        check=True,
        capture_output=True,
    )
    total = 0
    for name in result.stdout.decode("utf-8").split("\\0"):
        if not name or name.startswith("data/"):
            continue
        file_path = ROOT / name
        if file_path.is_file():
            total += file_path.stat().st_size
    return total / (1024 * 1024)


def status() -> dict:
    state = check(ROOT, require_data=True)
    configured = limits()
    repo_size = tracked_mb()
    paused = not state["ok"] or repo_size > configured["repo_mb"]
    return {
        **state,
        "repo_mb": repo_size,
        "limits": configured,
        "paused": paused,
        "ok": not paused,
    }


def notify_once(state: dict) -> None:
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    if not repo or state.get("ok"):
        return
    listing = subprocess.run(
        [
            "gh", "api", f"repos/{repo}/issues?state=open&per_page=50",
            "--jq", ".[].title",
        ],
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )
    if TITLE in listing.stdout.splitlines():
        return
    body = (
        "@ecooorg Evolution is paused: "
        + "; ".join(state["reasons"])
        + ". Reduce source payload below the hard ceiling. No automatic limit increase."
    )
    subprocess.run(
        [
            "gh", "api", "-X", "POST", f"repos/{repo}/issues",
            "-f", f"title={TITLE}", "-f", f"body={body}",
        ],
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )


if __name__ == "__main__":
    result = status()
    print(json.dumps(result, ensure_ascii=False))
    if not result["ok"]:
        notify_once(result)
    sys.exit(0 if result["ok"] else 3)
