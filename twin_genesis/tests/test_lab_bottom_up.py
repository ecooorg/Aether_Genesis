"""Bottom-up search: rendered source equals the trusted callable and keeps the task's policy."""

import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import lab_bottom_up  # noqa: E402
import lab_programs  # noqa: E402

CALLS = [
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
]


def _task(examples: list[tuple[list[int], int]]) -> dict[str, object]:
    return {
        "kind": "solve",
        "output": "int",
        "function": "f",
        "calls": CALLS,
        "description": "",
        "examples": [{"input": i, "output": o} for i, o in examples],
    }


def _gap(values: list[int]) -> int:
    return max(
        (
            j - i
            for i in range(len(values))
            for j in range(i + 1, len(values))
            if values[j] - values[i] == 1
        ),
        default=0,
    )


def test_finds_a_pair_walk_and_source_equals_callable() -> None:
    inputs = [
        [3, 1, 2],
        [-8, 0, 8, -11, -10],
        [-9, -1, 6, -11, 4, -6, -11, -10],
        [1, -10, -5, -10, 5, 1],
    ]
    task = _task([(i, _gap(i)) for i in inputs])
    found = list(lab_bottom_up.bottom_up_programs(task, [0, 1]))
    assert found
    rng = random.Random(1)
    cases = [[rng.randint(-5, 5) for _ in range(rng.randint(0, 8))] for _ in range(60)]
    for source, function in found:
        assert lab_programs.policy_ok(source, task), source
        namespace: dict[str, object] = {}
        exec(source, namespace)  # our own generated test source, not a submission
        for values in cases:
            assert namespace["f"](list(values)) == function(list(values)), source  # type: ignore
    assert any(all(function(list(v)) == _gap(v) for v in cases) for _, function in found)


def test_list_output_and_missing_examples_yield_nothing() -> None:
    assert not list(lab_bottom_up.bottom_up_programs(_task([]), [0]))
    task = {**_task([([1], 1)]), "output": "list"}
    assert not list(lab_bottom_up.bottom_up_programs(task, [0]))
