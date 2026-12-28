"""The wave: programs one change away from a confirmed solution, tried on every open sequence."""

from __future__ import annotations

from collections.abc import Iterator

from world.language import Program, read
from world.language.reader import check

ON = False  # step 03.23; switched on only after a won comparison
SHARE = 0.05  # of the Solver's steps that are left
MOST_PARENTS = 2000  # solutions whose neighbours are tried in one session
BINARY = ("add", "sub", "mul", "div", "mod")


def _around(part: Program, inside: bool) -> Iterator[Program]:
    """All trees that differ from ``part`` in one place; ``inside`` means in the body of a loop."""
    yield from (leaf for leaf in (0, 1, 2, "n", *(("s", "i") if inside else ())) if leaf != part)
    yield from (("add", part, 1), ("sub", part, 1), ("mul", 2, part), ("add", part, "n"))
    yield from (("mul", part, "n"), ("mul", part, part), ("sum", part), ("prod", part))
    if not isinstance(part, tuple) or part[0] in ("a", "first"):
        return
    name = part[0]
    if name in BINARY:
        yield from ((other, *part[1:]) for other in BINARY if other != name)
        if name in ("sub", "div", "mod"):
            yield (name, part[2], part[1])
    yield from (child for k, child in enumerate(part[1:]) if not (name == "loop" and k == 0))
    for k in range(1, len(part)):
        for new in _around(part[k], inside or (name == "loop" and k == 1)):
            yield (*part[:k], new, *part[k + 1 :])


def neighbours(text: str) -> Iterator[Program]:
    """The programs of the language one change away from the one written in ``text``."""
    for tree in _around(read(text), False):
        try:
            check(tree)
        except ValueError:
            continue
        yield tree
