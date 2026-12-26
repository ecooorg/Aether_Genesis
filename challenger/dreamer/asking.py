"""What the Dreamer asks for by itself: whether two sequences belong together, and tasks of its own.

Which kinds of links are worth asking about, it learns from what the world said before. Tasks are
solutions with one or two parts exchanged for pieces, so they lie close to what real sequences need.
"""

from __future__ import annotations

import json
import math
import random
from collections.abc import Mapping, Sequence
from pathlib import Path

from world.language import Program, size
from world.language.reader import read_with, uses_terms
from world.pack.load import SHOWN
from world.session.experiments import LINK_NAMES, Link, Task, derive
from world.session.halves import View

SOURCES, CLAIMS, TASKS = 4000, 200, 300
LEAST_TERMS, LEAST_DIFFERENT = 6, 5
SMALLEST, LARGEST = 5, 25
# kind: program of x (a term of the source) and y (the one before it), stride, offset
KINDS = {
    f"{text} {stride} {offset}": (read_with(text, LINK_NAMES), stride, offset)
    for text, stride, offset in (
        ("x", 2, 0), ("x", 2, 1), ("x", 3, 0), ("(sum x)", 1, 0), ("(sum x)", 1, 1),
        ("(prod x)", 1, 0), ("(sub x y)", 1, 1), ("(add x y)", 1, 1), ("(mul x x)", 1, 0),
        ("(mul x n)", 1, 0), ("(mul x (add n 1))", 1, 0), ("(add x n)", 1, 0), ("(sub x n)", 1, 0),
        ("(add x 1)", 1, 0), ("(sub x 1)", 1, 0), ("(add 1 (add x x))", 1, 0), ("(div x 2)", 1, 0),
        ("(mod x 2)", 1, 0), ("(sub n x)", 1, 0),
    )
}  # fmt: skip


class Asking:
    def __init__(self, memory: Path | None, seed: int) -> None:
        self._rng = random.Random(f"asking:{seed}")
        self.links: list[dict] = []
        self._held: dict[str, list[int]] = {}  # kind and strength -> held, checked
        self._tried: set[str] = set()
        if memory is not None and (memory / "graph.jsonl").is_file():
            text = (memory / "graph.jsonl").read_text(encoding="utf-8")
            self.links = [json.loads(line) for line in text.splitlines()]
        if memory is not None and (memory / "asked.json").is_file():
            stored = json.loads((memory / "asked.json").read_text(encoding="utf-8"))
            self._held, self._tried = stored["held"], set(stored["tried"])

    # ---- links -----------------------------------------------------------------------------
    def claim(self, views: Sequence[View]) -> list[Link]:
        """Pairs whose shown terms fit a kind of link, those first that are likely to hold."""
        starts: dict[tuple[int, ...], list[str]] = {}
        for view in views:
            starts.setdefault(view.terms[:LEAST_TERMS], []).append(view.id)
        terms = {view.id: view.terms[:SHOWN] for view in views}
        found = []
        for view in self._rng.sample(list(views), min(SOURCES, len(views))):
            for kind, (program, stride, offset) in KINDS.items():
                made = tuple(derive(Link("", "", program, stride, offset), terms[view.id]))
                if len(made) < LEAST_TERMS or len(set(made)) < LEAST_DIFFERENT:
                    continue
                for other in starts.get(made[:LEAST_TERMS], ()):
                    mark = f"{view.id} {other} {kind}"
                    if other == view.id or mark in self._tried:
                        continue
                    if made == terms[other][: len(made)]:
                        rank = self._rank(kind, made)
                        found.append((-self._chance(rank), mark, rank, view.id, other, kind))
        self._asked = {}
        for _, mark, rank, source, target, kind in sorted(found)[:CLAIMS]:
            program, stride, offset = KINDS[kind]
            self._asked[Link(source, target, program, stride, offset)] = rank, mark
        return list(self._asked)

    def _rank(self, kind: str, made: Sequence[int]) -> str:
        told = sum(math.log2(1 + abs(b - a)) for a, b in zip(made, made[1:], strict=False))
        return f"{kind}|{min(5, int(told / 8))}"

    def _chance(self, rank: str) -> float:
        held, checked = self._held.get(rank, (0, 0))
        return (held + 1) / (checked + 3)

    def learn_links(self, told: Sequence[tuple[Link, bool]]) -> None:
        answered = {link: holds for link, holds in told}
        for link, (rank, mark) in self._asked.items():
            self._tried.add(mark)
            holds = answered.get(link, False)
            entry = self._held.setdefault(rank, [0, 0])
            entry[0] += holds
            entry[1] += 1
            if holds:
                source, target, kind = mark.split(" ", 2)
                self.links.append({"kind": kind, "source": source, "target": target})

    def proposals(self, solved: Mapping[str, Program]) -> dict[str, Program]:
        """Programs for unsolved sequences that follow from solved ones."""
        found = {}
        for link in self.links:
            program, stride, offset = KINDS[link["kind"]]
            rule = solved.get(link["source"])
            if link["target"] in solved or rule is None or uses_terms(rule):
                continue
            if stride == 1 and offset == 0:
                found[link["target"]] = put_in(program, rule)
        return found

    # ---- own tasks -------------------------------------------------------------------------
    def invent(
        self, solutions: Sequence[Program], pieces: Sequence[Program], views: Sequence[View]
    ) -> list[Task]:
        rules = [p for p in solutions if size(p) >= SMALLEST]
        parts = [p for p in pieces if not uses_terms(p)] + ["n", 1, 2]
        if not rules:
            return []
        tasks = []
        for _ in range(3 * TASKS):
            program = self._rng.choice(rules)
            for _ in range(self._rng.choice((1, 2))):
                place = self._rng.choice(places(program))
                program = exchange(program, place, self._rng.choice(parts))
            if SMALLEST <= size(program) <= LARGEST:
                begin = self._rng.choice(views).terms[:2] if uses_terms(program) else ()
                tasks.append(Task(program, begin))
        return tasks

    def save(self, folder: Path) -> None:
        text = "".join(json.dumps(link, sort_keys=True) + "\n" for link in self.links)
        (folder / "graph.jsonl").write_text(text, encoding="utf-8")
        state = {"held": self._held, "tried": sorted(self._tried)}
        text = json.dumps(state, sort_keys=True, separators=(",", ":"))
        (folder / "asked.json").write_text(text, encoding="utf-8")


def put_in(program: Program, rule: Program) -> Program:
    if program == "x":
        return rule
    if not isinstance(program, tuple):
        return program
    return (program[0], *(put_in(part, rule) for part in program[1:]))


def places(program: Program, path: tuple[int, ...] = ()) -> list[tuple[int, ...]]:
    """Paths to all parts that may be exchanged; the body of a loop is left alone."""
    found = [path] if path else []
    if isinstance(program, tuple) and program[0] not in ("a", "first"):
        for k in range(2 if program[0] == "loop" else 1, len(program)):
            found += places(program[k], (*path, k))
    return found or [()]


def exchange(program: Program, path: tuple[int, ...], part: Program) -> Program:
    if not path:
        return part
    k = path[0]
    return (*program[:k], exchange(program[k], path[1:], part), *program[k + 1 :])
