"""Aether_Lab adapter of Aether_Reverse: task choice, feedback prompt and submission documents (no network)."""

import importlib.util
import json
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("lab_submit", ROOT / "scripts" / "lab_submit.py")
lab = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(lab)

TASKS = {"schema": "lab-tasks@1", "tasks": {
    "count_distinct": {"description": "Number of distinct integers.", "function": "count_distinct", "output": "int",
                       "baseline": "def count_distinct(values):\n    return 0\n", "names": ["values"], "calls": ["len"],
                       "methods": [["result", "append"]], "syntax": "def"},
    "unique_sorted": {"description": "Sorted unique.", "function": "unique_sorted", "output": "list",
                      "baseline": "def unique_sorted(values):\n    return values\n", "names": ["values"], "calls": [],
                      "methods": [], "syntax": "def"}}}
KNOWN = "def unique_sorted(values):\n    return sorted(set(values))\n"


def record(task, verdict, novel=False, project="aether_reverse", reasons=("r",), sha="0" * 64):
    return {"project": {"id": project}, "task": {"id": task}, "verdict": verdict, "novel": novel,
            "reasons": list(reasons), "candidate": {"sha256": sha}}


def test_feedback_from_the_judge_is_in_the_prompt_and_only_reverse_records_count():
    records = [record("count_distinct", "rejected", reasons=("mixed: median ratio 1.01 below required 1.10",)),
               record("count_distinct", "rejected", project="lab", reasons=("not mine",))]
    prompt = lab.build_prompt("count_distinct", TASKS["tasks"]["count_distinct"], records, [])
    assert "median ratio 1.01" in prompt and "not mine" not in prompt


def test_saturated_tasks_are_skipped_and_fewest_attempts_go_first():
    import random

    records = [record("unique_sorted", "rejected")] * lab.SATURATION
    assert lab.choose_task(TASKS["tasks"], records, random.Random(1)) == "count_distinct"
    records += [record("count_distinct", "rejected")] * lab.SATURATION
    assert lab.choose_task(TASKS["tasks"], records, random.Random(1)) is None


def test_run_writes_valid_submissions_and_skips_known_solutions(tmp_path):
    import hashlib

    digest = hashlib.sha256(KNOWN.encode()).hexdigest()
    ledger = json.dumps(record("unique_sorted", "accepted", True, project="lab", sha=digest)) + "\n"
    files = {"tasks.json": json.dumps(TASKS).encode(), "evidence.jsonl": ledger.encode(),
             f"candidates/unique_sorted/{digest}.py": KNOWN.encode()}
    import itertools

    answers = itertools.chain(["```python\n" + KNOWN + "```", "def count_distinct(values):\n    return len(set(values))\n",
                               "not python ("], itertools.repeat("def count_distinct(values):\n    return len(set(values))\n"))
    written = lab.run(tmp_path, "c" * 40, 3, lambda prompt, deep=False: "PASS" if deep else next(answers),
                      datetime(2026, 12, 14, tzinfo=UTC), fetcher=files.get)
    assert not any(d["task"] == "unique_sorted" and d["source"] == KNOWN for d in written)
    for path in tmp_path.glob("*.json"):
        document = json.loads(path.read_text())
        assert document["schema"] == "lab-submission@1" and document["project"] == "aether_reverse"
        assert document["generator"]["kind"] == "model" and len(document["project_sha"]) == 40


def test_nothing_is_written_before_the_lab_publishes_its_tasks(tmp_path):
    assert lab.run(tmp_path, "c" * 40, 2, lambda p, deep=False: "", datetime.now(UTC), fetcher=lambda name: None) == []


def test_solve_tasks_are_described_by_rules_and_examples():
    task = {"kind": "solve", "description": "Largest slice sum.", "function": "max_subarray_sum", "output": "int",
            "baseline": "def max_subarray_sum(values):\n    return 0\n", "names": [], "calls": ["len"], "methods": [],
            "syntax": "rules", "rules": "No imports.", "examples": [{"input": [1, -2, 3], "output": 3}]}
    prompt = lab.build_prompt("max_subarray_sum", task, [], [])
    assert "correct on every input" in prompt and "[1, -2, 3] -> 3" in prompt and "faster" not in prompt


def test_submissions_carry_cost_and_a_forecast(tmp_path):
    files = {"tasks.json": json.dumps(TASKS).encode(), "evidence.jsonl": b""}
    import itertools

    counter = itertools.chain([(0, 0), (1, 120), (1, 120), (2, 260)], itertools.repeat((2, 260)))
    written = lab.run(tmp_path, "c" * 40, 2, lambda prompt, deep=False: "def count_distinct(values):\n    return 1\n",
                      datetime(2026, 12, 14, tzinfo=UTC), fetcher=files.get, usage=lambda: next(counter))
    assert written and written[0]["generator"]["cost"]["tokens"] == 120 and 0 < written[0]["prediction"]["p_accept"] < 1
    records = [record("count_distinct", "accepted", True), record("count_distinct", "rejected"),
               record("count_distinct", "rejected")]
    assert lab.forecast(records, "count_distinct", TASKS["tasks"]) < lab.forecast([], "count_distinct", TASKS["tasks"])


def test_live_motivation_steers_task_choice_toward_the_larger_knowledge_gap():
    import random

    # 4.105: motivation@1 (owner goal "lab novelty") replaces the outcome predictor: an unsolved task has the larger
    # knowledge gap, and the choice and its score travel with the submission
    records = [record("count_distinct", "accepted", True)] * 3 + [record("unique_sorted", "rejected")] * 2
    assert lab.choose_task(TASKS["tasks"], records, random.Random(1)) == "unique_sorted"
    assert lab.LAST_CHOICE["selection"] == "motivation@1" and lab.LAST_CHOICE["mode"] == "live"
    assert 0.0 < lab.LAST_CHOICE["score"] <= 1.0


def test_the_critic_may_replace_a_candidate_once():
    task = TASKS["tasks"]["count_distinct"]
    fixed = "def count_distinct(values):\n    return len(set(values))\n"
    assert lab.critique("x", task, lambda prompt, deep=False: "PASS") == ("x", False)
    assert lab.critique("x", task, lambda prompt, deep=False: fixed) == (fixed, True)


def test_the_lab_properties_are_stated_in_the_prompt_and_to_the_critic():
    task = {"kind": "solve", "description": "d", "function": "f", "rules": "r", "baseline": "def f(values):\n    return 0\n",
            "examples": [{"input": [1], "output": 1}], "properties": ["permutation", "reversal"], "methods": []}
    text = lab.build_prompt("f", task, [], [])
    assert "order of the values" in text and "reversed list" in text
    assert lab.properties_text({"properties": []}) == "" and lab.properties_text({}) == ""
    seen = []
    lab.critique("def f(values):\n    return 0\n", task, lambda prompt, deep=False: seen.append(prompt) or "PASS")
    assert "order of the values" in seen[0]


def test_slots_lost_to_known_or_broken_answers_are_retried_on_another_task(tmp_path):
    import hashlib

    digest = hashlib.sha256(KNOWN.encode()).hexdigest()
    ledger = json.dumps(record("unique_sorted", "accepted", True, project="lab", sha=digest)) + "\n"
    files = {"tasks.json": json.dumps(TASKS).encode(), "evidence.jsonl": ledger.encode(),
             f"candidates/unique_sorted/{digest}.py": KNOWN.encode()}
    prompts = []

    def generate(prompt, deep=False):
        if deep:
            return "PASS"
        prompts.append(prompt)
        if "unique_sorted" in prompt.split("Write exactly one Python function ")[1][:20]:
            return KNOWN
        return f"def count_distinct(values):\n    return len(set(values)) + {len(prompts)} * 0\n"

    written = lab.run(tmp_path, "c" * 40, 2, generate, datetime(2026, 12, 14, tzinfo=UTC), fetcher=files.get)
    assert len(written) == 2 and all(d["task"] == "count_distinct" for d in written)
    assert len(prompts) <= 4  # never more than two model answers per requested slot


def test_a_task_that_gave_a_known_answer_is_not_chosen_again_in_the_same_run():
    tasks = {"a": TASKS["tasks"]["count_distinct"], "b": TASKS["tasks"]["count_distinct"]}
    rng = __import__("random").Random(1)
    assert lab.choose_task(tasks, [], rng, frozenset({"a"})) == "b"
    assert lab.choose_task(tasks, [], rng, frozenset({"a", "b"})) is None


def test_a_saturated_task_returns_after_a_day():
    from datetime import UTC, datetime, timedelta

    now = datetime(2026, 12, 20, 12, 0, tzinfo=UTC)

    def stamped(hours_ago):
        rec = record("unique_sorted", "rejected")
        rec["created_at"] = (now - timedelta(hours=hours_ago)).isoformat()
        return rec

    fresh = [stamped(2)] * lab.SATURATION
    assert "unique_sorted" not in lab._open_tasks(TASKS["tasks"], fresh, frozenset(), now)
    old = [stamped(25)] * lab.SATURATION
    assert "unique_sorted" in lab._open_tasks(TASKS["tasks"], old, frozenset(), now)

def test_private_lab_fetch_requires_mounted_store_and_rejects_path_escape(tmp_path, monkeypatch):
    monkeypatch.delenv("AETHER_LAB_LEDGER_DIR", raising=False)
    assert lab.fetch("tasks.json") is None

    (tmp_path / "tasks.json").write_bytes(b'{"tasks": {}}')
    monkeypatch.setenv("AETHER_LAB_LEDGER_DIR", str(tmp_path))
    assert lab.fetch("tasks.json") == b'{"tasks": {}}'
    assert lab.fetch("../outside.json") is None
    assert lab.fetch("missing.json") is None

def test_private_lab_fetch_fails_closed_on_permission_error(tmp_path, monkeypatch):
    from pathlib import Path

    (tmp_path / "tasks.json").write_bytes(b"{}")
    monkeypatch.setenv("AETHER_LAB_LEDGER_DIR", str(tmp_path))
    original = Path.read_bytes

    def denied(path):
        if path.name == "tasks.json":
            raise PermissionError("denied")
        return original(path)

    monkeypatch.setattr(Path, "read_bytes", denied)
    assert lab.fetch("tasks.json") is None


def test_private_lab_adapter_has_no_public_ledger_url_fallback():
    source = (ROOT / "scripts" / "lab_submit.py").read_text(encoding="utf-8")
    assert "raw.githubusercontent.com/ecooorg/Aether_Lab" not in source

def test_private_lab_fetch_rejects_symlink_escape(tmp_path, monkeypatch):
    store = tmp_path / "private-store"
    store.mkdir()
    outside = tmp_path / "outside.json"
    outside.write_bytes(b"private")
    (store / "escape.json").symlink_to(outside)
    monkeypatch.setenv("AETHER_LAB_LEDGER_DIR", str(store))
    assert lab.fetch("escape.json") is None
