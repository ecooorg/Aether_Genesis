"""Genesis' idea generator for the twin experiment: a population of ideas built from parts.

An idea is a combination: a place in the twin, a move, and one or two ingredients harvested from the
code of that place. Ideas carry energy. A round picks the strongest idea that was tried least,
Lab's verdict feeds or drains it, weak ideas die and are replaced by crossing the two strongest
ones. No model takes part here; Reverse uses a different principle (forecast and surprise).
"""

from __future__ import annotations

import ast
import random
from typing import Any

POPULATION = 12
PLACES = {
    "solving": ("scripts/lab_ideas.py", "scripts/lab_bottom_up.py", "scripts/lab_submit.py"),
    "parents": ("src/aether_genesis/evolution.py",),
}
SYMBOLS = {"src/aether_genesis/evolution.py": ("ParentSelector", "CandidateRecord")}
MOVES = {
    "add": "add one new part built from {a} and {b}",
    "combine": "let {a} and {b} work together where today they are tried separately",
    "order": "change what is tried or preferred first, so that {a} is judged in the light of {b}",
    "replace": (
        "replace the weakest behavior around {a} with a more general one that also covers {b}"
    ),
}


def surfaces() -> list[tuple[str, tuple[str, ...]]]:
    return [(path, SYMBOLS.get(path, ())) for paths in PLACES.values() for path in paths]


def ingredients(text: str, symbols: tuple[str, ...] = ()) -> list[str]:
    tree = ast.parse(text)
    scope: list[ast.AST] = [
        node for node in tree.body if not symbols or getattr(node, "name", None) in symbols
    ]
    names = {
        node.name
        for top in scope
        for node in ast.walk(top)
        if isinstance(node, ast.FunctionDef | ast.ClassDef) and not node.name.startswith("__")
    }
    return sorted(names)


def _new(rng: random.Random, pools: dict[str, list[str]], number: int) -> dict[str, Any]:
    path = rng.choice(sorted(pools))
    a, b = rng.choice(pools[path]), rng.choice(pools[path])
    return {
        "id": f"g{number}",
        "path": path,
        "move": rng.choice(sorted(MOVES)),
        "a": a,
        "b": b,
        "energy": 1.0,
        "tried": 0,
    }


def _cross(rng: random.Random, first: dict, second: dict, number: int) -> dict[str, Any]:
    """The place and one ingredient of one parent, the move and one ingredient of the other."""
    child = {
        **first,
        "id": f"g{number}",
        "move": second["move"],
        "energy": 1.0,
        "tried": 0,
        "parents": [first["id"], second["id"]],
    }
    child["b"] = second["b"] if second["path"] == first["path"] else first["b"]
    if rng.random() < 0.3:
        child["move"] = rng.choice(sorted(MOVES))
    return child


def _component(path: str) -> str:
    return next(name for name, paths in PLACES.items() if path in paths)


def propose(ledger: dict[str, Any], sources: dict[str, str]) -> dict[str, Any]:
    number = ledger.get("number", 0) + 1
    rng = random.Random(f"genesis-{number}")
    pools = {
        path: found
        for path, symbols in surfaces()
        if path in sources and (found := ingredients(sources[path], symbols))
    }
    if not pools:
        raise ValueError("the twin has none of the places ideas are built from")
    alive = [
        i
        for i in ledger.get("population", [])
        if i["energy"] >= 0.2 and i["a"] in pools.get(i["path"], [])
    ]
    best = sorted(alive, key=lambda i: -i["energy"])[:2]
    while len(alive) < POPULATION:
        number_new = ledger.get("born", 0) + 1
        ledger["born"] = number_new
        crossed = len(best) == 2 and rng.random() < 0.6
        alive.append(_cross(rng, *best, number_new) if crossed else _new(rng, pools, number_new))
    chosen = max(alive, key=lambda i: (i["energy"] / (1 + i["tried"]), rng.random()))
    chosen["tried"] += 1
    ledger["population"], ledger["number"] = alive, number
    text = (
        f"In {chosen['path']}, {MOVES[chosen['move']].format(a=chosen['a'], b=chosen['b'])}. "
        f"It should improve the exam part '{_component(chosen['path'])}'."
    )
    return {
        "id": chosen["id"],
        "path": chosen["path"],
        "component": _component(chosen["path"]),
        "text": text,
        "energy": round(chosen["energy"], 3),
        "parents": chosen.get("parents", []),
    }


def expect(ledger: dict[str, Any], idea: dict[str, Any]) -> None:
    """An outside idea is about to be tried; the population only reacts to its verdict."""


def learn(ledger: dict[str, Any], feedback: dict[str, Any]) -> None:
    """Feed the judged idea and let all others slowly lose energy."""
    absorbed = feedback.get("source") == "outside" and feedback.get("status") == "PASSED"
    for idea in ledger.get("population", []):
        idea["energy"] *= 0.95
        if absorbed and idea["path"] == feedback.get("path"):
            idea["energy"] += 0.5  # an outside success makes its place more interesting
        if idea["id"] != feedback.get("idea_id"):
            continue
        gains = [c.get("gain", 0) for c in feedback.get("components", {}).values()]
        if feedback.get("status") in ("IMPROVED", "PASSED"):
            idea["energy"] += 2.0
        elif gains and max(gains) > 0 and min(gains) >= 0:
            idea["energy"] += 0.5
        else:
            idea["energy"] *= 0.4
