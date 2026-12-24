"""Receipts of twin promotions: a promotion counts only after Lab has checked the resulting twin.

One file per promotion, ``twin_generations/<twin>/promotions/<tree>.json``. ``post_check`` goes from
``pending`` to ``passed`` or ``rolled_back``. While one is pending, its twin takes no other change.
"""
from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path

SCHEMA = "twin-promotion-receipt@1"
KEYS = ("twin", "task_id", "package_id", "parent_tree_sha256", "candidate_tree_sha256")


def folder(twin: str) -> str:
    return f"twin_generations/{twin}/promotions/"


def now_text() -> str:
    return datetime.now(UTC).isoformat(timespec="seconds")


def _save(path: Path, receipt: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def write(root: Path, proposal: dict) -> None:
    receipt = {key: proposal[key] for key in KEYS}
    receipt |= {"schema": SCHEMA, "promoted_at": now_text(), "post_check": "pending"}
    name = f"{receipt['candidate_tree_sha256'][:16]}.json"
    _save(root / folder(receipt["twin"]) / name, receipt)


def pending(root: Path, twin: str) -> dict | None:
    for path in sorted((root / folder(twin)).glob("*.json")):
        receipt = json.loads(path.read_text(encoding="utf-8"))
        if receipt.get("post_check") == "pending":
            return receipt
    return None


def close(root: Path, twin: str, tree: str, outcome: str, reason: str) -> None:
    """Record how a promotion ended; a promotion older than the receipts has none to close."""
    path = root / folder(twin) / f"{tree[:16]}.json"
    if path.is_file():
        receipt = json.loads(path.read_text(encoding="utf-8"))
        _save(path, receipt | {"post_check": outcome, "reason": reason, "closed_at": now_text()})
