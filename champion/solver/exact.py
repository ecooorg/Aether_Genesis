"""Linear rules over earlier terms with any integer weights, solved exactly from the shown terms."""

from __future__ import annotations

from collections.abc import Sequence
from fractions import Fraction

from world.language import Program
from world.language.reader import check, expand

ON = False  # found while measuring step 03.21; switched on only after a won comparison
ORDERS = (
    (1, False),
    (1, True),
    (2, False),
    (2, True),
    (3, False),
    (3, True),
    (4, False),
    (4, True),
    (5, False),
    (6, False),
)
LARGEST = 10**6


def _weights(terms: Sequence[int], order: int, constant: bool) -> list[int] | None:
    """The whole weights (and the constant) that give every term from its predecessors, if any."""
    one = [Fraction(1)] if constant else []
    rows = [
        [Fraction(terms[n - back]) for back in range(1, order + 1)] + one + [Fraction(terms[n])]
        for n in range(order, len(terms))
    ]
    pivots: list[int] = []
    for column in range(order + len(one)):
        top = len(pivots)
        found = next((i for i in range(top, len(rows)) if rows[i][column]), None)
        if found is None:
            continue
        rows[top], rows[found] = rows[found], rows[top]
        rows[top] = [value / rows[top][column] for value in rows[top]]
        for i, row in enumerate(rows):
            if i != top and row[column]:
                rows[i] = [a - row[column] * b for a, b in zip(row, rows[top], strict=True)]
        pivots.append(column)
    if any(row[-1] for row in rows[len(pivots) :]):
        return None
    out = [Fraction(0)] * (order + len(one))
    for row, column in zip(rows, pivots, strict=False):
        out[column] = row[-1]
    if any(value.denominator != 1 or abs(value) > LARGEST for value in out):
        return None
    return [int(value) for value in out]


def _number(k: int) -> Program:
    """A whole number written with the constants of the language."""
    if k < 0:
        return ("sub", 0, _number(-k))
    if k <= 2:
        return k
    twice = ("mul", 2, _number(k // 2))
    return ("add", twice, 1) if k % 2 else twice


def _program(weights: Sequence[int], order: int) -> Program | None:
    parts: list[Program] = [
        ("a", back) if k == 1 else ("mul", _number(k), ("a", back))
        for back, k in enumerate(weights[:order], start=1)
        if k
    ]
    parts += [_number(k) for k in weights[order:] if k]
    if not parts:
        return None
    body = parts[0]
    for part in parts[1:]:
        body = ("add", body, part)
    for k in range(order - 1, -1, -1):
        body = ("if", "n" if k == 0 else ("sub", "n", _number(k)), body, ("first", k))
    return body


def rules(terms: Sequence[int]) -> list[Program]:
    """The rule of the lowest order that fits, as a list with one program or none."""
    for order, constant in ORDERS:
        weights = _weights(terms, order, constant)
        program = None if weights is None else _program(weights, order)
        if program is None:
            continue
        try:
            check(program)
            expand(program, {})  # refuses a program that is too large for the world
        except ValueError:
            continue
        return [program]
    return []
