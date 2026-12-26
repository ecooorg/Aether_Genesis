"""Genesis: how is it done, and what does it teach?

One version of this half of Aether. Contract: UNITED_AGENT_ARCHITECTURE.md in ecooorg/Aether. Runs
only inside a session of Aether_Lab, which provides the package ``world``.
"""

from __future__ import annotations

from pathlib import Path

from world.session.halves import Notes

from .solver import Solver
from .standin import Half as Plain

__all__ = ["Half"]


class Half:
    """The chains of this half.

    ``without`` names what is switched off for a comparison: ``solver`` puts the plain stand-in in
    its place, ``habits`` keeps the starting belief in moves, ``questions`` asks at random.
    """

    SWITCHES = ("habits", "questions")

    def __init__(
        self, memory: Path | None, seed: int, without: frozenset[str] = frozenset()
    ) -> None:
        self.pieces: dict = {}
        self._solver = (
            Plain(memory, seed, without)
            if "solver" in without
            else Solver(memory, seed, without)
        )

    def solve(self, goals, others, ask, tools):
        return self._solver.solve(goals, others, ask, tools)

    def reconsider(self, doubts, ask, tools):
        return self._solver.reconsider(doubts, ask, tools)

    def learn(self, results) -> None:
        self._solver.learn(results)

    def dream(self, tools) -> Notes:
        return Notes()

    def save(self, folder: Path) -> None:
        self._solver.save(folder)
