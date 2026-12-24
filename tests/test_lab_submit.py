"""Aether_Lab adapter of Aether_Genesis: deterministic call-chain search, no execution."""

import hashlib
import importlib.util
import json
from datetime import UTC, datetime
from pathlib import Path

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / "scripts" / "lab_submit.py").exists()
)
SPEC = importlib.util.spec_from_file_location(
    "genesis_lab_submit", ROOT / "scripts" / "lab_submit.py"
)
assert SPEC and SPEC.loader
lab = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(lab)

TASKS = {
    "tasks": {
        "count_distinct": {
            "function": "count_distinct",
            "output": "int",
            "calls": ["len", "list", "set"],
        },
        "unique_sorted": {
            "function": "unique_sorted",
            "output": "list",
            "calls": ["list", "set", "sorted"],
        },
    }
}


def test_search_space_is_typed_bounded_and_deterministic():
    ints = lab.expressions(["len", "list", "set"], "int")
    assert "len(set(values))" in ints and all(e.startswith("len(") for e in ints)
    lists = lab.expressions(["list", "set", "sorted"], "list")
    assert "sorted(set(values))" in lists and "len(values)" not in lists
    assert "set(set(values))" not in lists
    assert lab.expressions(["len", "list", "set"], "int") == ints


def test_plan_skips_solved_tasks_and_already_judged_expressions():
    src = lab.source_for("count_distinct", "len(set(values))")
    judged = {
        "project": {"id": "aether_genesis"},
        "task": {"id": "unique_sorted"},
        "verdict": "rejected",
        "candidate": {
            "sha256": hashlib.sha256(
                lab.source_for("unique_sorted", "list(values)").encode()
            ).hexdigest()
        },
    }
    solved = {
        "project": {"id": "aether_genesis"},
        "task": {"id": "count_distinct"},
        "verdict": "accepted",
        "candidate": {"sha256": hashlib.sha256(src.encode()).hexdigest()},
    }
    picks = lab.plan(TASKS["tasks"], [judged, solved], set(), 50)
    assert picks and all(task == "unique_sorted" for task, _ in picks)
    assert lab.source_for("unique_sorted", "list(values)") not in [s for _, s in picks]


def test_run_writes_submissions_that_use_the_search_kind(tmp_path):
    files = {"tasks.json": json.dumps(TASKS).encode(), "evidence.jsonl": b""}
    written = lab.run(
        tmp_path / "out",
        tmp_path / "none",
        "d" * 40,
        4,
        datetime(2026, 12, 14, tzinfo=UTC),
        fetcher=files.get,
    )
    assert len(written) == 4 and {d["task"] for d in written} == set(TASKS["tasks"])
    assert all(
        d["generator"]["kind"] == "search" and d["project"] == "aether_genesis" for d in written
    )
    again = lab.run(
        tmp_path / "out2",
        tmp_path / "out",
        "d" * 40,
        4,
        datetime(2026, 12, 14, tzinfo=UTC),
        fetcher=files.get,
    )
    assert not {d["source"] for d in again} & {d["source"] for d in written}


def test_nothing_is_written_before_the_lab_publishes_tasks(tmp_path):
    assert lab.run(tmp_path, tmp_path, "d" * 40, 2, datetime.now(UTC), fetcher=lambda n: None) == []


def test_submissions_carry_a_forecast_and_search_time(tmp_path):
    files = {"tasks.json": json.dumps(TASKS).encode(), "evidence.jsonl": b""}
    written = lab.run(
        tmp_path / "out",
        tmp_path / "none",
        "d" * 40,
        2,
        datetime(2026, 12, 14, tzinfo=UTC),
        fetcher=files.get,
    )
    assert all(d["prediction"] == {"p_accept": 0.5} for d in written)
    assert all(d["generator"]["cost"]["seconds"] >= 0 for d in written)


def test_skill_acquisition_runs_declarative_chains_on_examples_and_translates_them():
    task = {
        "function": "f",
        "output": "list",
        "calls": ["sorted"],
        "kind": "solve",
        "examples": [
            {"input": [3, 1, 2], "output": [3, 2, 1]},
            {"input": [5, -1], "output": [5, -1]},
        ],
    }
    found = lab.acquire(task)
    assert "(sorted(values))[::-1]" in found
    assert lab.acquire({"examples": []}) == []


def test_the_ucb_allocator_splits_the_budget_and_favours_the_strategy_that_finds_novelty():
    def rec(strategy, novel):
        return {
            "project": {"id": "aether_genesis"},
            "task": {"id": "t"},
            "verdict": "accepted",
            "novel": novel,
            "generator": {"name": f"genesis-{strategy}", "cost": {"seconds": 0.01}},
        }

    fresh = lab.allocate([], 4)
    assert sum(fresh.values()) == 4 and all(fresh.values())
    records = [rec("skill-acquisition", True)] * 6 + [rec("call-chain-search", False)] * 6
    shares = lab.allocate(records, 6)
    assert shares["skill-acquisition"] > shares["call-chain-search"]


def test_chains_are_interpreted_call_by_call():
    assert lab.chain_of("len(set(values))") == ["len", "set"]
    assert lab.chain_function("sorted(set(values))")([3, 1, 3]) == [1, 3]
    assert lab.chain_function("values")([2, 1]) == [2, 1]


def test_pre_filter_keeps_only_chains_that_match_examples_and_properties():
    task = {
        "function": "unique_sorted",
        "output": "list",
        "calls": ["list", "set", "sorted"],
        "examples": [
            {"input": [3, 1, 2], "output": [1, 2, 3]},
            {"input": [5, 5, 1, 2, 5], "output": [1, 2, 5]},
        ],
        "properties": ["permutation", "duplication"],
    }
    picks = lab.plan({"unique_sorted": task}, [], set(), 50)
    sources = [s for _, s in picks]
    assert lab.source_for("unique_sorted", "sorted(set(values))") in sources
    assert lab.source_for("unique_sorted", "sorted(values)") not in sources  # keeps repeats
    assert lab.source_for("unique_sorted", "set(values)") not in sources  # not a list
    assert all(
        lab.consistent(lab.chain_function(s.split("return ")[1].strip()), task) for s in sources
    )


def test_a_property_rules_out_a_chain_that_matches_the_examples_by_chance():
    task = {"examples": [{"input": [1, 2], "output": [1, 2]}], "properties": ["reversal"]}
    assert not lab.consistent(lambda v: list(v), task)
    assert lab.consistent(lambda v: sorted(v), task)
    assert lab.consistent(lambda v: v, {"examples": []})  # older contract: nothing to check
    broken = {"examples": [{"input": [1], "output": 0}]}
    assert not lab.consistent(lambda v: int("x"), broken)  # an error is a mismatch


def test_tasks_without_a_consistent_chain_get_no_submission(tmp_path):
    tasks = {
        "tasks": {
            "balanced_brackets": {
                "function": "balanced_brackets",
                "output": "int",
                "calls": ["len", "list", "set", "sorted"],
                # contradictory examples: no chain and no program can match both
                "examples": [{"input": [1, 2], "output": 1}, {"input": [1, 2], "output": 0}],
                "properties": [],
            }
        }
    }
    files = {"tasks.json": json.dumps(tasks).encode(), "evidence.jsonl": b""}
    now = datetime.now(UTC)
    assert lab.run(tmp_path / "o", tmp_path / "n", "d" * 40, 4, now, fetcher=files.get) == []


def test_a_chain_that_fails_on_an_empty_list_is_not_submitted():
    task = {"examples": [{"input": [3, 1, 2], "output": 3}], "properties": ["permutation"]}
    assert not lab.consistent(lab.chain_function("max(values)"), task)
    assert lab.consistent(lab.chain_function("len(values)"), task)


def test_declared_properties_are_also_checked_on_random_inputs():
    """2026-12-18: keeping a property on the examples only is not enough."""
    task = {"examples": [{"input": [1, 2, 3], "output": 1}], "properties": ["permutation"]}

    def first_if_long(values):  # order-insensitive on [1, 2, 3] only by accident
        return 1 if len(values) == 3 else (values[0] if values else 0)

    assert not lab.consistent(first_if_long, task)
    assert lab.consistent(lambda v: 1 if len(v) == 3 else len(set(v)), task)
    assert len(lab.RANDOM_INPUTS) == 40 and lab.RANDOM_INPUTS == lab._random_inputs()


def test_the_lab_store_is_read_only_from_the_mounted_folder(tmp_path, monkeypatch):
    monkeypatch.delenv("AETHER_LAB_LEDGER_DIR", raising=False)
    assert lab.fetch("tasks.json") is None
    store = tmp_path / "store"
    store.mkdir()
    (store / "tasks.json").write_bytes(b"{}")
    (tmp_path / "outside.json").write_bytes(b"{}")
    monkeypatch.setenv("AETHER_LAB_LEDGER_DIR", str(store))
    assert lab.fetch("tasks.json") == b"{}"
    assert lab.fetch("../outside.json") is None


def test_an_unreadable_store_turns_the_run_red(tmp_path, monkeypatch):
    monkeypatch.delenv("AETHER_LAB_LEDGER_DIR", raising=False)
    argv = ["lab_submit", "--out", str(tmp_path), "--existing", str(tmp_path), "--project-sha", "d"]
    monkeypatch.setattr("sys.argv", argv)
    assert lab.main() == 1


def test_programs_using_the_stated_constants_come_first_and_behaviors_do_not_repeat() -> None:
    task = {"description": "Number of items greater than 4; 0 if there are none."}
    functions = {
        "len(values)": lambda values: len(values),
        "a = 0; x > 4": lambda values: sum(x > 4 for x in values),
        "a = 0; x > 4 # again": lambda values: sum(x > 4 for x in values),
    }
    queue = [(source, "s") for source in functions]
    kept = lab._most_trusted(queue, task, functions)
    assert [source for source, _ in kept] == ["a = 0; x > 4", "len(values)"]
