import copy
import hashlib
import json

import pytest

from frame import genome as g


def made(root):
    """A small house with one organ, one network and one table of settings."""
    parts = {}
    for part, name, text in (
        ("organs", "theories", "x = 1\n"),
        ("organs", "goals", "y = 1\n"),
        ("networks", "reader", "w"),
        ("settings", "childhood", "{}"),
    ):
        path = f"organs/{name}/file"
        (root / "organs" / name).mkdir(parents=True)
        (root / path).write_text(text)
        parts.setdefault(part, {})[name] = {path: hashlib.sha256(text.encode()).hexdigest()}
    return {"schema": g.SCHEMA, "generation": 11, "parent": None, "pieces": {"ask": ["f", "own"]}, **parts}


def child_of(parent):
    return copy.deepcopy(parent) | {"parent": g.digest(parent), "generation": parent["generation"] + 1}


def test_a_whole_genome_may_live_and_its_name_does_not_depend_on_how_it_is_written(tmp_path):
    one = made(tmp_path)
    assert g.faults(one, tmp_path) == []
    assert g.digest(one) == g.digest(json.loads(json.dumps(one, indent=3)))
    assert g.digest(one) == g.digest(dict(reversed(one.items())))
    assert g.digest(one) != g.digest(one | {"pieces": {}})


def test_a_changed_or_missing_file_is_noticed(tmp_path):
    one = made(tmp_path)
    (tmp_path / "organs/theories/file").write_text("x = 2\n")
    (tmp_path / "organs/reader/file").unlink()
    assert g.faults(one, tmp_path) == ["organs, theories: organs/theories/file is not the file that the genome means",
                                       "networks, reader: organs/reader/file is not there"]


@pytest.mark.parametrize(
    "path",
    ["frame/genome.py", "../judge.py", "/etc/passwd", "organs/../frame/genome.py", "organs/loose.py", "organs\\x\\y", "tests/test_genome.py"],
)
def test_a_genome_can_name_nothing_outside_the_organs(tmp_path, path):
    one = made(tmp_path)
    one["organs"]["theories"] = {path: "0" * 64}
    assert any("outside" in fault for fault in g.faults(one, tmp_path))


def test_a_link_out_of_the_house_is_refused(tmp_path):
    house = tmp_path / "house"
    house.mkdir()
    one = made(house)
    secret = tmp_path / "secret"
    secret.write_text("x = 1\n")
    (house / "organs/theories/file").unlink()
    (house / "organs/theories/file").symlink_to(secret)
    assert g.faults(one, house) == ["organs, theories: organs/theories/file is not there"]


def test_broken_genomes_are_told_and_never_crash(tmp_path):
    for broken in ([], {}, {"schema": 1}, made(tmp_path) | {"organs": []}, {"extra": 1, "organs": {"a": {}}}):
        assert g.faults(broken, tmp_path)


def test_today_the_agent_may_change_its_formulas_and_nothing_else(tmp_path):
    parent = made(tmp_path)
    own = child_of(parent)
    own["pieces"] = {"ask": ["c", 1.0]}
    assert g.OPEN == 1
    assert g.overreach(parent, own) == []
    for part in g.NAMED_FILES:
        more = child_of(parent)
        more[part] = {}
        assert any(part in fault for fault in g.overreach(parent, more)), part


def test_one_organ_at_a_time_and_always_with_its_parent(tmp_path):
    parent = made(tmp_path)
    one = child_of(parent)
    one["organs"]["theories"] = {"organs/theories/file": "1" * 64}
    assert g.overreach(parent, one, step=3) == []
    one["organs"]["goals"] = {"organs/goals/file": "1" * 64}
    assert g.overreach(parent, one, step=3) == ["more than one organ was changed: goals, theories"]
    assert "the candidate does not name its parent" in g.overreach(parent, copy.deepcopy(parent))


def test_the_rights_only_grow_and_never_reach_the_frame():
    steps = [g.STEPS[n] for n in sorted(g.STEPS)]
    assert all(a <= b for a, b in zip(steps, steps[1:], strict=False))
    assert not any({"frame", "schema", "tests"} & step for step in steps)
