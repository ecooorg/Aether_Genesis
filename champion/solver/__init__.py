"""The Solver: takes something simple away from a sequence, then looks the rest up.

First every goal is looked up in the shared table of short programs. Then simplifications are
tried, those first that led to confirmed solutions before. The cheapest program that fits is the
answer. When programs that fit go on differently, one more term is asked for where it decides most.
"""

from __future__ import annotations

import hashlib
import heapq
import json
import math
import random
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path

from world.baseline.plain import Fit, answer, look
from world.language import Program, engine, read, size, write
from world.language.reader import uses_terms
from world.pack.load import EXTRA, SHOWN
from world.session.halves import Answer, Ask, Doubt, View
from world.session.tools import Tools

from ..slots import Slots
from . import exact, wave
from .guide import Guide
from .moves import Moves

MOST_PROGRAMS = 2_000_000
MOST_FITS = 8
AT_ONCE = 100  # questions between two looks of the Critic
FALSE_WANTED = 0.3  # share of claims that may be false, by the Critic's own numbers
PIECE_PRICE = 2  # a piece in the shared table counts as two values
OPERAND_STEPS = 3_000_000  # for the small programs that moves use
MOST_REFUTED = 100_000
MOST_BASES = 40_000  # library programs that take part, simplest first
SHORT_BASES = 1000  # so many of the shortest programs of the table take part as well
BITS_PER_PART = 2.5  # information in one part of a program, roughly
SURVIVED = 12.0  # bits of trust for a term foretold correctly


@dataclass
class Case:
    """Work on one goal: the programs that fit, and the moves that led to them."""

    view: View
    fits: list[Fit]
    plans: dict[str, engine.Plan] = field(default_factory=dict)
    pieces: dict[str, list[int]] = field(default_factory=dict)  # used by which program
    closeness: float = 0.0
    asked: set[int] = field(default_factory=set)
    by_the_way: bool = False


def doubt(case: Case) -> float:
    """How much longer the best program is than what it explains, in bits; the more, the worse."""
    rows = [list(case.view.terms[:SHOWN])]
    for _ in range(2):
        rows.append([b - a for a, b in zip(rows[-1], rows[-1][1:], strict=False)])
    explained = min(sum(math.log2(1 + abs(x)) for x in row) + 4 * k for k, row in enumerate(rows))
    return BITS_PER_PART * case.fits[0].cost - explained


def fingerprint(sequence: str, program: str) -> str:
    return hashlib.sha256(f"{sequence}:{program}".encode()).hexdigest()[:10]


class Solver:
    def __init__(
        self, memory: Path | None, seed: int, without: frozenset[str] = frozenset()
    ) -> None:
        self.slots = Slots(memory)
        self._without = frozenset(without)
        self._rng = random.Random(f"solver:{seed}")
        habits, refuted, self.solved = {}, [], {}
        if memory is not None and (memory / "habits.json").is_file():
            habits = json.loads((memory / "habits.json").read_text(encoding="utf-8"))
            refuted = json.loads((memory / "refuted.json").read_text(encoding="utf-8"))
            for line in (memory / "solutions.jsonl").read_text(encoding="utf-8").splitlines():
                row = json.loads(line)
                self.solved[row["id"]] = row
        self.moves = Moves(
            None if "habits" in self._without else habits.get("moves"),
            lambda inputs: self.slots.number("price", inputs),
        )
        self._looked = habits.get("looked", False)
        self._waved = habits.get("waved", 0)  # solutions whose neighbours were tried
        self._refuted = dict.fromkeys(refuted)
        self._guide = Guide(Path(__file__).parent, memory)
        self._cases: dict[str, Case] = {}
        self._goals: list[str] = []
        self._guesses: set[str] = set()
        self.pieces: list[Program] = []  # from the Dreamer
        self._shared: list[Program] = []  # those in the shared table
        self.pieces_used: list[str] = []  # by solutions confirmed in this session

    # ---- solving ---------------------------------------------------------------------------
    def solve(
        self, goals: Sequence[View], others: Sequence[View], ask: Ask, tools: Tools
    ) -> list[Answer]:
        every = [view for view in [*goals, *others] if view.id not in self.solved]
        goals = [view for view in goals if view.id not in self.solved]
        others = [] if self._looked else [v for v in others if v.id not in self.solved]
        views = [*goals, *others]
        if not views and not wave.ON:
            return []
        self._looked = self._looked or bool(others)
        starts = [view.terms[:SHOWN] for view in views]
        budget = int(tools.limit * self._share("table", tools))
        # only parts that do not depend on the sequence can enter the shared table
        self._shared = [piece for piece in self.pieces if not uses_terms(piece)]
        priced = [(piece, PIECE_PRICE) for piece in self._shared]
        with tools.table(starts, budget=budget, most=MOST_PROGRAMS, pieces=priced) as table:
            with tools.table(budget=OPERAND_STEPS) as plain:
                self.moves.prepare(plain, self.pieces)
            for k, view in enumerate(views):
                programs = [table.program(entry) for entry in table.hits[k]]
                case = self._cases[view.id] = Case(view, self._look(programs, view, tools))
                pairs = zip(programs, table.hits[k], strict=True)
                case.pieces = {write(p): table.pieces_in(entry) for p, entry in pairs}
                case.closeness = table.reach[k] / SHOWN
            self._rules(views, tools)
            if "meet" not in self._without:
                self._meet(goals, table, tools)
            self._simplify(goals, table, tools)
        if wave.ON and "wave" not in self._without:
            met = {view.id for view in views}
            others = [*others, *self._wave(every, tools, met)]
        self._goals = [view.id for view in goals]
        answers = [self._answer(self._cases[view.id]) for view in goals]
        for view in others:
            self._cases[view.id].by_the_way = True
        ways = (self._answer(self._cases[view.id]) for view in others)
        return answers + [way for way in ways if way.program is not None]

    def _share(self, part: str, tools: Tools) -> float:
        """The share of one part of the budget, from its formula in thousandths."""
        energy = 1000 * max(0, tools.left) // tools.limit
        made = self.slots.number(
            part, {"boredom": 0, "tension": 0, "curiosity": 0, "energy": energy}
        )
        return min(max(made, 0), 1000) / 1000

    def _look(self, programs: Sequence[Program], view: View, tools: Tools) -> list[Fit]:
        fits = {}
        for program in programs:
            if tools.left <= 0 or fingerprint(view.id, write(program)) in self._refuted:
                continue
            fit = look(program, view, tools)
            same = fits.get(fit.ahead)
            if same is None or fit.cost < same.cost:
                fits[fit.ahead] = fit
        return sorted(fits.values(), key=lambda fit: fit.cost)[:MOST_FITS]

    def _rules(self, views: Sequence[View], tools: Tools) -> None:
        """Linear rules over earlier terms, solved from the shown terms, where the table failed."""
        open_views = [view for view in views if not self._cases[view.id].fits]
        if not open_views or "rules" in self._without:
            return
        starts = [view.terms[:SHOWN] for view in open_views]
        short = tools.recurrences(starts, budget=int(tools.left * self._share("rules", tools)))
        longer = tools.longer_recurrences(
            starts, budget=int(tools.left * self._share("rules", tools)), spare=2
        )
        for view, first, second in zip(open_views, short, longer, strict=True):
            if first or second:
                self._cases[view.id].fits = self._look([*first, *second], view, tools)
        if exact.ON and "exact" not in self._without:
            for view in open_views:
                if not self._cases[view.id].fits:
                    programs = exact.rules(view.terms[:SHOWN])
                    self._cases[view.id].fits = self._look(programs, view, tools)

    def _meet(self, goals: Sequence[View], table: engine.Table, tools: Tools) -> None:
        """One operation on a known program, at most one move: for goals the table did not reach."""
        open_goals = [view for view in goals if not self._cases[view.id].fits]
        known = [read(row["program"]) for row in self.solved.values()] + list(self.pieces)
        known += [table.program(entry) for entry in range(min(SHORT_BASES, table.count))]
        if not open_goals or not known:
            return
        limit = int(tools.left * self._share("meet", tools))
        library = self._pieces(sorted(known, key=size)[:MOST_BASES], size, tools)
        plain = [
            (p, price)
            for p, price in zip(self.moves.operands, self.moves.prices, strict=True)
            if not uses_terms(p)
        ]
        prices = dict(plain)
        small = self._pieces([p for p, _ in plain], prices.__getitem__, tools)
        starts = [view.terms[:SHOWN] for view in open_goals]
        further, chosen = None, []
        if "guide" not in self._without:
            operands = [write(program) for program in small.programs]
            spent = tools.spent
            known_rows = set(library.values)
            further, chosen = self._guide.choose(
                table, operands, SHORT_BASES, known_rows, tools, pieces=bool(self._shared)
            )
            limit = max(0, min(limit - (tools.spent - spent), tools.left))
        found = tools.meet(
            starts, library, small, budget=limit, keep=MOST_FITS, extra=further, chosen=chosen
        )
        for view, programs in zip(open_goals, found, strict=True):
            if programs:
                self._cases[view.id].fits = self._look(programs, view, tools)

    def _wave(self, views: Sequence[View], tools: Tools, met: set[str]) -> list[View]:
        """Neighbours of confirmed solutions not tried before, on every open sequence.

        Gives back the sequences this call met for the first time and found a program for.
        """
        open_rows: dict[tuple[int, ...], list[View]] = {}
        for view in views:
            if view.id not in met or not self._cases[view.id].fits:
                open_rows.setdefault(tuple(view.terms[:SHOWN]), []).append(view)
        found: dict[str, list[Program]] = {}
        stop = tools.spent + int(tools.left * wave.SHARE)
        seen: set[str] = set()
        for row in list(self.solved.values())[self._waved : self._waved + wave.MOST_PARENTS]:
            if tools.spent >= stop or not open_rows:
                break
            self._waved += 1
            if uses_terms(read(row["program"])):
                continue
            for tree in wave.neighbours(row["program"]):
                text = write(tree)
                if text in seen or uses_terms(tree):
                    continue
                seen.add(text)
                for view in open_rows.get(tools.evaluate(tree, SHOWN).values, ()):
                    found.setdefault(view.id, []).append(tree)
        new = []
        for view in (view for view in views if view.id in found):
            fits = self._look(found[view.id], view, tools)
            if view.id in met:
                self._cases[view.id].fits = fits
            elif fits:
                self._cases[view.id] = Case(view, fits, by_the_way=True)
                new.append(view)
        return new

    def _pieces(self, programs: Sequence[Program], price, tools: Tools) -> engine.Pieces:
        """Programs that do not read earlier terms, one for every row of first values."""
        kept, values, prices, seen = [], [], [], set()
        for program in programs:
            if uses_terms(program) or tools.left <= 0:
                continue
            row = tools.evaluate(program, SHOWN).values
            if row in seen or not all(type(value) is int for value in row):
                continue
            seen.add(row)
            kept.append(program)
            values.append(row)
            prices.append(price(program))
        return engine.Pieces(kept, values, prices)

    def _simplify(self, goals: Sequence[View], table: engine.Table, tools: Tools) -> None:
        reserve = 60 * SHOWN * MOST_FITS * len(goals)  # for looking at what is found
        left = max(0, tools.left - reserve)
        families = sorted({view.family for view in goals})
        done = 0
        for family in families:
            mine = [view for view in goals if view.family == family]
            plans = self.moves.plans(family)
            finds, _ = tools.simplify(
                table,
                [view.terms[:SHOWN] for view in mine],
                self.moves.operands,
                plans,
                prices=self.moves.prices,
                budget=int(left * len(mine) / max(1, len(goals) - done)),
                keep=MOST_FITS,
            )
            done += len(mine)
            left = max(0, tools.left - reserve)
            for view, found in zip(mine, finds, strict=True):
                case, programs = self._cases[view.id], []
                for find in found:
                    rest = table.program(find.entry)
                    plan = plans[find.plan]
                    programs.append(engine.undo(plan, self.moves.operands, rest, find.first))
                    case.plans[write(programs[-1])] = plan
                    case.pieces[write(programs[-1])] = table.pieces_in(find.entry)
                old = [fit.program for fit in case.fits]
                case.fits = self._look([*old, *programs], view, tools)

    def _question(self, cases: Sequence[Case], ask: Ask) -> None:
        """First where programs that fit disagree, then where the best one is hardest to believe."""
        open_cases = [case for case in cases if case.fits]
        for case in open_cases:
            while (place := self._dispute(case)) is not None:
                if not self._ask(case, place, ask):
                    return
        # a program that is wrong soon is mostly wrong later too, so the last position tells most
        waiting = [(SURVIVED * len(c.asked) - doubt(c), c.view.id, c) for c in open_cases if c.fits]
        heapq.heapify(waiting)
        while waiting:
            trust, name, case = heapq.heappop(waiting)
            places = set(range(EXTRA)) - case.asked
            if not places:
                continue
            if not self._ask(case, max(places), ask):
                return
            if case.fits:
                heapq.heappush(waiting, (trust + SURVIVED, name, case))

    def _at_random(self, cases: Sequence[Case], ask: Ask) -> None:
        """For comparison: the same number of questions about any goals that have an answer."""
        pool = [(case, place) for case in cases if case.fits for place in range(EXTRA)]
        self._rng.shuffle(pool)
        for case, place in pool:
            if case.fits and not self._ask(case, place, ask):
                return

    def _dispute(self, case: Case) -> int | None:
        """The open position with the most different continuations, or None without a dispute."""
        spread = {
            place: len({fit.ahead[place] for fit in case.fits})
            for place in range(EXTRA)
            if place not in case.asked
        }
        best = max(spread, key=lambda place: (spread[place], -place), default=None)
        return None if best is None or spread[best] < 2 else best

    def _ask(self, case: Case, place: int, ask: Ask) -> bool:
        """Asks for one term and drops what is wrong there; False when no question is left."""
        term = ask(case.view.id, SHOWN + place, len({fit.ahead[place] for fit in case.fits}))
        if term is None:
            return False
        case.asked.add(place)
        case.fits = [fit for fit in case.fits if fit.ahead[place] == term]
        return True

    def _answer(self, case: Case) -> Answer:
        made = answer(case.view, case.fits, case.closeness, case.by_the_way)
        made.rivals = max(0, len({fit.ahead for fit in case.fits}) - 1)
        made.sure = case.view.id not in self._guesses
        return made

    def reconsider(self, doubts: Sequence[Doubt], ask: Ask, tools: Tools) -> list[Answer]:
        """Asks and corrects. With a Critic its doubts lead, otherwise the Solver's own."""
        if not doubts:
            cases = [self._cases[name] for name in self._goals]
            (self._at_random if "questions" in self._without else self._question)(cases, ask)
            return [self._answer(case) for case in cases]
        wrong = {doubt.id: doubt.chance_wrong for doubt in doubts}
        worth = {}  # an answer is worth a question when it may turn out either way
        for name in self._goals:
            case = self._cases[name]
            if name in wrong and len(case.asked) < EXTRA:
                inputs = {
                    "rivals": max(0, len({fit.ahead for fit in case.fits}) - 1),
                    "questions": EXTRA - len(case.asked),
                    "doubt": int(wrong[name] * 1_000_000),
                }
                worth[name] = self.slots.number("ask", inputs)
        changed = []
        for name in sorted(worth, key=lambda name: (-worth[name], name))[:AT_ONCE]:
            case, place = self._cases[name], self._place(self._cases[name])
            if not self._ask(case, place, ask):
                break
            changed.append(self._answer(case))
        return changed or self._withdraw(wrong)

    def _withdraw(self, wrong: Mapping[str, float]) -> list[Answer]:
        """Claims as many answers as the wanted share of false ones allows; the rest are guesses."""
        total, changed = 0.0, []
        for k, name in enumerate(sorted(wrong, key=lambda name: (wrong[name], name)), start=1):
            total += wrong[name]
            sure = total <= FALSE_WANTED * k
            if not sure and name not in self._guesses:
                self._guesses.add(name)
                changed.append(self._answer(self._cases[name]))
        return changed

    def _place(self, case: Case) -> int:
        """Where to ask: at a dispute if there is one, else as late as possible."""
        place = self._dispute(case)
        return max(set(range(EXTRA)) - case.asked) if place is None else place

    # ---- learning --------------------------------------------------------------------------
    def learn(self, results) -> None:
        for result in results:
            program = result.answer.program
            if program is None or result.verdict is None:
                continue
            text, name = write(program), result.view.id
            if result.verdict != "match":
                self._refuted[fingerprint(name, text)] = None
                continue
            row = {"id": name, "program": text, "size": result.answer.size}
            self.solved[name] = {**row, "cost": round(result.answer.cost, 2)}
            case = self._cases.get(name)
            if case is not None:
                self.pieces_used += [write(self._shared[k]) for k in case.pieces.get(text, ())]
            if case is not None and text in case.plans and "habits" not in self._without:
                self.moves.credit(result.view.family, case.plans[text])

    def save(self, folder: Path) -> None:
        self._guide.save(folder)
        habits = {"format": 1, "looked": self._looked, "moves": self.moves.state()}
        if self._waved:
            habits["waved"] = self._waved
        (folder / "habits.json").write_text(json.dumps(habits, sort_keys=True), encoding="utf-8")
        refuted = list(self._refuted)[-MOST_REFUTED:]
        (folder / "refuted.json").write_text(json.dumps(refuted), encoding="utf-8")
        rows = (json.dumps(row, sort_keys=True) for row in self.solved.values())  # oldest first
        text = "".join(row + "\n" for row in rows)
        (folder / "solutions.jsonl").write_text(text, encoding="utf-8")
