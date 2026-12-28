"""The Solver learns from confirmed solutions, remembers them, and does not repeat refuted ones."""

import json
import random
from pathlib import Path

import pytest
from world.baseline import reverse as other
from world.language import engine, read
from world.language.reader import MOST_BACK
from world.pack.load import Entry
from world.session.halves import Doubt, load
from world.session.run import session

HERE = Path(__file__).resolve().parents[1]
RULES = ["(if n (add (a 1) {}) (first 0))", "(mul (prod 2) {})", "(if n (mul (a 1) {}) (first 0))"]
BUDGET = 20_000_000
PARTS = [
    "(add (mul n n) (mod n (add 1 2)))",
    "(add n (div (mul n n) 2))",
    "(mul n (add 2 (mod n 2)))",
    "(add (mul n (mul n n)) 2)",
]


def entries(count=90, change=0):
    rng = random.Random(4)
    made = []
    for k in range(1, count + 1):
        rule = read(rng.choice(RULES).format(rng.choice(PARTS)))
        values = engine.evaluate(rule, 30, [rng.randint(1, 9)]).values
        terms = [v for v in values if isinstance(v, int)]
        if len(terms) < 24:
            terms = [n * k for n in range(30)]
        if change and k % change == 0:
            terms[20] += 1
        made.append(Entry(f"A{k:06d}", "practice", f"f0{k % 2 + 1}", tuple(terms)))
    return made


def play(half, world, goals=60, questions=30, number=1):
    plain = load("reverse", Path(other.__file__).parent, None, number)
    settings = {"number": number, "budget": BUDGET, "goals": goals, "questions": questions}
    return session(half, plain, world, **settings)


@pytest.fixture
def taught(tmp_path):
    world = entries(change=5)
    half = load("genesis", HERE, None, 1)
    done = play(half, world)
    half.save(tmp_path)
    return world, done, tmp_path


def test_it_solves_what_the_table_alone_cannot(taught):
    world, done, _ = taught
    plain = play(load("genesis", HERE, None, 1, ["solver"]), world)
    assert done.totals["matches"] > plain.totals["matches"]


def test_memory_holds_moves_and_true_solutions(taught):
    world, done, memory = taught
    habits = json.loads((memory / "habits.json").read_text())
    assert sum(habits["moves"]["all"].values()) > 0
    assert set(habits["moves"]) <= {"all", "f01", "f02"}
    rows = [json.loads(line) for line in (memory / "solutions.jsonl").read_text().splitlines()]
    assert len(rows) == done.totals["matches"]
    terms = {entry.id: entry.terms for entry in world}
    for row in rows:
        made = engine.evaluate(read(row["program"]), 24, terms[row["id"]][:MOST_BACK])
        assert made.values == terms[row["id"]][:24]


def test_solved_goals_are_left_and_refuted_answers_not_repeated(taught):
    world, first, memory = taught
    half = load("genesis", HERE, memory, 2)
    again = play(half, world, number=2)
    old = {(r.view.id, str(r.answer.program)) for r in first.results if r.verdict == "refuted"}
    new = {(r.view.id, str(r.answer.program)) for r in again.results if r.verdict == "refuted"}
    solved = {r.view.id for r in first.results if r.verdict == "match"}
    assert old and not old & new
    assert not solved & {r.view.id for r in again.results if r.answer.program is not None}


def test_what_was_saved_is_what_was_known(taught, tmp_path):
    _, _, memory = taught
    copy = tmp_path / "copy"
    copy.mkdir()
    load("genesis", HERE, memory, 5).save(copy)
    for name in ("habits.json", "refuted.json", "solutions.jsonl"):
        assert (copy / name).read_text() == (memory / name).read_text()


def test_success_moves_belief():
    from importlib import import_module

    load("genesis", HERE, None, 1)
    name = type(load("genesis", HERE, None, 1)).__module__
    moves = import_module(f"{name}.solver.moves").Moves()
    with engine.Table([], budget=300_000) as table:
        moves.prepare(table)
    before = moves.plans("f01")
    rare = before[len(before) // 2]
    for _ in range(40):
        moves.credit("f01", rare)
    assert moves.plans("f01").index(rare) < 30 < before.index(rare)
    assert abs(sum(moves.belief("f02").values()) - 1) < 1e-6


def test_what_is_switched_off_leaves_no_trace(tmp_path):
    world = entries(change=5)
    half = load("genesis", HERE, None, 1, ["habits"])
    play(half, world)
    half.save(tmp_path)
    assert json.loads((tmp_path / "habits.json").read_text())["moves"] == {}
    own = play(load("genesis", HERE, None, 1), world, goals=90, questions=60)
    random_ones = play(load("genesis", HERE, None, 1, ["questions"]), world, goals=90, questions=60)
    assert random_ones.totals["questions"] > 0
    assert own.totals["refuted"] <= random_ones.totals["refuted"]


def test_doubts_of_a_critic_lead_the_questions():
    half = load("genesis", HERE, None, 1)
    world = entries(change=5)
    plain = load("reverse", Path(other.__file__).parent, None, 1)

    class Critic:
        rounds = 0

        def __getattr__(self, name):
            return getattr(plain, name)

        def criticise(self, answers, views, tools):
            self.rounds += 1
            late = {a.id: int(a.id[1:]) % 5 == 0 for a in answers}
            return [Doubt(a.id, 0.99 if late[a.id] else 0.25) for a in answers]

    critic = Critic()
    settings = {"number": 1, "budget": BUDGET, "goals": 60, "questions": 30}
    done = session(half, critic, world, **settings)
    guessed = {r.view.id for r in done.results if r.answer.program and not r.answer.sure}
    assert critic.rounds >= 2 and done.totals["questions"] == 30
    assert guessed and all(int(name[1:]) % 5 == 0 for name in guessed)


def test_the_wave_finds_a_neighbour_of_a_solution(tmp_path, monkeypatch):
    child = "(mod (mul (mul n n) (add n 1)) (add n (add 2 (mul 2 2))))"
    parent = child.replace("(mul 2 2)", "(mul 2 1)")
    entry = Entry("A000002", "practice", "f01", engine.evaluate(read(child), 30).values)
    matches = []
    for on in (False, True):
        half = load("genesis", HERE, None, 1)
        module = __import__(type(half._solver).__module__, fromlist=["wave"])
        monkeypatch.setattr(module.wave, "ON", on)
        solution = {"id": "A000001", "program": parent, "size": 1, "cost": 4}
        half._solver.solved = {"A000001": solution}
        matches.append(play(half, [entry], goals=1).totals["matches"])
    assert matches == [0, 1]
    half.save(tmp_path)
    assert json.loads((tmp_path / "habits.json").read_text())["waved"] == 1


def test_exact_rules_find_large_weights(monkeypatch):
    terms = [1, 3]
    while len(terms) < 15:
        terms.append(2 * terms[-1] + 23 * terms[-2])
    matches = []
    for on in (False, True):
        half = load("genesis", HERE, None, 1)
        module = __import__(type(half._solver).__module__, fromlist=["exact"])
        monkeypatch.setattr(module.exact, "ON", on)
        entry = Entry("A000001", "practice", "f01", tuple(terms))
        matches.append(play(half, [entry], goals=1).totals["matches"])
    assert matches == [0, 1]
