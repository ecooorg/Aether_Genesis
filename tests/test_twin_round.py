"""The twin experiment's candidate step: an idea, a pretend model's code, nothing runs."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import twin_ideas  # noqa: E402
import twin_outside  # noqa: E402
import twin_round  # noqa: E402

CODE = "def choose_task(a):\n    return a\n\n\ndef forecast(a):\n    return 0.5\n"


AGENT, TWIN, REPOSITORY = "genesis", "twin_genesis", "ecooorg/Aether_Genesis"
SOURCES = {
    "src/aether_genesis/evolution.py": (
        "class ParentSelector:\n    def select(self, rows):\n        return rows[0]\n"
    ),
}


def make_twin(root: Path) -> Path:
    twin = root / TWIN
    rows = []
    for path, _ in twin_ideas.surfaces():
        target = twin / path
        target.parent.mkdir(parents=True, exist_ok=True)
        text = SOURCES.get(path, CODE)
        target.write_text(text, encoding="utf-8")
        data = text.encode()
        rows.append({"path": path, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})
    manifest = {
        "schema": "arena-twin-manifest@1",
        "repository": REPOSITORY,
        "source_commit": "0" * 40,
        "files": rows,
        "total_bytes": sum(row["bytes"] for row in rows),
    }
    (twin / "MANIFEST.json").write_text(json.dumps(manifest), encoding="utf-8")
    return twin


def writes(prompt: str) -> tuple[str, int]:
    path = prompt.split("\nFILE ", 1)[1].split("\n", 1)[0]
    body = prompt.split(f"\nFILE {path}\n", 1)[1].split("\nEND FILE", 1)[0]
    last = body.rstrip("\n").splitlines()[-1]
    edit = {"path": path, "find": last, "replace": last + "  # changed"}
    return json.dumps({"rationale": "a small change", "edits": [edit]}), 42


def test_round_makes_an_inert_candidate_and_leaves_the_twin_alone(tmp_path: Path) -> None:
    twin = make_twin(tmp_path)
    before = {p: p.read_bytes() for p in twin.rglob("*") if p.is_file()}
    report = twin_round.run_round(AGENT, "a1", None, tmp_path, writes)
    assert report["status"] == "candidate", report
    assert report["tokens"] == 42
    assert {p: p.read_bytes() for p in twin.rglob("*") if p.is_file()} == before
    made = tmp_path / "artifacts/siie-candidates" / report["task_id"]
    assert (made / "MANIFEST.json").is_file()
    assert (tmp_path / "out/sei-proposals" / f"{report['task_id']}.json").is_file()
    assert (tmp_path / twin_round.LEDGER).is_file()


def test_an_answer_that_cannot_be_applied_gets_one_repair(tmp_path: Path) -> None:
    make_twin(tmp_path)
    asked: list[str] = []

    def second_time(prompt: str) -> tuple[str, int]:
        asked.append(prompt)
        first = prompt.split("\n\nYour previous answer", 1)[0]
        return ("not json", 1) if len(asked) == 1 else writes(first)

    report = twin_round.run_round(AGENT, "a3", None, tmp_path, second_time)
    assert report["status"] == "candidate", report
    assert report["tokens"] == 43 and len(asked) == 2


def test_a_change_without_effect_is_told_to_the_model(tmp_path: Path) -> None:
    make_twin(tmp_path)
    asked: list[str] = []

    def listen(prompt: str) -> tuple[str, int]:
        asked.append(prompt)
        return writes(prompt)

    feedback = {"idea_id": "none", "status": "NO_EFFECT", "components": {}}
    twin_round.run_round(AGENT, "a4", feedback, tmp_path, listen)
    assert twin_round.NO_EFFECT in asked[0]


def test_edits_outside_the_offered_file_are_refused(tmp_path: Path) -> None:
    make_twin(tmp_path)

    def elsewhere(prompt: str) -> tuple[str, int]:
        edit = {"path": "scripts/twin_promote.py", "find": "a", "replace": "b"}
        return json.dumps({"rationale": "x", "edits": [edit]}), 1

    report = twin_round.run_round(AGENT, "a2", None, tmp_path, elsewhere)
    assert report["status"] == "no_candidate"
    assert not (tmp_path / "artifacts").exists()


def test_ideas_form_a_population_that_learns_from_verdicts() -> None:
    sources = {path: SOURCES.get(path, CODE) for path, _ in twin_ideas.surfaces()}
    ledger: dict = {}
    first = twin_ideas.propose(ledger, sources)
    assert len(ledger["population"]) == twin_ideas.POPULATION
    twin_ideas.learn(ledger, {"idea_id": first["id"], "status": "PASSED", "components": {}})
    energy = {idea["id"]: idea["energy"] for idea in ledger["population"]}
    assert energy[first["id"]] == max(energy.values()) > 2.5
    second = twin_ideas.propose(ledger, sources)
    assert second["text"]


def test_a_request_is_answered_and_the_idea_gets_its_own_cycle(tmp_path: Path) -> None:
    make_twin(tmp_path)
    component = next(iter(twin_outside.components()))
    twin_outside.run(AGENT, "ask", tmp_path, "k1", how="chat", context={"weakest": component})
    assert twin_outside.load(tmp_path)["request"]["status"] == "open"
    assert "## Code" in (tmp_path / twin_outside.BRIEF).read_text(encoding="utf-8")
    text = f"{component}: look twice\n\nanother thought"
    twin_outside.run(AGENT, "add", tmp_path, "k2", text=text, context={"weakest": component})
    queued = twin_outside.load(tmp_path)["ideas"]
    assert [row["text"] for row in queued] == ["look twice", "another thought"]
    report = twin_round.run_round(AGENT, "a9", None, tmp_path, writes, queued[0])
    assert report["idea"]["source"] == "outside" and report["idea"]["text"] == "look twice"
    ledger = json.loads((tmp_path / twin_round.LEDGER).read_text(encoding="utf-8"))
    assert ledger["outside_used"] == [queued[0]["id"]]
    twin_outside.run(AGENT, "drop", tmp_path, "k3", idea=queued[1]["id"])
    assert len(twin_outside.load(tmp_path)["ideas"]) == 1


def test_injection_becomes_a_candidate_without_the_model(tmp_path: Path) -> None:
    twin = tmp_path / "twin"
    twin.mkdir()
    (twin / "a.py").write_text("x = 1\n", encoding="utf-8")
    (twin / "MANIFEST.json").write_text(
        json.dumps({"files": [{"path": "a.py", "sha256": "0" * 64}]}), encoding="utf-8"
    )
    ready = {
        "rationale": "ready",
        "changes": [
            {"path": "a.py", "edits": [{"find": "x = 1", "replace": "x = 2"}]},
            {"path": "b.py", "content": "y = 3\n"},
        ],
    }
    why, changed = twin_round.apply_injection(ready, twin)
    made = twin_round.proposal("genesis", "G-1", twin, changed, why)
    assert [(c["operation"], c["path"]) for c in made["changes"]] == [
        ("update", "a.py"),
        ("create", "b.py"),
    ]
    assert made["changes"][1]["parent_sha256"] is None
    with pytest.raises(ValueError):
        twin_round.apply_injection(
            {"changes": [{"path": "a.py", "edits": [{"find": "no", "replace": "x"}]}]}, twin
        )
    assert twin_round.injection(tmp_path, "inj-../x") is None


def test_ideas_use_only_reachable_code_and_learn_from_refusals() -> None:
    entry = "def solve(task):\n    return used(task)\n\n\ndef used(task):\n    return task\n"
    entry += "\n\ndef forgotten():\n    return 0\n"
    assert twin_ideas.reachable({"scripts/lab_submit.py": entry}) == {"solve", "used"}
    ledger: dict = {}
    first = twin_ideas.propose(ledger, {"scripts/lab_submit.py": entry})
    assert "forgotten" not in first["text"]
    idea = next(i for i in ledger["population"] if i["id"] == first["id"])
    before = twin_ideas.value(ledger, idea)
    twin_ideas.learn(ledger, {"idea_id": first["id"], "status": "NO_EFFECT", "components": {}})
    assert twin_ideas.value(ledger, idea) < before == 0.5


def test_refused_changes_are_told_to_the_next_writer() -> None:
    ledger: dict = {}
    feedback = {"path": "a.py", "why": "sorted first", "status": "REJECTED"}
    twin_round.remember(ledger, feedback | {"components": {"solving": {"gain": -0.01}}})
    assert "'sorted first' -> made a score worse" in twin_round.lessons(ledger, "a.py")
    assert twin_round.lessons(ledger, "b.py") == ""
