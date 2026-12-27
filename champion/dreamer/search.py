"""The Dreamer's search for better slot formulas (step 05.2). Written ahead: no session calls it.

A formula is changed one part at a time and kept when it scores higher on the families it is
searched on. A third of the families is left out of the search; the best formula replaces the old
one only if it is also better there, on clearly more families than it is worse.
"""

from __future__ import annotations

import hashlib
import math
import random
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass

from world.session.slots import ARITY, INPUTS, NotASlot, formula

# formula text and families -> points of each family, higher is better
Score = Callable[[str, Sequence[str]], Mapping[str, float]]
SURE = 3.0  # wins minus losses on the left-out families, in square roots of their number


@dataclass(frozen=True)
class Found:
    text: str
    accepted: bool
    searched: float  # gain on the families searched on
    wins: int  # left-out families better than before
    losses: int


def split(families: Sequence[str]) -> tuple[list[str], list[str]]:
    """Searched and left out, the same every time."""
    ordered = sorted(set(families), key=lambda name: hashlib.sha256(name.encode()).digest())
    left_out = len(ordered) // 3
    return ordered[left_out:], ordered[:left_out]


def write(tree) -> str:
    if isinstance(tree, tuple):
        return "(" + " ".join([tree[0], *map(write, tree[1:])]) + ")"
    return str(tree)


def _leaf(names: Sequence[str], rng: random.Random):
    return rng.choice([*names, 0, 1, 2])


def _change(tree, names: Sequence[str], rng: random.Random):
    """One change somewhere in the tree."""
    if isinstance(tree, tuple) and rng.random() < 0.6:
        k = rng.randrange(1, len(tree))
        return (*tree[:k], _change(tree[k], names, rng), *tree[k + 1 :])
    way = rng.randrange(4)
    if way == 0:
        return _leaf(names, rng)
    if way == 1 and isinstance(tree, tuple):
        return tree[rng.randrange(1, len(tree))]
    op = rng.choice(sorted(ARITY))
    parts = [tree] + [_leaf(names, rng) for _ in range(ARITY[op] - 1)]
    rng.shuffle(parts)
    return (op, *parts)


def search(
    slot: str, start: str, score: Score, families: Sequence[str], seed: int, tries: int
) -> Found:
    rng = random.Random(f"slot-search:{slot}:{seed}")
    searched, left_out = split(families)
    best, best_points = formula(slot, start), sum(score(start, searched).values())
    first, seen = best_points, {write(best)}
    for _ in range(tries):
        made = _change(best, INPUTS[slot], rng)
        if rng.random() < 0.3:  # two changes reach what one cannot
            made = _change(made, INPUTS[slot], rng)
        text = write(made)
        if text in seen:
            continue
        seen.add(text)
        try:
            formula(slot, text)
        except NotASlot:
            continue
        points = sum(score(text, searched).values())
        if points > best_points:
            best, best_points = made, points
    text = write(best)
    if best_points <= first:
        return Found(start, False, 0.0, 0, 0)
    before, after = score(start, left_out), score(text, left_out)  # looked at once
    wins = sum(after[name] > before[name] for name in left_out)
    losses = sum(after[name] < before[name] for name in left_out)
    accepted = wins - losses > SURE * math.sqrt(wins + losses)
    return Found(text, accepted, best_points - first, wins, losses)
