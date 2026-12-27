"""Moves: what can be taken away from a sequence before looking for a rule, and what has paid off.

A move has a kind (minus, from, plus, over, times) and an operand, a small program. At the start
short operands are simply believed in more than long ones. Every confirmed solution shifts this
belief towards the moves that led to it, for its family and for all. Nothing becomes impossible.

The kinds were given by outside work; which operands are worth trying is learned.
"""

from __future__ import annotations

import heapq
import random
from collections import Counter, defaultdict
from collections.abc import Iterable, Sequence

from world.language import Failure, Program, engine, size, write
from world.language.reader import BINARY, uses_terms

ALL = "all"
PIECE_PRICE = 3
LARGEST_PLAIN, LARGEST_WITH_TERMS = 5, 3
LEAVES: tuple[Program, ...] = (0, 1, 2, "n", ("a", 1), ("a", 2))
Move = engine.Move


def operands(table: engine.Table) -> list[Program]:
    """All small programs: plain ones from the table, and those that use earlier terms."""
    plain = []
    for entry in range(table.count):
        if table.cost(entry) > LARGEST_PLAIN:
            break
        plain.append(table.program(entry))
    rng = random.Random(1)
    trials = [[rng.randint(-50, 50) for _ in range(12)] for _ in range(4)]

    def behaviour(program: Program) -> tuple:
        values = (v for t in trials for v in engine.evaluate(program, 12, t).values)
        return tuple(v.reason if isinstance(v, Failure) else v for v in values)

    seen = {behaviour(p) for p in plain}
    levels: dict[int, list[Program]] = {1: list(LEAVES)}
    found = [p for p in LEAVES if uses_terms(p)]
    seen.update(behaviour(p) for p in LEAVES)
    for total in range(2, LARGEST_WITH_TERMS + 1):
        levels[total] = []
        made = [(name, x) for name in ("sum", "prod") for x in levels[total - 1]]
        for left in range(1, total - 1):
            for x in levels[left]:
                made += [(name, x, y) for y in levels[total - 1 - left] for name in BINARY]
        for program in made:
            mark = behaviour(program)
            if mark not in seen:
                seen.add(mark)
                levels[total].append(program)
                if uses_terms(program):
                    found.append(program)
    return [p for p in plain if p != 0] + found


class Moves:
    """The learned belief in moves."""

    STRENGTH = 30.0  # weight of the starting belief, in solutions
    OF_FAMILY = 20.0  # weight of all families in the belief of one, in solutions
    SINGLES, PLANS = 700, 40_000

    def __init__(self, counts: dict[str, dict[str, int]] | None = None, price=None) -> None:
        self._price = price  # the step_price slot; without it size plus one
        self.counts: defaultdict[str, Counter[str]] = defaultdict(Counter)
        for family, moves in (counts or {}).items():
            self.counts[family].update(moves)
        self.operands: list[Program] = []
        self.prices: list[int] = []
        self._moves: list[Move] = []
        self._names: dict[Move, str] = {}
        self._start: dict[Move, float] = {}

    def prepare(self, table: engine.Table, pieces: Sequence[Program] = ()) -> None:
        self.operands = operands(table)
        if self._price is None:
            self.prices = [size(p) + 1 for p in self.operands]
        else:  # habit: solutions so far with this part; closeness is per sequence, so none here
            habit: Counter[str] = Counter()
            for name, count in self.counts[ALL].items():
                habit[name.split(" ", 1)[1]] += count
            self.prices = [
                min(
                    max(
                        self._price({"habit": habit[write(p)], "size": size(p), "closeness": 0}), 0
                    ),
                    60,
                )
                for p in self.operands
            ]
        known = set(self.operands)
        for piece in pieces:  # large, but as good as a small one
            if piece not in known:
                self.operands.append(piece)
                self.prices.append(PIECE_PRICE)
        self._moves = [
            (kind, k)
            for k, operand in enumerate(self.operands)
            for kind in engine.MOVES
            if operand != 1 or kind not in ("over", "times")  # these would change nothing
        ]
        texts = [write(p) for p in self.operands]
        self._names = {move: f"{move[0]} {texts[move[1]]}" for move in self._moves}
        weight = {move: 2.0 ** -self.prices[move[1]] for move in self._moves}
        total = sum(weight.values())
        self._start = {move: w / total for move, w in weight.items()}

    def belief(self, family: str) -> dict[Move, float]:
        every, own = self.counts[ALL], self.counts[family]
        n_every, n_own = sum(every.values()), sum(own.values())
        made = {}
        for move in self._moves:
            name = self._names[move]
            general = (every[name] + self.STRENGTH * self._start[move]) / (n_every + self.STRENGTH)
            made[move] = (own[name] + self.OF_FAMILY * general) / (n_own + self.OF_FAMILY)
        return made

    def plans(self, family: str) -> list[engine.Plan]:
        """One and two moves, most promising first."""
        belief = self.belief(family)
        order = sorted(self._moves, key=lambda m: (-belief[m], m[1], m[0]))
        best = order[: self.SINGLES]
        pairs: Iterable[tuple[float, int, engine.Plan]] = (
            (-belief[a] * belief[b], i * self.SINGLES + j, (a, b))
            for i, a in enumerate(best)
            for j, b in enumerate(best)
            if i * j <= 4 * self.PLANS // 10
        )
        singles = [(-belief[m], -1 - k, (m,)) for k, m in enumerate(order)]
        chosen = heapq.nsmallest(self.PLANS, [*singles, *pairs])
        return [plan for _, _, plan in chosen]

    def credit(self, family: str, plan: Sequence[Move]) -> None:
        for move in plan:
            for key in (ALL, family):
                self.counts[key][self._names[move]] += 1

    def state(self) -> dict[str, dict[str, int]]:
        return {f: dict(sorted(c.items())) for f, c in sorted(self.counts.items()) if c}
