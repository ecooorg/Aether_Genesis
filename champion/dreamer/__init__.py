"""The Dreamer: turns parts that several confirmed solutions share into pieces for the Solver.

Nothing is lost when a piece falls out of use: it rests, stays out of the search and gets a trial
place from time to time. One use wakes it up.

A piece costs the Solver as much as two values, however large it is. So a part is worth keeping when
it is large and comes back often. The most useful one is taken first; then the solutions are read
again with this part as a single value, so that larger parts can be built on it.

Parts are compared by what they compute, not by how they are written.
"""

from __future__ import annotations

import json
import random
from collections.abc import Iterable, Mapping
from pathlib import Path

from world.language import Failure, Program, read, size, write
from world.language.reader import uses_terms
from world.session.halves import Notes
from world.session.tools import Tools

from ..slots import Slots

PRICE = 2  # what a piece costs in a search, in values
MOST_ACTIVE = 200
TRIAL_PLACES = 10  # of these, for pieces that rest
MOST_KEPT = 1000
REST_AFTER = 20  # sessions without use
MOST_CHOSEN = 400
MOST_NAMED = 200
LEAST_SHARED = 2  # solutions
LEAST_SIZE = 4
LEAST_SAVED = 4  # values
POSITIONS = 24
_DICE = random.Random(1)
TRIALS = [tuple(_DICE.randint(-50, 50) for _ in range(12)) for _ in range(4)]
Meaning = tuple


class Dreamer:
    def __init__(self, memory: Path | None) -> None:
        self.slots = Slots(memory)
        stored = {}
        if memory is not None and (memory / "pieces.json").is_file():
            stored = json.loads((memory / "pieces.json").read_text(encoding="utf-8"))
        self.session: int = stored.get("session", 0)
        # text -> made, last (sessions), uses (confirmed solutions found with it), saved (values)
        self.pieces: dict[str, dict[str, int]] = stored.get("pieces", {})
        self._meanings: dict[Program, Meaning | None] = {}

    def active(self) -> list[Program]:
        """The pieces for the next search: the most useful ones, and a few that rest, in turn."""
        rows = self.pieces.items()
        awake = [text for text, row in rows if self.session - row["last"] <= REST_AFTER]
        resting = sorted(self.pieces.keys() - set(awake))
        turn = random.Random(f"trial:{self.session}")
        tried = turn.sample(resting, min(len(resting), TRIAL_PLACES))
        best = sorted(awake, key=self._rank)[: MOST_ACTIVE - len(tried)]
        return [read(text) for text in best + tried]

    def _rank(self, text: str) -> tuple[int, str]:
        row = self.pieces[text]
        inputs = {
            "uses": row["uses"],
            "saved": row.get("saved", 0),
            "age": self.session - row["made"],
        }
        return -self.slots.number("keep_piece", inputs), text

    def used(self, texts: Iterable[str]) -> None:
        """Pieces with which a confirmed solution was found in this session."""
        for text in texts:
            if text in self.pieces:
                self.pieces[text]["uses"] += 1
                self.pieces[text]["last"] = self.session + 1

    def dream(self, solutions: Mapping[str, Program], tools: Tools) -> Notes:
        """After a session: reads all confirmed solutions again and settles which pieces exist."""
        self.session += 1
        notes = Notes()
        found = self._shared(solutions, tools)
        for text, (saved, names) in found.items():
            if text not in self.pieces:
                body = {"name": text[:80], "program": text, "size_saved": saved}
                notes.messages.append(("dreamer", "piece", {**body, "solutions": names}, "own"))
                self.pieces[text] = {"made": self.session, "last": self.session, "uses": 0}
        for text, row in self.pieces.items():
            row["saved"] = found[text][0] if text in found else 0
        order = sorted(self.pieces, key=lambda t: (-self.pieces[t]["last"], self._rank(t)))
        self.pieces = {text: self.pieces[text] for text in order[:MOST_KEPT]}
        return notes

    # ---- finding shared parts --------------------------------------------------------------
    def _shared(
        self, solutions: Mapping[str, Program], tools: Tools
    ) -> dict[str, tuple[int, list[str]]]:
        """The parts that save most, best first: text -> (values saved, solutions it is in)."""
        holders: dict[Meaning, set[str]] = {}
        form: dict[Meaning, Program] = {}
        around: dict[Meaning, set[Meaning]] = {}
        inside: dict[Meaning, set[Meaning]] = {}

        def enter(name: str, part: Program, outer: tuple[Meaning, ...]) -> None:
            if not isinstance(part, tuple) or part[0] in ("a", "first"):
                return
            meaning = self._meaning(part, tools)
            if meaning is not None:
                holders.setdefault(meaning, set()).add(name)
                around.setdefault(meaning, set()).update(outer)
                for one in outer:
                    inside.setdefault(one, set()).add(meaning)
                inside.setdefault(meaning, set())
                if meaning not in form or size(part) < size(form[meaning]):
                    form[meaning] = part
                outer = (*outer, meaning)
            # the body of a loop has no meaning of its own
            for inner in part[2:] if part[0] == "loop" else part[1:]:
                enter(name, inner, outer)

        for name, program in solutions.items():
            enter(name, program, ())
        large = {
            m: size(form[m])
            for m, names in holders.items()
            if len(names) >= LEAST_SHARED and size(form[m]) >= LEAST_SIZE
        }
        taken: set[Meaning] = set()
        chosen = {}
        while len(chosen) < MOST_CHOSEN:
            gain, best = max(
                ((len(holders[m]) * (n - PRICE), m) for m, n in large.items()),
                key=lambda x: x[0],
                default=(0, None),
            )
            if gain < LEAST_SAVED:
                break
            chosen[write(form[best])] = (gain, sorted(holders[best])[:MOST_NAMED])
            taken.add(best)
            del large[best]
            for m in around[best] & large.keys():  # these have become smaller
                large[m] = self._weigh(form[m], taken, tools)
            for m in inside[best] & large.keys():  # these are saved already where the piece stands
                holders[m] = holders[m] - holders[best] | {min(holders[best])}
        return chosen

    def _weigh(self, part: Program, taken: set[Meaning], tools: Tools) -> int:
        """The size of a part when every piece in it counts as one piece."""
        if not isinstance(part, tuple) or part[0] in ("a", "first"):
            return 1
        if self._meaning(part, tools) in taken:
            return PRICE
        inner = part[2:] if part[0] == "loop" else part[1:]
        body = size(part[1]) if part[0] == "loop" else 0
        return 1 + body + sum(self._weigh(x, taken, tools) for x in inner)

    def _meaning(self, part: Program, tools: Tools) -> Meaning | None:
        """What a part computes, or None when it is no use as a piece."""
        if part not in self._meanings:
            starts = TRIALS if uses_terms(part) else [()]
            count = POSITIONS if starts == [()] else len(TRIALS[0])
            values = [tools.evaluate(part, count, start).values for start in starts]
            fails = any(isinstance(v, Failure) for row in values for v in row[2:])
            useless = fails or "(first " in write(part)
            flat = tuple(v.reason if isinstance(v, Failure) else v for row in values for v in row)
            self._meanings[part] = None if useless else flat
        return self._meanings[part]

    def save(self, folder: Path) -> None:
        state = {"format": 1, "pieces": self.pieces, "session": self.session}
        text = json.dumps(state, indent=0, separators=(",", ":"))
        (folder / "pieces.json").write_text(text, encoding="utf-8")
