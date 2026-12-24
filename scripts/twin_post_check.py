#!/usr/bin/env python3
"""Settle pending promotions with Lab's post-check of the resulting twin.

``PASSED`` for exactly this tree keeps the promotion. ``FAILED``, or no answer within ``WINDOW``,
undoes it. Nothing here runs candidate code (Owner decision 2026-12-24).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from datetime import UTC, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts")]
import twin_receipts  # noqa: E402
from twin_rollback import SUBJECT, TWINS, rollback  # noqa: E402

VERDICT = "lab-siie-post-check@1"
WINDOW = timedelta(hours=48)


def tree_digest(twin: Path) -> str:
    """Digest of the files as they are on disk, as candidates bind to it."""
    manifest = json.loads((twin / "MANIFEST.json").read_text(encoding="utf-8"))
    rows = {
        row["path"]: hashlib.sha256((twin / row["path"]).read_bytes()).hexdigest()
        for row in manifest["files"]
    }
    payload = json.dumps(sorted(rows.items()), separators=(",", ":")).encode()
    return hashlib.sha256(payload).hexdigest()


def _promotion(root: Path, twin: str) -> str:
    command = ["git", "-C", str(root), "log", "--format=%H", f"--grep=^{SUBJECT}", "--"]
    done = subprocess.run(
        [*command, f"{twin}/MANIFEST.json"], check=True, capture_output=True, text=True,
    )
    return done.stdout.split()[0]


def settle(root: Path, verdicts: list[dict], now: datetime) -> list[dict]:
    results = []
    for twin in TWINS:
        receipt = twin_receipts.pending(root, twin)
        if receipt is None:
            continue
        tree, promoted = receipt["candidate_tree_sha256"], receipt["promoted_at"]
        start = datetime.fromisoformat(promoted)
        answers = {
            v.get("status") for v in verdicts
            if v.get("schema") == VERDICT and v.get("twin") == twin
            and v.get("candidate_tree_sha256") == tree
            and datetime.fromisoformat(str(v.get("judged_at"))) >= start
        }
        if tree_digest(root / twin) != tree:
            reason = "the twin is no longer the judged candidate"
        elif "FAILED" in answers:
            reason = "Lab's post-check failed"
        elif "PASSED" in answers:
            twin_receipts.close(root, twin, tree, "passed", "Lab's post-check passed")
            results.append({"twin": twin, "outcome": "passed"})
            continue
        elif now - start < WINDOW:
            results.append({"twin": twin, "outcome": "waiting"})
            continue
        else:
            reason = "no post-check within 48 hours"
        rollback(root, _promotion(root, twin), reason)
        results.append({"twin": twin, "outcome": "rolled_back", "reason": reason})
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verdicts", type=Path, required=True, help="folder with Lab's answers")
    files = sorted(parser.parse_args().verdicts.rglob("*.json"))
    verdicts = [json.loads(path.read_text(encoding="utf-8")) for path in files]
    print(json.dumps(settle(ROOT, verdicts, datetime.now(UTC)), sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
