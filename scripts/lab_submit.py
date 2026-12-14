"""Aether_Genesis adapter for the shared Aether_Lab proving ground (lab plan phase L3).

Genesis's mechanism for lab tasks is a bounded, deterministic enumerative search over the task's own
call grammar: expressions ``f(g(...(values)))`` built from the calls a task allows, filtered by the
task's output type, ordered by size and guided by the judge: an expression is never submitted twice
and the search stops for a task once it has found an accepted candidate or exhausted its space.

Nothing is executed here: no candidate, no baseline, no model output. The generator kind is
``search``, which the lab's trust policy allows for Genesis before Stage B. Submissions are written
as ``lab-submission@1`` files for the ``lab-submissions`` branch; the lab pulls them read-only.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import time
import urllib.request
from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

LAB_RAW = "https://raw.githubusercontent.com/ecooorg/Aether_Lab/lab-ledger/"
PROJECT = "aether_genesis"
MAX_DEPTH = 3
INT_CALLS = {"len"}
LIST_CALLS = {"sorted", "set", "list"}


def fetch(name: str) -> bytes | None:
    try:
        with urllib.request.urlopen(LAB_RAW + name, timeout=60) as response:  # noqa: S310
            data: bytes = response.read()
            return data
    except OSError:
        return None


def expressions(calls: list[str], output: str) -> list[str]:
    """Every call chain over ``values`` up to MAX_DEPTH whose outer call yields the output type."""
    usable = [c for c in sorted(calls) if c in INT_CALLS | LIST_CALLS]
    found: list[str] = []
    for depth in range(1, MAX_DEPTH + 1):
        for chain in itertools.product(usable, repeat=depth):
            if any(inner in INT_CALLS for inner in chain[1:]):
                continue  # an int cannot be the argument of another call here
            outer_int = chain[0] in INT_CALLS
            if (output == "int") != outer_int:
                continue
            if any(a == b for a, b in zip(chain, chain[1:], strict=False)):
                continue  # f(f(x)) adds nothing for these calls
            text = "values"
            for name in reversed(chain):
                text = f"{name}({text})"
            found.append(text)
    return found


def source_for(function: str, expression: str) -> str:
    return f"def {function}(values):\n    return {expression}\n"


def plan(
    tasks: dict[str, Any], records: list[dict[str, Any]], tried: set[str], count: int
) -> list[tuple[str, str]]:
    """(task, source) pairs to submit now: untried expressions of open tasks, smallest first."""
    solved = {
        r["task"]["id"]
        for r in records
        if r["project"]["id"] == PROJECT and r["verdict"] == "accepted"
    }
    judged = {r["candidate"]["sha256"] for r in records if r["project"]["id"] == PROJECT}
    picks: list[tuple[str, str]] = []
    queues = []
    for task_id in sorted(tasks):
        task = tasks[task_id]
        if task_id in solved:
            continue
        queue = [
            source_for(task["function"], e) for e in expressions(task["calls"], task["output"])
        ]
        queue = [s for s in queue if hashlib.sha256(s.encode()).hexdigest() not in judged | tried]
        if queue:
            queues.append((task_id, queue))
    while len(picks) < count and any(q for _, q in queues):
        for task_id, queue in queues:  # round robin over open tasks
            if queue and len(picks) < count:
                picks.append((task_id, queue.pop(0)))
    return picks


def forecast(records: list[dict[str, Any]], task_id: str) -> float:
    """Genesis's own acceptance forecast for the lab's self-model probe: Laplace rate of its judged
    candidates on the task."""
    judged = [
        r
        for r in records
        if r["project"]["id"] == PROJECT
        and r["task"]["id"] == task_id
        and r["verdict"] in ("accepted", "rejected")
    ]
    accepted = sum(r["verdict"] == "accepted" for r in judged)
    return round((1 + accepted) / (2 + len(judged)), 4)


def run(
    out: Path,
    existing: Path,
    project_sha: str,
    count: int,
    now: datetime,
    fetcher: Callable[[str], bytes | None] = fetch,
) -> list[dict[str, Any]]:
    raw_tasks = fetcher("tasks.json")
    if raw_tasks is None:
        print("lab tasks.json not published yet")
        return []
    tasks = json.loads(raw_tasks)["tasks"]
    raw = fetcher("evidence.jsonl") or b""
    records = [json.loads(line) for line in raw.decode().splitlines() if line.strip()]
    tried = set()
    if existing.is_dir():
        for path in existing.glob("*.json"):
            tried.add(hashlib.sha256(json.loads(path.read_text())["source"].encode()).hexdigest())
    out.mkdir(parents=True, exist_ok=True)
    written = []
    started = time.monotonic()
    picks = plan(tasks, records, tried, count)
    seconds = round((time.monotonic() - started) / max(1, len(picks)), 4)
    for index, (task_id, source) in enumerate(picks):
        document = {
            "schema": "lab-submission@1",
            "project": PROJECT,
            "project_sha": project_sha,
            "task": task_id,
            "source": source,
            "prediction": {"p_accept": forecast(records, task_id)},
            "generator": {
                "kind": "search",
                "name": "genesis-call-chain-search",
                "max_depth": MAX_DEPTH,
                "cost": {"seconds": seconds},
            },
        }
        digest = hashlib.sha256(source.encode()).hexdigest()
        name = f"{now.strftime('%Y%m%dT%H%M%SZ')}-{index:02d}-{digest[:12]}.json"
        (out / name).write_text(json.dumps(document, indent=2) + "\n", encoding="utf-8")
        written.append(document)
    return written


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--existing", type=Path, required=True)
    parser.add_argument("--project-sha", required=True)
    parser.add_argument("--count", type=int, default=4)
    args = parser.parse_args()
    written = run(
        args.out, args.existing, args.project_sha, max(1, min(args.count, 12)), datetime.now(UTC)
    )
    print(f"{len(written)} submissions written")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
