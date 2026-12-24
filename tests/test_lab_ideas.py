import ast
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import lab_ideas  # noqa: E402
import lab_programs  # noqa: E402

TASK = {"kind": "solve", "calls": ["len", "max", "min", "range"]}


def test_each_idea_is_allowed_by_the_lab_policy_and_its_source_matches_its_callable():
    rng = random.Random(7)
    inputs = [[], [0]] + [[rng.randint(-9, 9) for _ in range(rng.randint(1, 9))] for _ in range(8)]
    programs = list(lab_ideas.idea_programs("f", [7]))
    assert len(programs) == len({source for source, _ in programs})
    for source, function in programs:
        assert lab_programs.policy_ok(source, TASK), source
        # the sources here are built by the module under test from fixed parts, never from input
        scope: dict = {}
        exec(compile(ast.parse(source), "idea", "exec"), scope)  # noqa: S102
        for values in inputs:
            assert scope["f"](list(values)) == function(list(values)), (source, values)


def test_parts_cross_into_a_program_no_whole_schema_offered():
    def wanted(values):
        return sum(x for x in values if x % 3 == 0)

    cases = [[3, 4, 6], [-9, 2], [5], []]
    assert any(all(f(v) == wanted(v) for v in cases) for _, f in lab_ideas.idea_programs("f"))
