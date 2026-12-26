"""The Dreamer finds shared parts, keeps them, and lets unused ones rest without losing them."""

import json
from pathlib import Path

import pytest
from test_solver import play
from world.language import engine, read, write
from world.pack.load import Entry
from world.session.halves import load
from world.session.tools import Meter, Tools

HERE = Path(__file__).resolve().parents[1]
PART = "(sum (mul n (add n 1)))"
SOLUTIONS = {
    "A000001": read(f"(add {PART} (prod 2))"),
    "A000002": read(f"(mul 2 {PART})"),
    "A000003": read(f"(sub {PART} (mod n 2))"),
    "A000004": read("(if n (add (mul 2 (a 1)) (mod n 2)) (first 0))"),
    "A000005": read("(if n (sub (add (mul 2 (a 1)) (mod n 2)) n) (first 0))"),
}


def tools():
    return Tools(Meter(10**8), "dreamer", 10**8)


@pytest.fixture
def dreamer():
    half = load("genesis", HERE, None, 1)
    half._dreamer.dream(SOLUTIONS, tools())
    return half._dreamer


def test_parts_that_several_solutions_share_become_pieces(dreamer):
    found = [write(p) for p in dreamer.active()]
    assert found[0] == PART
    assert "(add (mul 2 (a 1)) (mod n 2))" in found  # may use earlier terms
    assert not any("first" in text for text in found)
    assert "(prod 2)" not in found  # only once, and small


def test_equal_parts_are_one_piece_however_they_are_written():
    half = load("genesis", HERE, None, 1)
    twice = {
        "A000001": read("(add n (sum (mul n (add n 1))))"),
        "A000002": read("(sub (sum (mul (add 1 n) n)) n)"),
    }
    half._dreamer.dream(twice, tools())
    assert [write(p) for p in half._dreamer.active()] == ["(sum (mul n (add n 1)))"]


def test_a_rare_piece_is_not_lost(dreamer):
    others = {f"A{k:06d}": read(f"(add {'(sum ' * 3}n{')' * 3} (mod n 2))") for k in range(10, 14)}
    for _ in range(40):
        dreamer.dream(others, tools())
    awake = [t for t, row in dreamer.pieces.items() if dreamer.session - row["last"] <= 20]
    assert PART in dreamer.pieces and PART not in awake
    assert PART in [write(p) for p in dreamer.active()]  # gets a trial place
    dreamer.used([PART])
    dreamer.dream(others, tools())
    assert dreamer.pieces[PART]["last"] == dreamer.session


def test_memory_can_be_read_back(dreamer, tmp_path):
    dreamer.save(tmp_path)
    again = load("genesis", HERE, None, 1)._dreamer.__class__(tmp_path)
    assert (again.session, again.pieces) == (dreamer.session, dreamer.pieces)
    assert again.active() == dreamer.active()


def test_with_pieces_the_solver_reaches_further(tmp_path):
    """Sequences made of two large parts: too large for the table without pieces."""
    texts = ["(sum (mul n (add n 1)))", "(prod (add 1 (mod n 2)))", "(sum (div (mul n n) 2))"]
    small = [f"(add {t} {x})" for t in texts for x in ("n", "2", "(mul n n)")]
    large = [f"(sub (mul {a} (add 1 {b})) {c})" for a in texts for b in texts for c in texts]
    first, second = (
        [
            Entry(f"A{start + k:06d}", "practice", "f01", engine.evaluate(read(t), 26).values)
            for k, t in enumerate(some)
        ]
        for start, some in ((1, small), (100, large))
    )
    half = load("genesis", HERE, None, 1)
    done = play(half, first, goals=len(first), questions=0)
    assert done.totals["matches"] == len(first)
    kinds = [json.loads(json.dumps(m))["kind"] for m in done.board.messages]
    assert kinds.count("piece") >= 2
    half.save(tmp_path)
    solved = {}
    for without in ([], ["dreamer"]):
        one = load("genesis", HERE, tmp_path, 2, without)
        solved[bool(without)] = play(one, second, goals=len(second), number=2).totals["matches"]
    assert solved[False] > solved[True]
