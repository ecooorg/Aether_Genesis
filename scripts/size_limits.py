"""Fail-closed source payload size gate for Genesis main and twin."""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

from source_size_guard import check

ROOT = Path(__file__).resolve().parents[1]
TITLE = "Aether paused: source payload size limit reached"


def status() -> dict:
    return check(ROOT, require_data=True)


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
