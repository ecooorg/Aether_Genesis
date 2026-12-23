from __future__ import annotations

from aether_genesis.artifacts import ArtifactStore
from aether_genesis.evidence import EvidenceLedger
from aether_genesis.evolution import CandidateRunner, EvolutionEngine, PopulationArchive


def test_genesis_evolves_complete_project_copy_without_touching_target(tmp_path):
    project = tmp_path / "project"
    project.mkdir()
    (project / "module.py").write_text("VALUE = 1\n", encoding="utf-8")
    (project / "nested").mkdir()
    (project / "nested" / "other.py").write_text("OTHER = 7\n", encoding="utf-8")
    before = {
        p.relative_to(project).as_posix(): p.read_bytes()
        for p in project.rglob("*") if p.is_file()
    }

    ledger = EvidenceLedger(tmp_path / "events.db")
    archive = PopulationArchive(ledger, ArtifactStore(tmp_path / "artifacts"))
    engine = EvolutionEngine(ledger, archive, CandidateRunner())

    def evaluate(tree):
        value = (tree / "module.py").read_text(encoding="utf-8")
        return 1.0 if "VALUE = 1" not in value else 0.0

    result = engine.evolve_project_tree(
        project, evaluate_tree=evaluate, experiment_id="project-copy-test",
        max_candidates=4,
        seed=3,
        candidate_output_dir=tmp_path / "candidate-output",
    )
    assert result["status"] == "completed"
    assert result["selected_parent_sha256"]
    assert result["candidate_count"] == 4
    assert len({row["target"] for row in result["results"]}) == 2
    module_mutations = [
        row["mutation"] for row in result["results"] if row["target"] == "module.py"
    ]
    assert any(value.endswith("plus-one") for value in module_mutations)
    assert any(value.endswith("minus-one") for value in module_mutations)
    assert list((tmp_path / "candidate-output").glob("candidate-*"))
    assert result["candidate_count"] > 0
    assert any(row["accepted"] for row in result["results"])
    after = {
        p.relative_to(project).as_posix(): p.read_bytes()
        for p in project.rglob("*") if p.is_file()
    }
    assert after == before
    assert ledger.verify() == []


def test_genesis_project_evolution_rejects_symlink_and_size_overflow(tmp_path):
    project = tmp_path / "project"
    project.mkdir()
    (project / "module.py").write_text("VALUE = 1\n", encoding="utf-8")
    ledger = EvidenceLedger(tmp_path / "events.db")
    archive = PopulationArchive(ledger, ArtifactStore(tmp_path / "artifacts"))
    engine = EvolutionEngine(ledger, archive, CandidateRunner())

    outside = tmp_path / "outside.py"
    outside.write_text("VALUE = 1\n", encoding="utf-8")
    (project / "escape.py").symlink_to(outside)
    try:
        engine.evolve_project_tree(
            project, evaluate_tree=lambda _: 0.0, experiment_id="symlink",
        )
    except ValueError as exc:
        assert "symlink" in str(exc) or "real directory" in str(exc)
    else:
        raise AssertionError("symlink project tree must be rejected")

    (project / "escape.py").unlink()
    try:
        engine.evolve_project_tree(
            project,
            evaluate_tree=lambda _: 0.0,
            experiment_id="size-overflow",
            max_source_bytes=5,
        )
    except ValueError as exc:
        assert "byte limit" in str(exc)
    else:
        raise AssertionError("combined source payload limit must be enforced")
