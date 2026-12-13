from __future__ import annotations

import json
from pathlib import Path

from aether_genesis.benchmark import TaskCase, TaskSuite
from aether_genesis.research_controls import ImportedCurriculum
from scripts import import_ace_curriculum


def test_ace_import_runner_writes_suite_manifest_and_evidence(tmp_path: Path, monkeypatch) -> None:
    suite = TaskSuite(
        "ace.train.sum_even",
        "1",
        (TaskCase("sum-even-0000", [2, 4], 6),),
    )

    def fake_import(self, path: str, commit: str, *, partition: str):
        return ImportedCurriculum(
            suite, "ecooorg/Cognitive_Lab", commit, "b" * 64, partition, path
        )

    monkeypatch.setattr(
        import_ace_curriculum.AceCurriculumAdapter, "import_skill_file", fake_import
    )
    assert import_ace_curriculum.run(
        "a" * 40,
        "train",
        Path("artifacts/ace-curriculum"),
        skill_paths=["state/examples/ledger/skills/sum_even.json"],
        repository_root=tmp_path,
    ) == 0
    output = tmp_path / "artifacts" / "ace-curriculum"
    manifest = json.loads((output / "manifest.json").read_text(encoding="utf-8"))
    suite_file = output / "ace.train.sum_even.json"
    imported = json.loads(suite_file.read_text(encoding="utf-8"))
    assert manifest["suites"][0]["suite_sha256"] == suite.digest
    assert imported["source_code_executed"] is False
    assert imported["cases"][0]["expected"] == 6
    assert manifest["transfer_benchmarks"][0]["transfer_accuracy"] == 1.0
    assert manifest["transfer_benchmarks"][0]["generated_holdout_cases"] == 100
    assert manifest["transfer_benchmarks"][0]["holdout_kind"] == (
        "genesis_generated_public_not_ace_hidden_holdout"
    )
    assert (output / "evidence.sqlite3").is_file()


def test_ace_import_runner_rejects_movable_refs_unsafe_output_and_fake_holdout(
    tmp_path: Path,
) -> None:
    assert import_ace_curriculum.run(
        "main",
        "train",
        Path("artifacts/ace-curriculum"),
        repository_root=tmp_path,
    ) == 2
    assert import_ace_curriculum.run(
        "a" * 40,
        "train",
        Path("outside"),
        repository_root=tmp_path,
    ) == 2
    assert import_ace_curriculum.run(
        "a" * 40,
        "holdout",
        Path("artifacts/ace-curriculum"),
        repository_root=tmp_path,
    ) == 2
