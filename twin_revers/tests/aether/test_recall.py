"""Recall by analogy: only Reverse's own accepted answers of other tasks, with a control arm."""

import importlib.util
import random
from pathlib import Path

SPEC = importlib.util.spec_from_file_location("lab_submit_recall", Path(__file__).parents[2] / "scripts/lab_submit.py")
lab = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(lab)

TASKS = {name: {"kind": "solve", "description": text} for name, text in {
    "a": "Number of index pairs with sum zero.", "b": "Number of index triples with sum zero.",
    "c": "Length of the longest increasing run."}.items()}


def record(task, project=lab.PROJECT, verdict="accepted"):
    return {"project": {"id": project}, "task": {"id": task}, "verdict": verdict, "candidate": {"sha256": task * 3}}


def test_recalls_only_own_accepted_answers_of_other_tasks():
    records = [record("a"), record("b"), record("c", project="aether_lab"), record("c", verdict="rejected")]
    assert lab.similar_solved("a", TASKS, records) == [("b", "bbb")]


def test_both_arms_are_marked_and_only_one_shows_the_answer():
    seen = {}
    for seed in range(20):
        text, mark = lab.recall("a", TASKS, [record("b")], random.Random(seed), lambda name: b"def f(values): pass\n")
        seen[mark["arm"]] = text
    assert seen["control"] == "" and "def f(values)" in seen["recall"]
    assert lab.recall("a", TASKS, [], random.Random(0), lambda name: None) == ("", {})
