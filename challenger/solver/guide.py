"""The Solver's own small network: which further parts, and which operations on them, to try.

The weights (``guide.json``, ``guide.f32``) were learned outside the session, in school, from
practice tasks that the shortest programs do not solve. Using them is paid in steps: one for every
32 multiply-adds.
"""

from __future__ import annotations

import hashlib
import json
import math
import sys
from array import array
from collections import Counter
from collections.abc import Sequence
from pathlib import Path

from world.language import Program, engine, read, size, write
from world.pack.load import SHOWN
from world.session.tools import Tools

LARGEST_PART = 9  # parts of the table up to this price are looked at
MOST_SCORED = 80_000  # at most so many of them, cheapest first
MOST_PARTS = 20_000  # the best of them by the network
MOST_CHOSEN = 1_000_000  # pairs of a part and an operation
NET_SHARE = 0.05  # of the steps left: the network is asked only if its judging costs less
LEFT_PER_CHOSEN = 400  # steps left for every chosen pair, so a small budget takes fewer
CLEAN_TABLE = 200_000_000  # steps of a table without pieces, built once to judge the parts from
KEPT = "guide-parts.json"
UNARY = 3  # the first forms take no operand: the part itself, its sum, its product
FORMS = len(engine.FORWARD)


def _names(program: Program, parent: str, slot: int, out: list[str]) -> None:
    head = program[0] if isinstance(program, tuple) else repr(program)
    out.append(f"{parent}>{slot}>{head}")
    if isinstance(program, tuple):
        parts = (part[0] if isinstance(part, tuple) else repr(part) for part in program[1:])
        out.append("sib " + head + " " + " ".join(parts))
        for place, part in enumerate(program[1:]):
            _names(part, head, place, out)


def _log(x: float) -> float:
    return math.copysign(math.log1p(abs(x)) / 8, x) if x else 0.0


def _near(x: float) -> float:
    return max(-9.0, min(9.0, x)) / 9


def numbers(row: Sequence[int], price: int) -> list[float]:
    """What the network reads from the first values of a part, and from its size."""
    x = [float(value) for value in row]
    d = [b - a for a, b in zip(x, x[1:], strict=False)]
    dd = [b - a for a, b in zip(d, d[1:], strict=False)]
    return [
        *map(_log, x),
        *map(_log, d),
        *map(_log, dd),
        *(float(v % 2) for v in row),
        *(float(v % 3 == 0) for v in row),
        *(float(v == 0) for v in row),
        *map(_near, x),
        *map(_near, d),
        price / 10,
    ]


class Guide:
    def __init__(self, folder: Path, memory: Path | None = None) -> None:
        meta = json.loads((folder / "guide.json").read_text(encoding="utf-8"))
        weights = array("f")
        blob = (folder / "guide.f32").read_bytes()
        weights.frombytes(blob)
        # the parts it liked best, kept in memory: they are judged once for the same weights
        self._weights, self._liked = hashlib.sha256(blob).hexdigest()[:16], []
        if memory is not None and (memory / KEPT).is_file():
            kept = json.loads((memory / KEPT).read_text(encoding="utf-8"))
            if kept["weights"] == self._weights:
                self._liked = [(read(text), score) for text, score in kept["parts"]]
        if sys.byteorder != "little":
            weights.byteswap()
        width, features, hidden = meta["width"], meta["features"], meta["hidden"]
        self._names = {name: k for k, name in enumerate(meta["vocabulary"])}
        sizes = [len(self._names) * width, hidden * (width + features), hidden, hidden, 1]
        ends = [sum(sizes[: k + 1]) for k in range(len(sizes))]
        vectors, first, first_bias, second, bias = (
            weights[end - n : end] for end, n in zip(ends, sizes, strict=True)
        )
        self.net = engine.Net(
            len(self._names), width, features, hidden, vectors, first, first_bias, second, bias[0]
        )
        self._joint = {(form, operand): count for form, operand, count in meta["operations"]}
        self._forms, self._operands = Counter(), Counter()
        for (form, operand), count in self._joint.items():
            self._forms[form] += count
            if form >= UNARY:
                self._operands[operand] += count

    def _belief(self, form: int, operand: str) -> float:
        """How often this operation led to a solution in school, as a logarithm."""
        total = max(1, sum(self._joint.values()))
        seen = self._joint.get((form, operand), 0)
        if form < UNARY:
            return math.log((seen + 0.5) / total)
        apart = self._forms[form] * self._operands[operand] / max(1, sum(self._operands.values()))
        return math.log((seen + apart + 0.05) / total)

    def choose(
        self,
        table: engine.Table,
        operands: Sequence[str],
        skip: int,
        known: set,
        tools: Tools,
        pieces: bool = False,
    ) -> tuple[engine.Pieces, list[tuple[int, int, int]]]:
        """Parts of the table and operations on them, the most promising first.

        ``operands`` are the small programs as text; the first ``skip`` entries of the table and
        the rows in ``known`` take part anyway and are left out. The network learned from a table
        without pieces; when ``table`` holds ``pieces``, such a table is built once for judging.
        """
        if not self._liked:
            if pieces and tools.left >= 2 * CLEAN_TABLE:
                with tools.table(budget=CLEAN_TABLE) as clean:
                    self._liked = self._judge(clean, skip, known, tools)
            else:
                self._liked = self._judge(table, skip, known, tools)
        if not self._liked or not operands:
            return engine.Pieces([], [], []), []
        pairs = [(form, 0) for form in range(UNARY)]
        pairs += [(form, number) for form in range(UNARY, FORMS) for number in range(len(operands))]
        beliefs = [
            self._belief(form, operands[number] if form >= UNARY else "") for form, number in pairs
        ]
        programs, rows, scores = [], [], []
        for program, score in self._liked:
            programs.append(program)
            rows.append(tools.evaluate(program, SHOWN).values)
            scores.append(score)
        keep = min(MOST_CHOSEN, tools.left // LEFT_PER_CHOSEN)
        made = tools.best_pairs(scores, beliefs, keep)
        parts = engine.Pieces(programs, rows, [size(program) for program in programs])
        return parts, [(part, *pairs[pair]) for part, pair in made]

    def _judge(
        self, table: engine.Table, skip: int, known: set, tools: Tools
    ) -> list[tuple[Program, float]]:
        """The parts of the table that the network likes best, with what it thinks of each."""
        programs, rows, seen = [], [], set(known)
        for entry in range(skip, table.count):
            if len(programs) >= MOST_SCORED:
                break
            if table.cost(entry) > LARGEST_PART or table.pieces_in(entry):
                continue
            row = table.values(entry)[:SHOWN]
            if row in seen or not all(type(value) is int for value in row):
                continue
            seen.add(row)
            programs.append(table.program(entry))
            rows.append(row)
        names = []
        for program in programs:
            found: list[str] = []
            _names(program, "root", 0, found)
            names.append([self._names[name] for name in found if name in self._names])
        read_from = [numbers(row, size(p)) for p, row in zip(programs, rows, strict=True)]
        most = max((len(found) for found in names), default=0)
        if self.net.madds(len(names), most) // engine.MADDS_PER_STEP > tools.left * NET_SHARE:
            return []
        scores = tools.score(self.net, names, read_from)
        if scores is None:
            return []
        best = sorted(range(len(scores)), key=lambda k: (-scores[k], k))[:MOST_PARTS]
        return [(programs[k], scores[k]) for k in best]

    def save(self, folder: Path) -> None:
        if self._liked:
            parts = [[write(program), round(score, 4)] for program, score in self._liked]
            kept = {"weights": self._weights, "parts": parts}
            (folder / KEPT).write_text(json.dumps(kept, separators=(",", ":")), encoding="utf-8")
