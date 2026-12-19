"""Genesis's lab program schemas: every rendered source means exactly what its closure computes.

The adapter never executes generated text; it evaluates the closures. These tests execute the
rendered sources (deterministic schema output, never model output) only to prove that each source
and its closure agree, and that every source passes the lab's published policy for its task."""

import importlib.util
import json
import random
from pathlib import Path

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / "scripts" / "lab_programs.py").exists()
)
SPEC = importlib.util.spec_from_file_location(
    "genesis_lab_programs", ROOT / "scripts" / "lab_programs.py"
)
assert SPEC and SPEC.loader
programs = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(programs)

SAFE = {
    "len": len,
    "list": list,
    "set": set,
    "sorted": sorted,
    "sum": sum,
    "max": max,
    "min": min,
    "range": range,
    "abs": abs,
}
SPEED = {
    "dedupe_stable": {
        "kind": "speed",
        "function": "dedupe_stable",
        "output": "list",
        "names": ["dedupe_stable", "int", "list", "result", "seen", "set", "value", "values"],
        "calls": ["list", "set"],
        "methods": [["result", "append"], ["seen", "add"]],
    },
    "singles_sorted": {
        "kind": "speed",
        "function": "singles_sorted",
        "output": "list",
        "names": [
            "int",
            "list",
            "repeated",
            "result",
            "seen",
            "set",
            "singles_sorted",
            "sorted",
            "value",
            "values",
        ],
        "calls": ["list", "set", "sorted"],
        "methods": [
            ["repeated", "add"],
            ["repeated", "append"],
            ["result", "append"],
            ["result", "sort"],
            ["seen", "add"],
            ["seen", "append"],
        ],
    },
    "first_repeat": {
        "kind": "speed",
        "function": "first_repeat",
        "output": "int",
        "names": ["first_repeat", "int", "list", "seen", "set", "value", "values"],
        "calls": ["list", "set"],
        "methods": [["seen", "add"], ["seen", "append"]],
    },
}
SOLVE = {
    "kind": "solve",
    "function": "f",
    "output": "int",
    "calls": [
        "abs",
        "bool",
        "enumerate",
        "int",
        "len",
        "list",
        "max",
        "min",
        "range",
        "reversed",
        "set",
        "sorted",
        "sum",
    ],
}


def _inputs(rng):
    yield []
    yield [0]
    for _ in range(25):
        yield [rng.randint(-6, 6) for _ in range(rng.randint(0, 14))]
    yield [5, 1, 3, 1, 2, 4, 0]  # a min_coins-shaped input with a positive target


def _agree(source, closure, function, rng):
    namespace = {"__builtins__": SAFE}
    exec(compile(source, "candidate.py", "exec"), namespace)  # noqa: S102 - schema text, test only
    for values in _inputs(rng):
        try:
            expected = closure(list(values))
        except (ValueError, IndexError, TypeError):
            expected = "error"
        try:
            got = namespace[function](list(values))
        except (ValueError, IndexError, TypeError):
            got = "error"
        if isinstance(got, set) or isinstance(expected, set):
            got, expected = sorted(got), sorted(expected)
        assert got == expected, (source, values, got, expected)


def test_speed_programs_mean_what_they_say_and_follow_the_task_policy():
    rng = random.Random(3)
    for task in SPEED.values():
        found = list(programs.speed_programs(task))
        assert found, task["function"]
        for source, closure in found:
            assert programs.policy_ok(source, task), source
            _agree(source, closure, task["function"], rng)


def test_solve_programs_mean_what_they_say_and_follow_the_solve_policy():
    rng = random.Random(4)
    count = 0
    for name, schema in programs.SOLVE_SCHEMAS.items():
        for source, closure in schema("f"):
            assert programs.policy_ok(source, SOLVE), (name, source)
            _agree(source, closure, "f", rng)
            count += 1
    assert count > 200


def test_the_speed_policy_check_rejects_foreign_names_and_comparisons():
    task = SPEED["dedupe_stable"]
    assert not programs.policy_ok("def dedupe_stable(values):\n    x = []\n    return x\n", task)
    bad = (
        "def dedupe_stable(values):\n    for value in values:\n"
        "        if value in values:\n            return values\n"
    )
    assert not programs.policy_ok(bad, task)
    assert not programs.policy_ok("def f(values):\n    import os\n", SOLVE)


def test_schema_order_is_deterministic():
    first = [s for _, (s, _) in programs.programs(dict(SOLVE, examples=[]))]
    assert first == [s for _, (s, _) in programs.programs(dict(SOLVE, examples=[]))]
    assert json.dumps(first)  # plain strings


def test_constants_harvested_from_the_description_reach_the_parametric_schemas():
    task = dict(SOLVE, description="Number of index pairs i < j with values[i] + values[j] == 11.")
    assert programs.stated(task) == [11]
    constants = programs.constants(task)
    assert constants.index(11) == len(
        programs.TARGETS
    )  # stated constants come right after the plain range
    assert constants[len(programs.TARGETS) + 1] == 12  # then their neighbours (constant mutation)
    assert len(constants) == len(set(constants))
    assert programs.stated({"description": "rise by at least 8; 0 for an empty list. v1.5"}) == [
        8,
        0,
    ]
    sources = [s for name, (s, _) in programs.programs(task) if name == "pairs"]
    assert any("== 11" in s for s in sources)
    assert programs.mentions_stated("if a + b == 11:", task) and not programs.mentions_stated(
        "x == 1", task
    )
    rng = random.Random(5)
    for name in ("run", "pairs", "subsequence", "subarray"):
        for source, closure in programs.SOLVE_SCHEMAS[name]("f", [11, -4, 8]):
            assert programs.policy_ok(source, SOLVE), (name, source)
            _agree(source, closure, "f", rng)


def test_subarray_schema_counts_contiguous_sums():
    closures = {
        s.split("total == ")[1].split(":")[0]: c
        for s, c in programs.subarray_programs("f", [0, -4])
    }
    assert closures["0"]([-4, 0, 4, -6, -5]) == 2 and closures["0"]([0]) == 1
    assert closures["-4"]([2, 0, -6, 7, 3]) == 1


def _compiled(source, function):
    namespace: dict = {}
    exec(compile(source, "<candidate>", "exec"), namespace)  # noqa: S102 - test only, source is our own template
    return namespace[function]


def test_balanced_distinct_window_and_zigzag_schemas_agree_with_their_closures():
    cases = {
        "balanced": ("balanced_mod_l0", [3, 1, 2], 2),
        "distinct-windows": ("distinct_windows_l0", [-4, 0, 4, -6, -5], 4),
        "zigzag": ("zigzag_l0", [15, -11, -3, 5, -14], 4),
    }
    inputs = [
        [],
        [5],
        [3, 1, 2],
        [2, 2, 2, 2],
        [1, 4, 1, 4, 1, 4, 6, 2],
        [-5, 3, -1, 8, 0, 0, 7, -9, 2],
    ]
    for name, (function, example, expected) in cases.items():
        found = [
            (source, closure)
            for schema, (source, closure) in programs.programs(
                {
                    "kind": "solve",
                    "function": function,
                    "output": "int",
                    "description": "x 2 y",
                    "examples": [1],
                }
            )
            if schema == name
        ]
        assert found
        assert any(closure(example) == expected for _, closure in found)
        for source, closure in found:
            compiled = _compiled(source, function)
            assert [compiled(list(v)) for v in inputs] == [closure(list(v)) for v in inputs]
