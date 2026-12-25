"""The twin experiment's candidate step: an idea, a pretend model's code, nothing runs."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import twin_ideas  # noqa: E402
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
