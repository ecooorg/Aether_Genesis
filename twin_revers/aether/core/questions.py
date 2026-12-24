"""Questions Reverse raises itself from surprising Lab verdicts, and tests with one probe attempt each.

A verdict is surprising when the forecast sent with the submission missed it by ``SURPRISE`` or more. The question is
whether the miss was about that one task or about its whole family; the probe is an untried sibling task (or the same
task again when it has none). Beside every probe the submitter makes a control attempt on a random task, so that the
share of surprising probes can be compared with chance. Everything is derived from the Lab ledger; nothing is stored
that the ledger does not already hold, and no question authorizes anything.
"""
from __future__ import annotations

import hashlib
from typing import Any

PROJECT = "aether_reverse"
SURPRISE = 0.6
JUDGED = ("accepted", "rejected", "failed")


def family(task_id: str, task: dict[str, Any]) -> str:
    """A generated ladder family (``name_lN``), else the task kind."""
    if "_l" in task_id and task_id.rsplit("_l", 1)[1].isdigit():
        return task_id.rsplit("_l", 1)[0]
    return str(task.get("kind", "speed"))


def _laddered(task_id: str, name: str) -> bool:
    return task_id.startswith(name + "_l")


def _attempts(records: list[dict[str, Any]]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for record in _mine(records):
        task_id = str(record.get("task", {}).get("id"))
        counts[task_id] = counts.get(task_id, 0) + 1
    return counts


def _mine(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows = [r for r in records or [] if isinstance(r, dict) and r.get("project", {}).get("id") == PROJECT
            and r.get("verdict") in JUDGED]
    return sorted(rows, key=lambda r: str(r.get("created_at", "")))


def _selection(record: dict[str, Any]) -> dict[str, Any]:
    value = (record.get("generator") or {}).get("selection")
    return value if isinstance(value, dict) else {}


def _miss(record: dict[str, Any]) -> float | None:
    forecast = (record.get("prediction") or {}).get("p_accept")
    if not isinstance(forecast, (int, float)):
        return None
    return abs(float(forecast) - (1.0 if record["verdict"] == "accepted" else 0.0))


def questions(records: list[dict[str, Any]], tasks: dict[str, Any]) -> list[dict[str, Any]]:
    """One question per family and direction, from its newest surprise; newest first."""
    rows = _mine(records)
    found: dict[tuple[str, bool], dict[str, Any]] = {}
    for record in rows:
        task_id = str(record.get("task", {}).get("id"))
        miss = _miss(record)
        if miss is None or miss < SURPRISE or task_id not in tasks or _selection(record).get("arm"):
            continue
        name = family(task_id, tasks[task_id])
        passed = record["verdict"] == "accepted"
        key = str(record.get("id") or f"{task_id}@{record.get('created_at')}")
        forecast = float(record["prediction"]["p_accept"])
        scope = (f"Is that true of the whole family {name}, or only of this task?" if _laddered(task_id, name)
                 else "Would it happen again?")
        found[(name if _laddered(task_id, name) else task_id, passed)] = {
            "id": "q-" + hashlib.sha256(key.encode()).hexdigest()[:12], "family": name, "source_task": task_id,
            "expected": passed, "forecast": forecast, "asked_at": record.get("created_at"),
            "text": f"{task_id} {'passed' if passed else 'failed'} although I forecast {forecast:.2f} for acceptance. {scope}",
        }
    for question in found.values():
        probes = [r for r in rows if _selection(r).get("question") == question["id"]]
        if probes:
            same = (probes[0]["verdict"] == "accepted") is question["expected"]
            question["status"] = "repeated" if same else "not_repeated"
            question["probe_task"] = probes[0]["task"]["id"]
        else:
            question["status"] = "open"
    return sorted(found.values(), key=lambda q: str(q["asked_at"]), reverse=True)


def probe_task(question: dict[str, Any], tasks: dict[str, Any], records: list[dict[str, Any]]) -> str | None:
    """The least tried open sibling of the surprising task, else that task itself, else nothing."""
    attempts = _attempts(records)
    source = question["source_task"]
    siblings = [t for t in sorted(tasks) if t != source and _laddered(source, question["family"])
                and _laddered(t, question["family"])]
    if siblings:
        return min(siblings, key=lambda t: attempts.get(t, 0))
    return source if source in tasks else None


def control_tasks(probe: str, tasks: dict[str, Any], records: list[dict[str, Any]]) -> list[str]:
    """Open tasks tried about as often as the probe, so that the control differs only in how it was chosen."""
    attempts = _attempts(records)
    others = [t for t in sorted(tasks) if t != probe]
    others.sort(key=lambda t: abs(attempts.get(t, 0) - attempts.get(probe, 0)))
    if not others:
        return []
    closest = abs(attempts.get(others[min(9, len(others) - 1)], 0) - attempts.get(probe, 0))
    return [t for t in others if abs(attempts.get(t, 0) - attempts.get(probe, 0)) <= closest]


def report(records: list[dict[str, Any]], tasks: dict[str, Any]) -> dict[str, Any]:
    """Open questions, answers, and how often each arm's attempts surprised Reverse."""
    asked = questions(records, tasks)
    arms = {}
    for arm in ("question", "control"):
        misses = [_miss(r) for r in _mine(records) if _selection(r).get("arm") == arm]
        misses = [m for m in misses if m is not None]
        arms[arm] = {"judged": len(misses), "surprising": sum(m >= SURPRISE for m in misses)}
    return {"schema": "reverse-questions@1", "open": [q for q in asked if q["status"] == "open"][:10],
            "open_total": sum(q["status"] == "open" for q in asked),
            "answered": [q for q in asked if q["status"] != "open"][:20], "arms": arms}
