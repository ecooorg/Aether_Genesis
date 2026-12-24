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
