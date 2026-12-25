# Ideas wanted for the genesis twin

A copy of an agent is improved one small change at a time. Each change is judged by an exam on tasks nobody sees. Propose up to 3 different ideas that could raise a score, in plain words, no code. One paragraph per idea, starting with the exam part and a colon, for example `solving: try ...`.

## Exam parts and the files an idea may change
- solving: scripts/lab_ideas.py, scripts/lab_bottom_up.py, scripts/lab_submit.py
- parents: src/aether_genesis/evolution.py

## Latest scores (original and copy) and recent attempts
```json
{
 "weakest": "solving",
 "latest": {
  "composed": {
   "verdict": "same",
   "gain": 0,
   "baseline": 0.275,
   "candidate": 0.275
  },
  "families": {
   "verdict": "same",
   "gain": 0,
   "baseline": 0.25,
   "candidate": 0.25
  },
  "parents": {
   "verdict": "same",
   "gain": 0,
   "baseline": 0.8347,
   "candidate": 0.8347
  },
  "solving": {
   "verdict": "same",
   "gain": 0,
   "baseline": 0.2625,
   "candidate": 0.2625
  }
 },
 "recent": [
  {
   "outcome": "rejected",
   "part": "solving",
   "idea": "In scripts/lab_bottom_up.py, replace the weakest behavior around _merge with a more general one that also covers walks. It should improve the exam part 'solving'."
  },
  {
   "outcome": "rejected",
   "part": "solving",
   "idea": "In scripts/lab_submit.py, add one new part built from _skill and acquire. It should improve the exam part 'solving'."
  }
 ]
}
```

## Code

FILE scripts/lab_ideas.py
"""Ideas built from parts: "which items to take" crossed with "what to do with them".

The hand-written schemas of ``lab_programs`` are whole programs, so a task needing a new
combination of known moves had nothing to try. Here a selector and a reducer are separate parts
and every pair is a program. The space is small enough to try in full against the public examples,
so no evolution is needed yet. Every program has its source and an equivalent trusted callable;
no source text is run.

The parts were chosen by looking at the tasks Genesis had not solved, so solving those is not
evidence of invention; the combinations become informative on tasks published later.
"""

from __future__ import annotations

from collections.abc import Callable, Iterator
from typing import Any

Selector = tuple[str, Callable[[list[int], int], bool]]

MODULI = range(2, 11)
BOUNDS = range(-5, 6)
RADII = range(1, 4)


def _around(values: list[int], i: int, radius: int) -> list[int]:
    return values[max(0, i - radius) : i] + values[i + 1 : i + radius + 1]


def selectors(targets: list[int]) -> Iterator[Selector]:
    """(source condition on index ``i``, the same condition as Python)."""
    for m in MODULI:
        yield f"values[i] % {m} == 0", lambda v, i, m=m: v[i] % m == 0
        yield f"values[i] % {m} != 0", lambda v, i, m=m: v[i] % m != 0
    for c in sorted(set(BOUNDS) | set(targets)):
        yield f"values[i] > {c}", lambda v, i, c=c: v[i] > c
        yield f"values[i] < {c}", lambda v, i, c=c: v[i] < c
        yield f"values[i] == {c}", lambda v, i, c=c: v[i] == c
    for r in sorted(set(RADII) | {t for t in targets if 0 < t <= 10}):
        around = f"values[max(0, i - {r}):i] + values[i + 1:i + {r + 1}]"
        for word, sign in (("max", ">"), ("min", "<")):
            text = f"len(values) > 1 and values[i] {sign} {word}({around})"

            def extreme(
                v: list[int], i: int, r: int = r, word: str = word
            ) -> bool:
                if len(v) < 2:
                    return False
                others = _around(v, i, r)
                return v[i] > max(others) if word == "max" else v[i] < min(others)

            yield text, extreme


def _count(flags: list[bool], values: list[int]) -> int:
    return sum(flags)


def _total(flags: list[bool], values: list[int]) -> int:
    return sum(x for x, taken in zip(values, flags, strict=True) if taken)


def _longest(flags: list[bool], values: list[int]) -> int:
    best = run = 0
    for taken in flags:
        run = run + 1 if taken else 0
        best = max(best, run)
    return best


def _largest(flags: list[bool], values: list[int]) -> int:
    return max((x for x, taken in zip(values, flags, strict=True) if taken), default=0)


def _smallest(flags: list[bool], values: list[int]) -> int:
    return min((x for x, taken in zip(values, flags, strict=True) if taken), default=0)


# name -> (lines before the loop, lines inside it, result expression, meaning)
REDUCERS: dict[str, tuple[list[str], list[str], str, Callable[[list[bool], list[int]], int]]] = {
    "count": (["found = 0"], ["if {c}:", "    found = found + 1"], "found", _count),
    "total": (["found = 0"], ["if {c}:", "    found = found + values[i]"], "found", _total),
    "longest-run": (
        ["found = 0", "run = 0"],
        ["if {c}:", "    run = run + 1", "else:", "    run = 0", "found = max(found, run)"],
        "found",
        _longest,
    ),
    "largest": (["found = []"], ["if {c}:", "    found.append(values[i])"],
                "max(found) if found else 0", _largest),
    "smallest": (["found = []"], ["if {c}:", "    found.append(values[i])"],
                 "min(found) if found else 0", _smallest),
}


def idea_programs(
    function: str, targets: list[int] | None = None
) -> Iterator[tuple[str, Callable[[list[int]], Any]]]:
    """Every selector crossed with every reducer, in a fixed order."""
    chosen = list(selectors(list(targets or [])))
    for before, inside, result, reduce in REDUCERS.values():
        for text, take in chosen:
            if " if " in result:  # written as statements: the Lab allows no conditional expression
                ending = ["if found:", f"    return {result.split(' if ')[0]}", "return 0"]
            else:
                ending = [f"return {result}"]
            body = [*before, "for i in range(len(values)):"]
            body += ["    " + line.replace("{c}", text) for line in inside]
            source = f"def {function}(values):\n" + "".join(f"    {x}\n" for x in body + ending)

            def run(
                values: list[int],
                take: Callable[[list[int], int], bool] = take,
                reduce: Callable[[list[bool], list[int]], int] = reduce,
            ) -> int:
                return reduce([take(values, i) for i in range(len(values))], values)

            yield source, run

END FILE

FILE scripts/lab_bottom_up.py
"""Bottom-up enumeration of list programs from general operations.

Small pieces are combined into larger ones: a list is filtered, mapped, scanned or walked as
pairs, triples or contiguous segments, then reduced to a number. Pieces that behave the same on
every probe input are kept once (observational equivalence), which keeps the space searchable.

Every node carries its source lines and an equivalent trusted callable; no source text is run.
The operations are general, but they were written after the unsolved tasks had been seen, so only
tasks published later are a clean test.
"""

from __future__ import annotations

import hashlib
import itertools
import random
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from typing import Any

PROBE_COUNT = 5
SMALL = (0, 1, -1, 2)
MODULI = (2, 3)
PER_TASK = 24  # on 62 known tasks this kept 24 of the 25 correct programs
Candidate = tuple[str, Callable[[list[int]], Any]]


@dataclass(frozen=True)
class Node:
    size: int
    expr: str
    blocks: tuple[str, ...]
    run: Callable[[list[int]], Any]
    seen: tuple[Any, ...]  # results on the probe inputs


def _name(text: str) -> str:
    return "t" + hashlib.sha256(text.encode()).hexdigest()[:6]


def _merge(*groups: tuple[str, ...]) -> tuple[str, ...]:
    return tuple(dict.fromkeys(block for group in groups for block in group))


def _apply(child: Node, expr: str, op: Callable[[Any], Any], blocks: tuple[str, ...] = ()) -> Node:
    return Node(
        child.size + 1,
        expr,
        _merge(child.blocks, blocks),
        lambda values, child=child, op=op: op(child.run(values)),
        tuple(op(v) for v in child.seen),
    )


def _scan(child: Node, start: str, update: list[str], op: Callable[[list[int]], list[int]]) -> Node:
    name = _name(child.expr + start + "".join(update))
    lines = [f"{name} = []", f"state = {start}", f"for x in {child.expr}:"]
    lines += [f"    {line}" for line in update] + [f"    {name}.append(state)"]
    return _apply(child, name, op, ("\n".join(lines),))


def _running(values: list[int], start: int, step: Callable[[int, int], int]) -> list[int]:
    state, out = start, []
    for x in values:
        state = step(state, x)
        out.append(state)
    return out


def unary(node: Node, constants: list[int]) -> Iterator[Node]:
    """Lists made from one list."""
    e = node.expr
    for m in sorted(set(MODULI) | {c for c in constants if 2 <= c <= 12}):
        yield _apply(
            node, f"[x for x in {e} if x % {m} == 0]", lambda v, m=m: [x for x in v if x % m == 0]
        )
        yield _apply(
            node, f"[x for x in {e} if x % {m} != 0]", lambda v, m=m: [x for x in v if x % m != 0]
        )
        yield _apply(node, f"[x % {m} for x in {e}]", lambda v, m=m: [x % m for x in v])
    for c in sorted(set(SMALL) | set(constants)):
        yield _apply(node, f"[x for x in {e} if x > {c}]", lambda v, c=c: [x for x in v if x > c])
        yield _apply(node, f"[x for x in {e} if x < {c}]", lambda v, c=c: [x for x in v if x < c])
        yield _apply(node, f"[x for x in {e} if x == {c}]", lambda v, c=c: [x for x in v if x == c])
    yield _apply(node, f"[abs(x) for x in {e}]", lambda v: [abs(x) for x in v])
    yield _apply(node, f"[x * x for x in {e}]", lambda v: [x * x for x in v])
    yield _apply(node, f"[-x for x in {e}]", lambda v: [-x for x in v])
    yield _apply(node, f"sorted({e})", sorted)
    yield _apply(node, f"sorted({e})[::-1]", lambda v: sorted(v)[::-1])
    yield _apply(node, f"sorted(set({e}))", lambda v: sorted(set(v)))
    yield _apply(node, f"({e})[1:]", lambda v: v[1:])
    yield _apply(
        node,
        f"[({e})[i + 1] - ({e})[i] for i in range(len({e}) - 1)]",
        lambda v: [v[i + 1] - v[i] for i in range(len(v) - 1)],
    )
    yield _scan(node, "0", ["state = state + x"], lambda v: _running(v, 0, lambda s, x: s + x))
    yield _scan(
        node,
        "0",
        ["if x != 0:", "    state = state + 1", "else:", "    state = 0"],
        lambda v: _running(v, 0, lambda s, x: s + 1 if x != 0 else 0),
    )


def _or_zero(node: Node, pick: str, op: Callable[[list[int]], int]) -> Node:
    name = _name(pick + node.expr)
    block = f"{name} = 0\nif len({node.expr}) > 0:\n    {name} = {pick.format(node.expr)}"
    return _apply(node, name, lambda v: op(v) if v else 0, (block,))


def reducers(node: Node) -> Iterator[Node]:
    """Numbers made from one list."""
    e = node.expr
    yield _apply(node, f"len({e})", len)
    yield _apply(node, f"sum({e})", sum)
    yield _or_zero(node, "max({})", max)
    yield _or_zero(node, "min({})", min)
    yield _apply(node, f"len(set({e}))", lambda v: len(set(v)))
    yield _or_zero(node, "({})[0]", lambda v: v[0])
    yield _or_zero(node, "({})[-1]", lambda v: v[-1])


# ---------------------------------------------------------------- pairs, triples, segments

Test = tuple[str, Callable[[int], bool]]


def tests(text: str, constants: list[int]) -> Iterator[Test]:
    for c in sorted(set(SMALL) | set(constants)):
        yield f"{text} == {c}", lambda x, c=c: x == c
        yield f"{text} <= {c}", lambda x, c=c: x <= c
        yield f"{text} >= {c}", lambda x, c=c: x >= c


def _collect(
    probes: list[list[int]],
    head: list[str],
    items: Callable[[list[int]], list[tuple[Any, ...]]],
    test_text: str,
    test: Callable[[Any], bool],
    key: int,
    keep_text: str,
    keep: int,
) -> Node:
    name = _name("".join(head) + test_text + keep_text)
    depth = "    " * sum(line.startswith(("for", "    for", "        for")) for line in head)
    lines = [
        f"{name} = []",
        *head,
        f"{depth}if {test_text}:",
        f"{depth}    {name}.append({keep_text})",
    ]

    def run(values: list[int]) -> list[int]:
        return [item[keep] for item in items(values) if test(item[key])]

    return Node(3, name, ("\n".join(lines),), run, tuple(run(p) for p in probes))


def _cached(make: Callable[[list[int]], list[tuple[Any, ...]]]) -> Callable[[list[int]], Any]:
    memo: dict[tuple[int, ...], list[tuple[Any, ...]]] = {}

    def get(values: list[int]) -> list[tuple[Any, ...]]:
        key = tuple(values)
        if key not in memo:
            memo[key] = make(values)
        return memo[key]

    return get


def walks(probes: list[list[int]], constants: list[int]) -> Iterator[Node]:
    """Lists collected from pairs, triples and contiguous segments of ``values``."""
    one = ("1", 0)
    pair_items = _cached(
        lambda v: [
            (1, v[j] - v[i], v[i] + v[j], v[i] - v[j], abs(v[i] - v[j]), j - i)
            for i in range(len(v))
            for j in range(i + 1, len(v))
        ]
    )
    pair_head = ["for i in range(len(values)):", "    for j in range(i + 1, len(values)):"]
    pair_tests = [
        "values[j] - values[i]",
        "values[i] + values[j]",
        "values[i] - values[j]",
        "abs(values[i] - values[j])",
    ]
    pair_keeps = [
        one,
        ("j - i", 5),
        ("values[i] + values[j]", 2),
        ("abs(values[i] - values[j])", 4),
    ]
    for key, text in enumerate(pair_tests, start=1):
        for test_text, test in tests(text, constants):
            for keep_text, keep in pair_keeps:
                yield _collect(probes, pair_head, pair_items, test_text, test, key, keep_text, keep)

    triple_items = _cached(
        lambda v: [(1, v[i] + v[j] + v[k]) for i, j, k in itertools.combinations(range(len(v)), 3)]
    )
    triple_head = [*pair_head, "        for k in range(j + 1, len(values)):"]
    for test_text, test in tests("values[i] + values[j] + values[k]", constants):
        yield _collect(probes, triple_head, triple_items, test_text, test, 1, "1", 0)

    def segments(v: list[int]) -> list[tuple[Any, ...]]:
        out = []
        for i in range(len(v)):
            for j in range(i + 1, len(v) + 1):
                part = v[i:j]
                low, high = min(part), max(part)
                out.append(
                    (len(part), sum(part), high - low, len(part) - len(set(part)), low, high)
                )
        return out

    segment_items = _cached(segments)
    segment_head = [
        "for i in range(len(values)):",
        "    for j in range(i + 1, len(values) + 1):",
        "        part = values[i:j]",
    ]
    measures = [
        "len(part)",
        "sum(part)",
        "max(part) - min(part)",
        "len(part) - len(set(part))",
        "min(part)",
        "max(part)",
    ]
    for key in range(1, len(measures)):
        for test_text, test in tests(measures[key], constants):
            for keep in range(len(measures)):
                if keep in (3, key):
                    continue
                yield _collect(
                    probes, segment_head, segment_items, test_text, test, key, measures[keep], keep
                )


def render(function: str, node: Node) -> str:
    lines = [f"def {function}(values):"]
    for block in node.blocks:
        lines += [f"    {line}" for line in block.split("\n")]
    lines.append(f"    return {node.expr}")
    return "\n".join(lines) + "\n"


def probe_inputs(task: dict[str, Any]) -> list[list[int]]:
    rng = random.Random(str(task.get("function")))
    given = [list(e["input"]) for e in task.get("examples") or []]
    return given + [
        [rng.randint(-9, 9) for _ in range(rng.randint(2, 9))] for _ in range(PROBE_COUNT)
    ]


def search(task: dict[str, Any], constants: list[int]) -> list[Node]:
    """The smallest programs that reproduce every public example, at most ``PER_TASK``."""
    examples = task.get("examples") or []
    if not examples or task.get("output") != "int":
        return []
    constants = [c for c in constants if abs(c) <= 12]
    probes = probe_inputs(task)
    wanted = [e["output"] for e in examples]
    found: dict[tuple[str, ...], Node] = {}

    def offer(node: Node) -> None:
        if list(node.seen[: len(wanted)]) != wanted:
            return
        signature = tuple(repr(v) for v in node.seen)
        if signature not in found or node.size < found[signature].size:
            found[signature] = node

    def distinct(nodes: Iterator[Node], seen: set[str]) -> list[Node]:
        kept = []
        for node in nodes:
            signature = repr(node.seen)
            if signature not in seen:
                seen.add(signature)
                kept.append(node)
        return kept

    root = Node(0, "values", (), lambda v: v, tuple(probes))
    lists_seen = {repr(root.seen)}
    first = distinct(unary(root, constants), lists_seen)
    second = distinct((n for child in first for n in unary(child, constants)), lists_seen)
    numbers_seen: set[str] = set()
    small: list[Node] = []
    for level, group in enumerate(([root], first, second)):
        made = distinct((r for child in group for r in reducers(child)), numbers_seen)
        for node in made:
            offer(node)
        if level < 2:
            small += made
    for node in distinct(walks(probes, constants), lists_seen):
        for reduced in reducers(node):
            offer(reduced)
    for a, b in itertools.permutations(small, 2):
        if a.seen[0] - b.seen[0] == wanted[0]:
            offer(
                Node(
                    a.size + b.size + 1,
                    f"{a.expr} - {b.expr}",
                    _merge(a.blocks, b.blocks),
                    lambda v, a=a, b=b: a.run(v) - b.run(v),
                    tuple(x - y for x, y in zip(a.seen, b.seen, strict=True)),
                )
            )
        if a.expr < b.expr and a.seen[0] + b.seen[0] == wanted[0]:
            offer(
                Node(
                    a.size + b.size + 1,
                    f"{a.expr} + {b.expr}",
                    _merge(a.blocks, b.blocks),
                    lambda v, a=a, b=b: a.run(v) + b.run(v),
                    tuple(x + y for x, y in zip(a.seen, b.seen, strict=True)),
                )
            )
    return sorted(found.values(), key=lambda n: (n.size, len(render("f", n))))[:PER_TASK]


def bottom_up_programs(task: dict[str, Any], constants: list[int]) -> Iterator[Candidate]:
    for node in search(task, constants):
        yield render(task["function"], node), node.run

END FILE

FILE scripts/lab_submit.py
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
            value = BUILTINS[name] (value)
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
            behavior = repr([functions[source] (list(values)) for values in RANDOM_INPUTS])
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

END FILE

FILE src/aether_genesis/evolution.py
class CandidateRecord:
    candidate_sha256: str
    parent_sha256: str | None
    generation: int
    quality: float
    descriptor: tuple[float, ...]
    artifact_sha256: str
    experiment_id: str

    def __post_init__(self) -> None:
        if not _valid_digest(self.candidate_sha256) or not _valid_digest(self.artifact_sha256):
            raise ValueError("candidate and artifact IDs must be SHA-256 digests")
        if self.parent_sha256 is not None and not _valid_digest(self.parent_sha256):
            raise ValueError("parent_sha256 must be a SHA-256 digest")
        if self.generation < 0 or not self.experiment_id.strip():
            raise ValueError("generation and experiment identity are invalid")
        if not math.isfinite(self.quality) or any(not math.isfinite(v) for v in self.descriptor):
            raise ValueError("quality and descriptor values must be finite")
        if not self.descriptor:
            raise ValueError("behavior descriptor must not be empty")
END FILE
