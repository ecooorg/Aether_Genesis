"""Genesis: how is it done, and what does it teach?

One version of this half of Aether. Contract: UNITED_AGENT_ARCHITECTURE.md in ecooorg/Aether. Runs
only inside a session of Aether_Lab, which provides the package ``world``.
"""

from __future__ import annotations

from pathlib import Path

from world.language import Program, read
from world.session.experiments import Link, Task
from world.session.halves import Notes, View

from .dreamer import Dreamer
from .dreamer.asking import Asking
from .solver import Solver
from .standin import Half as Plain

__all__ = ["Half"]


class Half:
    """The chains of this half.

    ``without`` names what is switched off for a comparison: ``solver`` puts the plain stand-in in
    its place, ``dreamer`` leaves out all pieces, ``habits`` keeps the starting belief in moves,
    ``questions`` asks at random, ``links`` asks for no checks, ``tasks`` sets no own tasks.
    """

    SWITCHES = ("habits", "questions", "links", "tasks")

    def __init__(
        self, memory: Path | None, seed: int, without: frozenset[str] = frozenset()
    ) -> None:
        self.pieces: dict = {}
        self._solver = (
            Plain(memory, seed, without)
            if "solver" in without
            else Solver(memory, seed, without)
        )

        self._dreamer = None if {"solver", "dreamer"} & set(without) else Dreamer(memory)
        self._asking = Asking(memory, seed)
        self._views: list[View] = []
        if self._dreamer is not None and "links" not in without:
            self.claim, self.learn_links = self._claim, self._asking.learn_links
        if self._dreamer is not None and "tasks" not in without:
            self.invent, self.learn_own = self._invent, self._solver.learn_own
            self.solve_own = self._solver.solve_own

    def _solutions(self) -> dict[str, Program]:
        return {name: read(row["program"]) for name, row in self._solver.solved.items()}

    def _claim(self) -> list[Link]:
        return self._asking.claim(self._views)

    def _invent(self) -> list[Task]:
        pieces = self._dreamer.active()
        return self._asking.invent(list(self._solutions().values()), pieces, self._views)

    def solve(self, goals, others, ask, tools):
        self._views = [*goals, *others]
        if hasattr(self, "claim"):
            self._solver.proposals = self._asking.proposals(self._solutions())
        if self._dreamer is not None:
            self._solver.pieces = self._dreamer.active()
        return self._solver.solve(goals, others, ask, tools)

    def reconsider(self, doubts, ask, tools):
        return self._solver.reconsider(doubts, ask, tools)

    def learn(self, results) -> None:
        self._solver.learn(results)

    def dream(self, tools) -> Notes:
        if self._dreamer is None:
            return Notes()
        self._dreamer.used(self._solver.pieces_used)
        return self._dreamer.dream(self._solutions(), tools)

    def save(self, folder: Path) -> None:
        self._solver.save(folder)
        if self._dreamer is not None:
            self._dreamer.save(folder)
            self._asking.save(folder)
