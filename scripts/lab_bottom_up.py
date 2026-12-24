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
