"""Reverse spends no submission on what it already sent, on a broken rule, or (mostly) on a task it has solved."""

import importlib.util
import json
import random
from datetime import UTC, datetime
from pathlib import Path

SPEC = importlib.util.spec_from_file_location("lab_submit_memory", Path(__file__).parents[2] / "scripts/lab_submit.py")
lab = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(lab)

NODES = ["Module", "FunctionDef", "arguments", "arg", "Return", "Name", "Load", "Store", "Call", "Constant", "Assign",
         "Attribute", "Expr", "List"]
TASK = {"kind": "solve", "description": "Count.", "function": "f", "output": "int", "baseline": "", "names": [],
        "calls": ["len", "sum"], "methods": [], "rules": "rules", "syntax": "rules",
        "policy": {"nodes": NODES, "attributes": ["append"]}}
GOOD = "def f(values):\n    return len(values)\n"
DICT = "def f(values):\n    seen = {}\n    return len(seen)\n"


def record(task, verdict, sha="0" * 64):
    return {"project": {"id": lab.PROJECT}, "task": {"id": task}, "verdict": verdict, "novel": False, "reasons": [],
            "candidate": {"sha256": sha}}


def test_the_published_rules_are_checked_without_running_code():
    assert lab.policy_problem(GOOD, TASK) is None
    assert lab.policy_problem("def f(values):\n    out = []\n    out.append(1)\n    return len(out)\n", TASK) is None
    assert "Dict" in lab.policy_problem(DICT, TASK)
    assert "zip" in lab.policy_problem("def f(values):\n    return zip(values)\n", TASK)
    assert ".insert" in lab.policy_problem("def f(values):\n    return values.insert(1)\n", TASK)
    assert lab.policy_problem("def g(values):\n    return 1\n", TASK) and lab.policy_problem("def f(", TASK)


def test_a_revision_that_breaks_a_rule_is_dropped_and_a_broken_answer_is_repaired_once():
    assert lab.improve(GOOD, TASK, lambda prompt, deep=False: DICT) == (
        GOOD, {"critic_revised": False, "critic_refused": True})
    source, marks = lab.improve(DICT, TASK, lambda prompt, deep=False: "PASS" if deep else GOOD)
    assert source == GOOD and marks == {"critic_revised": False, "repaired": True}


def test_unjudged_work_is_not_sent_again_and_fills_its_task(tmp_path):
    queue = tmp_path / "queue" / "1"
    queue.mkdir(parents=True)
    (queue / "a.json").write_text(json.dumps({"task": "t", "source": GOOD}))
    (queue / "broken.json").write_text("[")
    waiting = lab.sent_waiting(tmp_path / "queue", [])
    assert [r["verdict"] for r in waiting] == ["pending"]
    assert lab.sent_waiting(tmp_path / "queue", [record("t", "rejected", waiting[0]["candidate"]["sha256"])]) == []
    files = {"tasks.json": json.dumps({"tasks": {"t": TASK}}).encode()}
    assert lab.run(tmp_path / "out", "c" * 40, 1, lambda prompt, deep=False: "PASS" if deep else GOOD,
                   datetime(2026, 12, 24, tzinfo=UTC), fetcher=files.get, queue=tmp_path / "queue") == []
    assert lab._open_tasks({"t": TASK}, waiting * lab.WAITING_LIMIT, frozenset()) == {}


def test_unsolved_tasks_come_first():
    tasks, records = {"done": TASK, "new": TASK}, [record("done", "accepted")]
    picks = [lab.choose_task(tasks, records, random.Random(seed)) for seed in range(60)]
    assert picks.count("new") > 45
    assert lab.choose_task({"done": TASK}, records, random.Random(1)) == "done"
