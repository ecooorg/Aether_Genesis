"""The agent asks the world for links and sets itself tasks, and learns from both."""

import random
from pathlib import Path

import test_solver
from test_solver import entries, play
from world.language import read, write
from world.pack.load import Entry
from world.session.halves import load

HERE = Path(__file__).resolve().parents[1]


def linked(count=60):
    """Sequences of random steps, their sums, and sums that go wrong after the shown terms."""
    rng, made = random.Random(3), []
    for k in range(count):
        base = [rng.randint(1, 60) for _ in range(30)]
        total = [sum(base[: n + 1]) for n in range(30)]
        if k % 5 == 0:
            total[20] += 1
        for j, terms in enumerate((base, total)):
            made.append(Entry(f"A{2 * k + j + 1:06d}", "practice", "f01", tuple(terms)))
    return made


def test_links_are_claimed_checked_and_kept(tmp_path):
    half = load("genesis", HERE, None, 1, ["tasks"])
    done = play(half, linked(), goals=20, questions=0)
    assert (done.totals["checks"], done.totals["links"]) == (60, 48)
    assert {link["kind"] for link in half._asking.links} == {"(sum x) 1 0"}
    half.save(tmp_path)
    again = load("genesis", HERE, tmp_path, 2, ["tasks"])
    assert again._asking.links == half._asking.links
    assert play(again, linked(), goals=20, questions=0, number=2).totals["checks"] == 0  # not twice


def test_what_follows_from_a_solved_sequence_is_proposed():
    half = load("genesis", HERE, None, 1)
    half._asking.links = [{"kind": "(sum x) 1 0", "source": "A000001", "target": "A000002"}]
    found = half._asking.proposals({"A000001": read("(add n (mul n n))")})
    assert {k: write(p) for k, p in found.items()} == {"A000002": "(sum (add n (mul n n)))"}


def test_own_tasks_teach_moves_but_are_no_solutions(tmp_path, monkeypatch):
    monkeypatch.setattr(test_solver, "BUDGET", 100_000_000)
    half = load("genesis", HERE, None, 1, ["links"])
    done = play(half, entries())
    assert done.totals["own_tasks"] > 20 and done.totals["own_solved"] > 0
    assert sum(half._solver.moves.own.values()) > 0
    assert not any(name.startswith("T") for name in half._solver.solved)
    half.save(tmp_path)
    again = load("genesis", HERE, tmp_path, 2)
    assert again._solver.moves.own == half._solver.moves.own


def test_switched_off_nothing_is_asked():
    half = load("genesis", HERE, None, 1, ["links", "tasks"])
    done = play(half, linked(), goals=20, questions=0)
    assert done.totals["checks"] == done.totals["own_tasks"] == 0
