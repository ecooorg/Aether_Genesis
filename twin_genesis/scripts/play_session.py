"""One session of the game between the two copies: Reverse invents tasks, Genesis solves them.

Reverse's side is ``scripts/curiosity.py`` in its own copy, Genesis' side is ``habits.py`` here.
Genesis sees only examples, never the recipe. When several of its answers fit, it may ask for up to
three more results on inputs it chooses. Both remember between sessions. After the session new tasks
are solved in several ways: with the learned habits, without any, with the same habits under other
step names (only a lead over both counts as learning), with its own questions, and with as many
extra examples on random inputs (only a lead over these counts as asking well).

    python play_session.py --asker <Reverse copy> --memory <folder> --rounds 200

Nothing here takes part in the exam, and a result here is not a kept improvement.
"""
from __future__ import annotations

import argparse
import functools
import importlib.util
import json
import random
import sys
from collections import Counter
from pathlib import Path
from typing import Any

from habits import Habits

TEST_TASKS = 100


def load_asker(copy: Path) -> Any:
    spec = importlib.util.spec_from_file_location("curiosity", copy / "scripts" / "curiosity.py")
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(copy / "scripts"))
    spec.loader.exec_module(module)
    return module


def shuffled(solver: Habits, steps: Any, ends: Any, rng: random.Random) -> Habits:
    names = list(steps)
    other = dict(zip(names, rng.sample(names, len(names)), strict=True)) | {"": ""}
    made = Habits(steps, ends)
    for before, seen in solver.after.items():
        made.after[other[before]] = Counter({other[k]: n for k, n in seen.items()})
    return made


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--asker", type=Path, required=True)
    parser.add_argument("--memory", type=Path, required=True)
    parser.add_argument("--rounds", type=int, default=200)
    args = parser.parse_args()
    ask = load_asker(args.asker)
    path = args.memory / "state.json"
    old = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None
    session = old["sessions"] + 1 if old else 1
    asker = ask.Curiosity(seed=session)
    solver = Habits(ask.STEPS, ask.ENDS)
    if old:
        asker.restore(old["reverse"])
        solver.restore(old["genesis"])

    solved, asked, surprises, questions = [], [], [], 0
    for _ in range(args.rounds):
        recipe, forecast = asker.invent()
        shown, hidden = asker.task(recipe)
        truth = functools.partial(ask.run, recipe)
        answer, count = solver.inquire(shown, truth, ask.inputs(asker.rng, 40))
        questions += count
        ok = solver.right(answer, hidden)
        if ok:
            solver.remember(answer)
            solved.append(recipe)
        surprises.append((asker.learn(recipe, forecast, ok, answer), recipe, ok))
        asked.append(recipe)

    memory = {
        "sessions": session, "reverse": asker.state(), "genesis": solver.state(),
    }
    ways = {
        "habits": solver,
        "no_habits": Habits(ask.STEPS, ask.ENDS),
        "shuffled": shuffled(solver, ask.STEPS, ask.ENDS, random.Random(session)),
    }
    recipes, test = [], []
    for _ in range(TEST_TASKS):
        recipes.append(asker.invent()[0])
        test.append(asker.task(recipes[-1]))
    plain = ask.Curiosity(seed=10_000 + session, grow=False)
    drawn = [plain.task(plain.invent()[0]) for _ in range(TEST_TASKS)]

    def percent(tasks: Any) -> dict[str, float]:
        return {
            name: 100 * sum(w.right(w.solve(s), h) for s, h in tasks) / len(tasks)
            for name, w in ways.items()
        }

    own = random_inputs = 0
    for recipe, (shown, hidden) in zip(recipes, test, strict=True):
        truth = functools.partial(ask.run, recipe)
        offered = ask.inputs(asker.rng, 40)
        answer, count = solver.inquire(shown, truth, offered)
        own += solver.right(answer, hidden)
        extra = [(values, truth(values)) for values in offered[:count]]
        random_inputs += solver.right(solver.solve(shown + extra), hidden)

    deepest = max(solved, key=len, default=())
    row = {
        "session": session,
        "tasks_invented": len(asked),
        "solved": len(solved),
        "questions_asked": questions,
        "mean_steps_asked": round(sum(len(r) - 1 for r in asked) / len(asked), 2),
        "mean_steps_solved": round(sum(len(r) - 1 for r in solved) / max(1, len(solved)), 2),
        "deepest_solved": " > ".join(deepest),
        "forecast_error": round(sum(s * s for s, _, _ in surprises) / len(surprises), 3),
        "biggest_surprise": " > ".join(max(surprises)[1]),
        "new_tasks_solved_percent": {
            **percent(test),
            "own_questions": 100 * own / len(test),
            "random_questions": 100 * random_inputs / len(test),
        },
        "randomly_drawn_tasks_solved_percent": percent(drawn),
    }
    args.memory.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(memory, sort_keys=True) + "\n", encoding="utf-8")
    with (args.memory / "journal.jsonl").open("a", encoding="utf-8") as out:
        out.write(json.dumps(row) + "\n")
    print(json.dumps(row, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
