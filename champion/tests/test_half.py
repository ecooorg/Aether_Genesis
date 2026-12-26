"""This half runs a small session with the plain other half, and twice the same way."""

from pathlib import Path

import pytest
from world.baseline import reverse as other
from world.pack.load import Entry
from world.session.board import text
from world.session.halves import load
from world.session.run import session

HERE = Path(__file__).resolve().parents[1]
OTHER = Path(other.__file__).parent


def entries():
    rules = [
        lambda n, k: n * k,
        lambda n, k: n * n + k,
        lambda n, k: (n * k) % 7,
        lambda n, k: k,
    ]
    return [
        Entry(
            f"A{k:06d}", "practice", f"f0{k % 3 + 1}", tuple(rules[k % 4](n, k) for n in range(30))
        )
        for k in range(1, 121)
    ]


def play(seed=1, without=()):
    mine = load("genesis", HERE, None, seed, without)
    plain = load("reverse", OTHER, None, seed)
    pair = (mine, plain)
    return session(*pair, entries(), number=1, budget=6_000_000, goals=60, questions=60)


def test_a_session_works_and_repeats():
    one, two = play(), play()
    assert one.totals["matches"] > 20
    assert text(one.board.messages) == text(two.board.messages)


@pytest.mark.parametrize("chain", ["solver", "dreamer"])
def test_every_chain_can_be_replaced(chain):
    assert play(without=[chain]).totals["goals"] == 60
