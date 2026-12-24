"""Shadow trace of the live initiative choices (owner decision 2026-12-19: GO for every shadow task).

Four measurable properties of the motivation loop, none of which changes a choice (the live selection stays in
``initiative.choose``):

* ``no_action`` share: a pulse whose winner scores below ``MIN_ACTION_SCORE`` (or that has no eligible candidate) is
  recorded as ``no_action``; the live loop is not changed by this flag.
* reproducibility: ``decision_trace`` stores the exact signals, the clock and the winner; ``reproduce`` re-runs the
  selection and returns whether the same winner comes out.
* continuity: each history row carries ``previous`` and ``streak`` (how many pulses in a row the same focus held), so a
  goal that survives the nightly sleep, or one that flips every pulse, is visible.
* prediction: every row stores the focus score as ``prediction.p`` before the outcome exists; the later outcome is
  linked by id (``resolve``) and ``brier`` measures the calibration. Numeric acceptance thresholds are NOT approved here:
  ``MIN_ACTION_SCORE`` is a provisional shadow diagnostic and is not tuned after looking at results
  (docs/AETHER_MOTIVATION.md section 10).
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SCHEMA = "initiative-trace@1"
MIN_ACTION_SCORE = 0.25  # provisional, shadow only
HISTORY_NAME = "initiative_history.jsonl"


def _canonical(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), default=str)


def decision_trace(scope: str, signals: list[dict[str, Any]], choice: dict[str, Any], now: datetime) -> dict[str, Any]:
    """Everything needed to reproduce one choice: the signals, the clock and the winner."""
    return {
        "schema": SCHEMA,
        "scope": scope,
        "at": now.isoformat(),
        "signals_sha256": hashlib.sha256(_canonical(signals).encode()).hexdigest(),
        "signals": signals,
        "winner": choice.get("winner"),
        "score": choice.get("score"),
    }


def reproduce(trace: dict[str, Any]) -> bool:
    """True when re-running the selection on the stored signals and clock yields the stored winner."""
    from aether.core import initiative

    now = datetime.fromisoformat(trace["at"])
    if now.tzinfo is None:
        now = now.replace(tzinfo=timezone.utc)
    again = initiative.choose(trace["signals"], now=now)
    return again.get("winner") == trace.get("winner") and again.get("score") == trace.get("score")


def history_row(report: dict[str, Any], previous: dict[str, Any] | None) -> dict[str, Any]:
    """One compact, append-only row per pulse."""
    focus = report.get("focus") or {}
    focus_id = focus.get("id")
    score = focus.get("score")
    acting = focus_id is not None and score is not None and score >= MIN_ACTION_SCORE
    same = previous is not None and previous.get("focus") == focus_id and focus_id is not None
    return {
        "schema": SCHEMA,
        "at": report.get("at"),
        "focus": focus_id,
        "score": score,
        "decision": "act" if acting else "no_action",
        "previous": previous.get("focus") if previous else None,
        "streak": (previous.get("streak", 1) + 1) if same else 1,
        "prediction": {"p": score, "outcome": None} if acting else None,
        "traces": {key: report[key].get("trace_sha256") for key in ("evolution", "lab") if isinstance(report.get(key), dict)},
    }


def append_history(row: dict[str, Any], directory: Path) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    with (directory / HISTORY_NAME).open("a", encoding="utf-8") as handle:
        handle.write(_canonical(row) + "\n")


def read_history(directory: Path) -> list[dict[str, Any]]:
    path = directory / HISTORY_NAME
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_history(rows: list[dict[str, Any]], directory: Path) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    (directory / HISTORY_NAME).write_text("".join(_canonical(row) + "\n" for row in rows), encoding="utf-8")


def last_row(directory: Path) -> dict[str, Any] | None:
    rows = read_history(directory)
    return rows[-1] if rows else None


def _parsed(text: Any) -> datetime | None:
    try:
        value = datetime.fromisoformat(str(text).replace("Z", "+00:00"))
    except ValueError:
        return None
    return value if value.tzinfo else value.replace(tzinfo=timezone.utc)


def resolve_from_records(rows: list[dict[str, Any]], records: list[dict[str, Any]]) -> int:
    """Close each open lab prediction with the first verdict judged after it: true only for accepted and novel."""
    judged = sorted(
        ((_parsed(r.get("created_at")), "lab:" + str(r.get("task", {}).get("id")),
          r.get("verdict") == "accepted" and r.get("novel") is True)
         for r in records if r.get("verdict") in ("accepted", "rejected", "failed") and _parsed(r.get("created_at"))),
        key=lambda item: item[0])
    count = 0
    for row in rows:
        at = _parsed(row.get("at"))
        if at is None:
            continue
        for created, focus, outcome in judged:
            if focus == row.get("focus") and created > at:
                count += resolve([row], focus, outcome)
                break
    return count


def no_action_share(rows: list[dict[str, Any]]) -> float | None:
    return None if not rows else sum(r.get("decision") == "no_action" for r in rows) / len(rows)


def resolve(rows: list[dict[str, Any]], focus: str, outcome: bool) -> int:
    """Attach an observed outcome to the open predictions of a focus; returns how many rows were resolved."""
    count = 0
    for row in rows:
        prediction = row.get("prediction")
        if row.get("focus") == focus and prediction and prediction.get("outcome") is None:
            prediction["outcome"] = bool(outcome)
            count += 1
    return count


def brier(rows: list[dict[str, Any]]) -> float | None:
    """Mean squared error of the stored predictions that have an outcome (lower is better)."""
    pairs = [(r["prediction"]["p"], r["prediction"]["outcome"]) for r in rows
             if r.get("prediction") and r["prediction"].get("outcome") is not None and r["prediction"].get("p") is not None]
    return None if not pairs else sum((p - (1.0 if o else 0.0)) ** 2 for p, o in pairs) / len(pairs)
