"""Habits: Genesis solves tasks from examples and learns from its own solutions where to look first.

It searches chains of steps, likely ones first, within a fixed budget. Likely means: this step often
followed that one in its own earlier solutions. At the start every step is equally likely and the
search is plain breadth-first; each solution bends it a little. A part of the belief always stays
even, so nothing becomes impossible.

No language model is used and no program text is run. The basic steps were chosen by hand.
"""
from __future__ import annotations

import heapq
import itertools
import math
from collections import Counter, defaultdict
from collections.abc import Callable, Iterator
from typing import Any

List = list[int]
Chain = tuple[str, ...]
START = ""


class Habits:
    def __init__(
        self,
        steps: dict[str, Callable[[List], List]],
        ends: dict[str, Callable[[List], int]],
        budget: int = 3000,
        open_mind: float = 0.2,
    ) -> None:
        self.steps, self.ends = steps, ends
        self.budget, self.open_mind = budget, open_mind
        self.after: defaultdict[str, Counter[str]] = defaultdict(Counter)

    def likely(self, before: str, step: str) -> float:
        """Belief that ``step`` follows ``before``: even at first, own experience later."""
        seen = self.after[before]
        total = sum(seen.values())
        even = 1 / len(self.steps)
        own = (seen[step] + 5 * even) / (total + 5)
        return self.open_mind * even + (1 - self.open_mind) * own

    def solve(self, shown: list[Any]) -> Chain | None:
        """The first chain that fits every example, or None when the budget is spent."""
        return next(self.fits(shown), None)

    def fits(self, shown: list[Any]) -> Iterator[Chain]:
        """Chains that fit every example, likely ones first, until the budget is spent."""
        wanted = tuple(out for _, out in shown)
        start = tuple(tuple(v) for v, _ in shown)
        order = itertools.count()
        waiting: list[tuple[float, int, Chain, Any]] = []
        price = {
            a: [(1 - math.log(self.likely(a, b)), b) for b in self.steps]
            for a in (START, *self.steps)
        }

        def widen(cost: float, chain: Chain, state: Any) -> None:
            for more, step in price[chain[-1] if chain else START]:
                heapq.heappush(waiting, (cost + more, next(order), (*chain, step), state))

        widen(0.0, (), start)
        seen = {start}
        for _ in range(self.budget):
            cost, _, chain, state = heapq.heappop(waiting)
            made = tuple(tuple(self.steps[chain[-1]](list(v))) for v in state)
            if made in seen:
                continue
            seen.add(made)
            for end, measure in self.ends.items():
                if all(measure(v) == w for v, w in zip(made, wanted, strict=True)):
                    yield (*chain, end)
            widen(cost, chain, made)

    def run(self, chain: Chain, values: List) -> int:
        for step in chain[:-1]:
            values = self.steps[step](values)
        return self.ends[chain[-1]](values)

    def doubt(self, answers: list[Chain], inputs: list[List]) -> tuple[int, List]:
        """How many different results the answers give at most on one input, and that input."""
        return max(
            ((len({self.run(a, v) for a in answers}), v) for v in inputs), key=lambda pair: pair[0]
        )

    def inquire(
        self,
        shown: list[Any],
        ask: Callable[[List], int],
        inputs: list[List],
        questions: int = 3,
        most: int = 8,
    ) -> tuple[Chain | None, int]:
        """Solve, but ask first while its own answers disagree; returns the answer and the count.

        The question is the input on which the answers that still fit disagree most.
        """
        shown, asked = list(shown), 0
        while True:
            answers = list(itertools.islice(self.fits(shown), most))
            if asked == questions or len(answers) < 2:
                break
            spread, values = self.doubt(answers, inputs)
            if spread == 1:
                break
            shown.append((values, ask(values)))
            asked += 1
        return (answers[0] if answers else None), asked

    def right(self, answer: Chain | None, hidden: list[Any]) -> bool:
        if answer is None:
            return False
        return all(self.run(answer, values) == wanted for values, wanted in hidden)

    def remember(self, answer: Chain) -> None:
        for before, step in itertools.pairwise((START, *answer[:-1])):
            self.after[before][step] += 1

    # ---- memory between sessions -------------------------------------------------------------
    def state(self) -> dict[str, dict[str, int]]:
        return {a: dict(sorted(seen.items())) for a, seen in sorted(self.after.items())}

    def restore(self, state: dict[str, dict[str, int]]) -> None:
        self.after = defaultdict(Counter, {a: Counter(seen) for a, seen in state.items()})
