"""Aether_Genesis adapter for the shared Aether_Lab proving ground (lab plan phases L3 and L6).

Genesis brings its own mechanisms to the lab:
- strategy ``call-chain-search``: bounded deterministic enumeration over the task's call
  grammar, ``f(g(...(values)))``, typed by the task output, never resubmitting what the judge
  has seen;
- strategy ``skill-acquisition`` (M4): checker-backed acquisition of declarative skills. Chains of
  up to two operations of ``SkillDefinition.OPERATIONS`` are run by Genesis's trusted declarative
  interpreter (``SkillDefinition.apply``) on the task's public examples; only a chain that matches
  every example is translated into Python and submitted;
- pre-filter (2026-12-15, C5.0 lesson: 85 of 86 judged chains were wrong): when the lab publishes
  public ``examples`` and metamorphic ``properties`` for a task (``tasks.json``), a search chain is
  submitted only if Python's own builtins (``len``, ``sorted``, ``set``, ``list``) applied in the
  chain's order reproduce every example, keep every property on the examples and on 40 seeded random
  inputs (2026-12-18), and do not fail on an empty or one-element list (C5.1: max/min chains
  crashed on the lab's empty input). The chain is
  interpreted call by call; no generated source text is executed;
- strategy ``bottom-up-search``: ``lab_bottom_up`` combines general list operations instead of
  filling whole-program templates;
- budget allocation between the strategies (M5): ``AdaptiveBudgetAllocator`` (cost-normalized
  UCB) over the strategies' lab outcomes (score = novel acceptance, cost = search seconds).

Nothing is executed here: no candidate, no baseline, no model output. The generator kind is
``search``, which the lab's trust policy allows for Genesis before Stage B. Submissions are written
as ``lab-submission@1`` files for the ``lab-submissions`` branch; the lab pulls them read-only.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import os
import sys
import time
from collections import Counter
from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import lab_bottom_up  # noqa: E402
import lab_programs  # noqa: E402

from aether_genesis.meta_learning import AdaptiveBudgetAllocator, StrategySummary  # noqa: E402
from aether_genesis.skill_learning import SkillDefinition  # noqa: E402

PROJECT = "aether_genesis"
MAX_DEPTH = 4
INT_CALLS = {"len", "sum", "max", "min"}  # widened 2026-12-15; only calls the task allows are used
LIST_CALLS = {"sorted", "set", "list"}


def fetch(name: str) -> bytes | None:
    """Read one task/feedback file from the explicitly mounted private Lab store.

    Missing configuration, missing files and path escapes fail closed. No public fallback exists.
    """
    root = os.environ.get("AETHER_LAB_LEDGER_DIR", "").strip()
    if not root:
        return None
    try:
        base = Path(root).resolve()
        candidate = (base / name).resolve()
        candidate.relative_to(base)
        return candidate.read_bytes() if candidate.is_file() else None
    except (OSError, RuntimeError, ValueError):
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


BUILTINS: dict[str, Callable[[Any], Any]] = {
    "len": len,
    "sum": sum,
    "max": max,
    "min": min,
    "sorted": sorted,
    "set": set,
    "list": list,
}
TRANSFORMS: dict[str, Callable[[list[int]], list[list[int]]]] = {
    "permutation": lambda v: [v[::-1], sorted(v), v[1:] + v[:1]],
    "duplication": lambda v: [v + v],
    "reversal": lambda v: [v[::-1]],
}


def _random_inputs(count: int = 40, seed: int = 20261218) -> list[list[int]]:
    import random

    rng = random.Random(seed)
    return [[rng.randint(-12, 12) for _ in range(rng.randint(1, 12))] for _ in range(count)]


RANDOM_INPUTS = _random_inputs()


def chain_of(expression: str) -> list[str]:
    """``len(set(values))`` -> ``["len", "set"]`` (outermost first)."""
    names = []
    while expression != "values":
        name, _, rest = expression.partition("(")
        names.append(name)
        expression = rest[:-1]
    return names


def consistent(function: Callable[[list[int]], Any], task: dict[str, Any]) -> bool:
    """Reproduces every public example and keeps every declared property on the examples. A task
    without published examples accepts everything (older lab contract)."""
    examples = task.get("examples") or []
    try:
        for example in examples:
            values = list(example["input"])
            result = function(list(values))
            if result != example["output"]:
                return False
            for prop in task.get("properties") or []:
                for changed in TRANSFORMS.get(prop, lambda v: [])(values):
                    if function(list(changed)) != result:
                        return False
        if examples:
            for edge in (
                [],
                [0],
            ):  # the lab's hidden inputs include these; a crash there always fails
                function(list(edge))
            # 2026-12-18: declared properties are also checked on seeded random inputs
            for values in RANDOM_INPUTS:
                result = function(list(values))
                for prop in task.get("properties") or []:
                    for changed in TRANSFORMS.get(prop, lambda v: [])(values):
                        if function(list(changed)) != result:
                            return False
    except (TypeError, ValueError, IndexError, ZeroDivisionError):
        return False
    return True


def chain_function(expression: str) -> Callable[[list[int]], Any]:
    names = chain_of(expression)

    def apply(values: list[int]) -> Any:
        value: Any = values
        for name in reversed(names):
            value = BUILTINS[name](value)
        return value

    return apply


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
            source_for(task["function"], e)
            for e in expressions(task["calls"], task["output"])
            if consistent(chain_function(e), task)
        ]
        queue = [s for s in queue if hashlib.sha256(s.encode()).hexdigest() not in judged | tried]
        if queue:
            queues.append((task_id, queue))
    while len(picks) < count and any(q for _, q in queues):
        for task_id, queue in queues:  # round robin over open tasks
            if queue and len(picks) < count:
                picks.append((task_id, queue.pop(0)))
    return picks


def bottom_up(task: dict[str, Any]) -> Any:
    """``lab_bottom_up`` in the shape of ``lab_programs.programs``."""
    for candidate in lab_bottom_up.bottom_up_programs(task, lab_programs.constants(task)):
        yield "bottom-up", candidate


def _most_trusted(
    queue: list[tuple[str, str]], task: dict[str, Any], functions: dict[str, Callable[..., Any]]
) -> list[tuple[str, str]]:
    """Programs using more of the constants the description states first (stable otherwise), and
    only one program per behavior: another text of the same answer cannot fare better."""
    ordered = sorted(queue, key=lambda item: -lab_programs.stated_used(item[0], task))
    seen: set[str] = set()
    kept = []
    for source, schema in ordered:
        try:
            behavior = repr([functions[source](list(values)) for values in RANDOM_INPUTS])
        except (TypeError, ValueError, IndexError, ZeroDivisionError):
            behavior = source
        if behavior not in seen:
            seen.add(behavior)
            kept.append((source, schema))
    return kept


def plan_programs(
    tasks: dict[str, Any],
    records: list[dict[str, Any]],
    tried: set[str],
    count: int,
    produce: Callable[[dict[str, Any]], Any] = lab_programs.programs,
) -> list[tuple[str, str, str]]:
    """(task, source, schema) from ``lab_programs``: unsolved tasks, programs that pass the
    task's published policy, examples and properties, never judged or tried before; round robin
    over tasks, simplest schema order first."""
    solved = {
        r["task"]["id"]
        for r in records
        if r["project"]["id"] == PROJECT
        and r["verdict"] == "accepted"
        and r["task"]["id"] in tasks
        and tasks[r["task"]["id"]].get("kind") != "speed"
    }
    judged = {r["candidate"]["sha256"] for r in records if r["project"]["id"] == PROJECT}
    queues: list[tuple[str, list[tuple[str, str]]]] = []
    spent = Counter(r["task"]["id"] for r in records if r["project"]["id"] == PROJECT)
    for task_id in sorted(tasks, key=lambda t: (spent[t], t)):  # least tried tasks first
        task = tasks[task_id]
        if task_id in solved or not task.get("examples"):
            continue
        queue = []
        functions = {}
        for schema, (source, function) in produce(task):
            digest = hashlib.sha256(source.encode()).hexdigest()
            if digest in judged or digest in tried:
                continue
            if lab_programs.policy_ok(source, task) and consistent(function, task):
                queue.append((source, schema))
                functions[source] = function
        if queue:
            queues.append((task_id, _most_trusted(queue, task, functions)))
    picks: list[tuple[str, str, str]] = []
    while len(picks) < count and any(q for _, q in queues):
        for task_id, queue in queues:
            if queue and len(picks) < count:
                source, schema = queue.pop(0)
                picks.append((task_id, source, schema))
    return picks


# Python templates of the declarative operations, inside the lab's solve-task policy.
SKILL_PYTHON = {
    "reverse": "({x})[::-1]",
    "sort_numbers": "sorted({x})",
    "ace_count_above_2": "sum(1 for v in {x} if v > 2)",
    "ace_sorted_unique": "sorted(set({x}))",
    "ace_sum_even": "sum(v for v in {x} if v % 2 == 0)",
    "ace_sum_top3_unique": "sum(sorted(set({x}))[::-1][:3])",
    "ace_top3_desc": "sorted({x})[::-1][:3]",
    "ace_value_span": "(max({x}) - min({x}))",
}
STRATEGIES = (
    "call-chain-search",
    "skill-acquisition",
    "program-schema-search",
    "bottom-up-search",
)


def _skill(operation: str) -> SkillDefinition:
    return SkillDefinition(
        skill_id=f"lab-{operation}",
        version="1",
        capability="lab-list-function",
        operation=operation,
        description=f"declarative {operation}",
    )


def _apply_skills(skills: list[SkillDefinition], values: list[int]) -> Any:
    value: Any = list(values)
    for skill in skills:
        value = skill.apply(value)
    return value


def acquire(task: dict[str, Any]) -> list[str]:
    """Expressions of operation chains (length 1 or 2) that match every public example."""
    examples = task.get("examples") or []
    if not examples:
        return []
    found = []
    for length in (1, 2):
        for chain in itertools.product(sorted(SKILL_PYTHON), repeat=length):
            skills = [_skill(op) for op in chain]
            try:
                ok = True
                for example in examples:
                    value: Any = list(example["input"])
                    for skill in skills:
                        value = skill.apply(value)
                    if value != example["output"]:
                        ok = False
                        break
            except (TypeError, ValueError):
                ok = False
            if ok and task.get("properties"):
                ok = consistent(lambda v, skills=skills: _apply_skills(skills, v), task)
            if ok:
                text = "values"
                for op in chain:
                    text = SKILL_PYTHON[op].format(x=text)
                found.append(text)
    return found


def allocate(records: list[dict[str, Any]], count: int) -> dict[str, int]:
    """Split this run's submissions between the strategies with Genesis's UCB budget allocator."""
    summaries = []
    for strategy in STRATEGIES:
        name = f"genesis-{strategy}"
        mine = [
            r
            for r in records
            if r["project"]["id"] == PROJECT
            and (r.get("generator") or {}).get("name") == name
            and r["verdict"] in ("accepted", "rejected")
        ]
        novel = sum(bool(r["novel"]) for r in mine)
        seconds = [
            float(((r.get("generator") or {}).get("cost") or {}).get("seconds", 0.0)) for r in mine
        ]
        summaries.append(
            StrategySummary(
                strategy_id=strategy,
                task_family="aether-lab",
                sample_count=len(mine),
                mean_score=novel / len(mine) if mine else 0.5,
                success_rate=novel / len(mine) if mine else 0.5,
                mean_cost_seconds=max(0.001, sum(seconds) / len(seconds) if seconds else 0.01),
            )
        )
    allocation = AdaptiveBudgetAllocator().allocate(
        summaries, total_budget_seconds=600.0, max_experiments=count
    )
    shares = {strategy: 0 for strategy in STRATEGIES}
    for item in allocation:
        shares[item.strategy_id] = item.experiments
    return shares


def solve(task: dict[str, Any], limit: int = 3) -> list[str]:
    """Genesis's best answers to one published task, most trusted first.

    This is the entry point of the Lab's evolution exam (``ops/siie`` in Aether_Lab): a twin is
    judged by how early this list holds a correct program for hidden tasks. Keep the signature.
    """
    answers = [source_for(task["function"], e) for e in acquire(task)[:1]]

    def both(task: dict[str, Any]) -> Any:
        yield from lab_programs.programs(task)
        yield from bottom_up(task)

    answers += [src for _, src, _ in plan_programs({"task": task}, [], set(), limit, both)]
    answers += [src for _, src in plan({"task": task}, [], set(), limit)]
    return list(dict.fromkeys(answers))[:limit]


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
    shares = allocate(records, count)
    judged = {r["candidate"]["sha256"] for r in records if r["project"]["id"] == PROJECT}
    solved = {
        r["task"]["id"]
        for r in records
        if r["project"]["id"] == PROJECT and r["verdict"] == "accepted"
    }
    picks: list[tuple[str, str, str, float]] = []
    started = time.monotonic()
    for task_id in sorted(tasks):
        if len(picks) >= shares["skill-acquisition"]:
            break
        if task_id in solved:
            continue
        for expression in acquire(tasks[task_id]):
            source = source_for(tasks[task_id]["function"], expression)
            digest = hashlib.sha256(source.encode()).hexdigest()
            if digest not in judged | tried:
                picks.append((task_id, source, "skill-acquisition", 0.0))
                tried.add(digest)
                break
    acquisition_seconds = time.monotonic() - started
    picks = [
        (t, src, st, round(acquisition_seconds / max(1, len(picks)), 4)) for t, src, st, _ in picks
    ]
    started = time.monotonic()
    schema_picks = plan_programs(tasks, records, tried, shares["program-schema-search"])
    schema_seconds = round((time.monotonic() - started) / max(1, len(schema_picks)), 4)
    picks += [(t, src, "program-schema-search", schema_seconds) for t, src, _ in schema_picks]
    tried |= {hashlib.sha256(src.encode()).hexdigest() for _, src, _ in schema_picks}
    started = time.monotonic()
    built = (
        plan_programs(tasks, records, tried, shares["bottom-up-search"], bottom_up)
        if shares["bottom-up-search"]
        else []
    )
    built_seconds = round((time.monotonic() - started) / max(1, len(built)), 4)
    picks += [(t, src, "bottom-up-search", built_seconds) for t, src, _ in built]
    tried |= {hashlib.sha256(src.encode()).hexdigest() for _, src, _ in built}
    started = time.monotonic()
    chain = plan(
        tasks, records, tried, count - len(picks)
    )  # the search also fills unused acquisition slots
    chain_seconds = round((time.monotonic() - started) / max(1, len(chain)), 4)
    picks += [(t, src, "call-chain-search", chain_seconds) for t, src in chain]
    tried |= {hashlib.sha256(src.encode()).hexdigest() for _, src in chain}
    if len(picks) < count:  # the two program searches share whatever is left
        half = (count - len(picks) + 1) // 2
        more = plan_programs(tasks, records, tried, half, bottom_up)
        picks += [(t, src, "bottom-up-search", built_seconds) for t, src, _ in more]
        tried |= {hashlib.sha256(src.encode()).hexdigest() for _, src, _ in more}
        extra = plan_programs(tasks, records, tried, count - len(picks))
        picks += [(t, src, "program-schema-search", schema_seconds) for t, src, _ in extra]
    written = []
    for index, (task_id, source, strategy, seconds) in enumerate(picks):
        document = {
            "schema": "lab-submission@1",
            "project": PROJECT,
            "project_sha": project_sha,
            "task": task_id,
            "source": source,
            "prediction": {"p_accept": forecast(records, task_id)},
            "generator": {
                "kind": "search",
                "name": f"genesis-{strategy}",
                "max_depth": MAX_DEPTH,
                "allocation": shares,
                "cost": {"seconds": max(seconds, 0.0001)},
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
    if fetch("tasks.json") is None:  # a green run that submits nothing hid this for days
        print("Lab tasks.json is unreadable: check AETHER_LAB_LEDGER_DIR", file=sys.stderr)
        return 1
    written = run(
        args.out, args.existing, args.project_sha, max(1, min(args.count, 12)), datetime.now(UTC)
    )
    print(f"{len(written)} submissions written")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
