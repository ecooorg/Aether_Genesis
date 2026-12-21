import json
from pathlib import Path

from scripts import stage_b_shadow as shadow


def test_focus_rotates_over_unsolved_tasks_only(tmp_path: Path) -> None:
    solved = {"best": {"correct": 40, "cases": 40}}
    archive = {"sum_of_values": solved, "maximum_or_zero": solved}
    first = shadow.focus_tasks(archive, tmp_path)
    assert len(first) == shadow.TASKS_PER_CYCLE
    assert "sum_of_values" not in first and "maximum_or_zero" not in first
    (tmp_path / "generations.jsonl").write_text("{}\n")
    assert shadow.focus_tasks(archive, tmp_path) != first


def test_archive_keeps_a_best_only_for_a_strictly_better_hidden_score(tmp_path: Path) -> None:
    source = "def solve(values):\n    return 0\n"
    candidates = {
        "candidates": {"sum_of_values": [{"source": source, "model": "m", "valid": True}]}
    }
    (tmp_path / "c.json").write_text(json.dumps(candidates))

    def report(correct: int) -> None:
        tasks = {
            "sum_of_values": {
                "candidates": [{"correct": correct, "cases": 40, "source_sha256": "s"}]
            }
        }
        (tmp_path / "r.json").write_text(json.dumps({"source_commit": "a", "tasks": tasks}))

    evo = tmp_path / "evo"
    report(10)
    first = shadow.archive_generation(evo, tmp_path / "c.json", tmp_path / "r.json", "1")
    report(10)
    second = shadow.archive_generation(evo, tmp_path / "c.json", tmp_path / "r.json", "2")
    report(25)
    third = shadow.archive_generation(evo, tmp_path / "c.json", tmp_path / "r.json", "3")
    assert [len(x["improvements"]) for x in (first, second, third)] == [1, 0, 1]
    saved = json.loads((evo / "archive" / "sum_of_values.json").read_text())
    assert saved["best"]["correct"] == 25 and len(saved["history"]) == 2
    assert len((evo / "generations.jsonl").read_text().splitlines()) == 3
    journal = [json.loads(line) for line in (evo / "generations.jsonl").read_text().splitlines()]
    kept = [i for line in journal for i in line["improvements"]]
    assert [i["to"] for i in kept] == [10, 25]
    # every improvement keeps its program
    assert all(i["source"] and i["source_sha256"] == "s" for i in kept)
