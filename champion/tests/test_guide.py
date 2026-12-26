"""The Solver's network: its weights fit, its choice is paid for, kept, and left out when poor."""

from pathlib import Path

from world.language import engine
from world.session.tools import Meter, Tools

from champion.solver import guide as module
from champion.solver.guide import Guide

FOLDER = Path(module.__file__).parent
OPERANDS = ["n", "1", "2"]


def budget(limit):
    return Tools(Meter(limit), "solver", limit)


def test_the_choice_is_paid_for_and_kept(tmp_path):
    tools = budget(10**9)
    with engine.Table(budget=2_000_000) as table:
        first = Guide(FOLDER)
        parts, chosen = first.choose(table, OPERANDS, 100, set(), tools)
    assert parts.programs and chosen and tools.spent > 0
    assert all(0 <= part < len(parts.programs) for part, _, _ in chosen)
    first.save(tmp_path)
    again = budget(10**9)
    with engine.Table(budget=2_000_000) as table:
        kept, chosen_again = Guide(FOLDER, tmp_path).choose(table, OPERANDS, 100, set(), again)
    assert kept.programs == parts.programs and len(chosen_again) == len(chosen)
    assert again.spent < tools.spent  # the parts are not judged a second time


def test_a_small_budget_is_not_spent_on_the_network():
    tools = budget(1_000)
    with engine.Table(budget=2_000_000) as table:
        parts, chosen = Guide(FOLDER).choose(table, OPERANDS, 100, set(), tools)
    assert not parts.programs and not chosen and tools.spent == 0
