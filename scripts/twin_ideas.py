"""Genesis' idea generator for the twin experiment: a population of ideas built from parts.

An idea is a combination: a place in the twin, a move, and one or two ingredients harvested from the
code of that place. Ideas carry energy. A round picks the strongest idea that was tried least,
Lab's verdict feeds or drains it, weak ideas die and are replaced by crossing the two strongest
ones. No model takes part here; Reverse uses a different principle (forecast and surprise).

Added by Claude on 2026-12-25 (not Genesis' own work): ideas are built only from code the exam can
reach, and each verdict is credited to the place, the move and the ingredients, so a refusal teaches
something about ideas that were never tried.
"""

from __future__ import annotations

import ast
import random
from typing import Any

POPULATION = 12
PLACES = {
    # lab_fold.py exists only in a twin that kept the injected loop synthesis
    "solving": (
        "scripts/lab_ideas.py",
        "scripts/lab_bottom_up.py",
        "scripts/lab_submit.py",
        "scripts/lab_programs.py",
        "scripts/lab_fold.py",
    ),
    "parents": ("src/aether_genesis/evolution.py",),
}
ENTRY = {"scripts/lab_submit.py": "solve"}  # where the exam enters the solving code
CANDIDATES = 8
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


def ingredients(
    text: str, symbols: tuple[str, ...] = (), used: set[str] | None = None
) -> list[str]:
    tree = ast.parse(text)
    scope: list[ast.AST] = [
        node
        for node in tree.body
        if (not symbols or getattr(node, "name", None) in symbols)
        and (used is None or getattr(node, "name", None) in used)
    ]
    names = {
        node.name
        for top in scope
        for node in ast.walk(top)
        if isinstance(node, ast.FunctionDef | ast.ClassDef) and not node.name.startswith("__")
    }
    return sorted(names)


def reachable(sources: dict[str, str]) -> set[str] | None:
    """Top-level names the exam's entry points lead to, or None when there is no entry to follow.

    A change to code that is never called cannot move a score, so no idea is built from it."""
    links: dict[str, set[str]] = {}
    for path, text in sources.items():
        if path not in PLACES["solving"]:
            continue
        for node in ast.parse(text).body:
            names = [getattr(node, "name", None)]
            if isinstance(node, ast.Assign | ast.AnnAssign):
                targets = node.targets if isinstance(node, ast.Assign) else [node.target]
                names = [t.id for t in targets if isinstance(t, ast.Name)]
            refs = {n.id for n in ast.walk(node) if isinstance(n, ast.Name)}
            # only calls into the sibling modules: a method such as x.run is not the function run
            refs |= {
                n.attr
                for n in ast.walk(node)
                if isinstance(n, ast.Attribute)
                and isinstance(n.value, ast.Name)
                and n.value.id.startswith("lab_")
            }
            for name in filter(None, names):
                links.setdefault(name, set()).update(refs)
    found: set[str] = set()
    todo = [entry for path, entry in ENTRY.items() if path in sources and entry in links]
    while todo:
        name = todo.pop()
        if name not in found:
            found.add(name)
            todo += [ref for ref in links.get(name, ()) if ref in links]
    return found or None


def _features(idea: dict[str, Any]) -> list[str]:
    path = idea["path"]
    return [
        f"place:{path}",
        f"move:{idea['move']}",
        f"part:{path}:{idea['a']}",
        f"part:{path}:{idea['b']}",
    ]


def value(ledger: dict[str, Any], idea: dict[str, Any]) -> float:
    """What earlier verdicts say about ideas sharing this place, move or ingredient (0..1)."""
    credit = ledger.get("credit", {})
    rates = [
        (won + 1.0) / (tried + 2.0)
        for won, tried in (credit.get(name, (0.0, 0.0)) for name in _features(idea))
    ]
    return sum(rates) / len(rates)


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


def _promising(
    rng: random.Random, pools: dict[str, list[str]], ledger: dict[str, Any], number: int
) -> dict[str, Any]:
    """The best of a few fresh combinations; one already tried counts for little."""
    seen = set(ledger.get("seen", []))

    def worth(idea: dict[str, Any]) -> float:
        known = "|".join(_features(idea)) in seen
        return value(ledger, idea) * (0.2 if known else 1.0) + 0.2 * rng.random()

    return max((_new(rng, pools, number) for _ in range(CANDIDATES)), key=worth)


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
    used = reachable(sources)
    pools = {
        path: found
        for path, symbols in surfaces()
        if path in sources
        and (
            found := ingredients(
                sources[path], symbols, used if path in PLACES["solving"] else None
            )
        )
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
        alive.append(
            _cross(rng, *best, number_new)
            if crossed
            else _promising(rng, pools, ledger, number_new)
        )
    chosen = max(
        alive, key=lambda i: (i["energy"] * value(ledger, i) / (1 + i["tried"]), rng.random())
    )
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
            reward = 1.0
        elif gains and max(gains) > 0 and min(gains) >= 0:
            idea["energy"] += 0.5
            reward = 0.5
        else:
            idea["energy"] *= 0.4
            # a change that moved a score at least reached working code
            reward = 0.2 if any(gains) else 0.0
        credit = ledger.setdefault("credit", {})
        for name in _features(idea):
            won, tried = credit.get(name, (0.0, 0.0))
            credit[name] = [won + reward, tried + 1.0]
        ledger["seen"] = [*ledger.get("seen", []), "|".join(_features(idea))][-200:]
