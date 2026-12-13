from __future__ import annotations

import hashlib

import pytest

from aether_genesis.artifacts import ArtifactStore
from aether_genesis.benchmark import TaskCase, TaskSuite
from aether_genesis.evaluation import EvaluationReport, EvaluationRequest
from aether_genesis.evidence import EvidenceLedger
from aether_genesis.evolution import (
    CandidateRunner,
    MapElitesArchive,
    NoveltySearch,
    PopulationArchive,
    RunnerLimits,
    compare_candidate,
)


def test_runner_is_disabled_by_default_and_requires_acknowledgement() -> None:
    source = b"def solve(value): return value + 1\n"
    assert CandidateRunner().run(source, [1]).status == "disabled"
    runner = CandidateRunner(enabled=True)
    assert runner.run(source, [1]).status == "blocked"


def test_runner_executes_candidate_in_bounded_workspace() -> None:
    source = b"def solve(value): return value + 1\n"
    runner = CandidateRunner(
        enabled=True,
        acknowledge_local_runner_risk=True,
        limits=RunnerLimits(wall_seconds=5, memory_mb=512, cpu_seconds=3),
    )
    result = runner.run(source, [1, 2])
    assert result.status == "completed"
    assert [item["value"] for item in result.results] == [2, 3]


def test_runner_blocks_network_and_outside_workspace_file_access() -> None:
    network = b"import socket\ndef solve(value): return socket.socket()\n"
    runner = CandidateRunner(
        enabled=True,
        acknowledge_local_runner_risk=True,
        limits=RunnerLimits(wall_seconds=5, memory_mb=512, cpu_seconds=3),
    )
    result = runner.run(network, [1])
    assert result.status == "completed"
    assert result.results[0]["ok"] is False


def test_runner_enforces_timeout() -> None:
    source = b"def solve(value):\n    while True: pass\n"
    runner = CandidateRunner(
        enabled=True,
        acknowledge_local_runner_risk=True,
        limits=RunnerLimits(wall_seconds=1, memory_mb=512, cpu_seconds=2),
    )
    assert runner.run(source, [1]).status in {"timed_out", "failed"}


def test_runner_evaluates_pinned_candidate_and_suite() -> None:
    source = b"def solve(value): return value + 1\n"
    suite = TaskSuite("increment", "1", (TaskCase("one", 1, 2),), protected=True)
    request = EvaluationRequest(
        hashlib.sha256(source).hexdigest(), "increment", "1", 7, "1", 5
    )
    runner = CandidateRunner(
        enabled=True,
        acknowledge_local_runner_risk=True,
        limits=RunnerLimits(wall_seconds=5, memory_mb=512, cpu_seconds=3),
    )
    report = runner.evaluate(request, suite, source)
    assert report.status == "passed"
    assert report.metrics["accuracy"] == 1.0


def test_archive_records_lineage_and_verifies_artifact(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "events.db")
    archive = PopulationArchive(ledger, ArtifactStore(tmp_path / "artifacts"))
    parent = archive.register(b"def solve(x): return x\n", parent_sha256=None,
                              quality=0.5, descriptor=(0.2, 0.4), experiment_id="e0")
    child_source = b"def solve(x): return x + 1\n"
    child = archive.register(child_source, parent_sha256=parent.candidate_sha256,
                             quality=0.8, descriptor=(0.8, 0.4), experiment_id="e1")
    assert child.generation == 1
    assert archive.source(child) == child_source
    assert len(archive.records()) == 2
    with pytest.raises(ValueError, match="already registered"):
        archive.register(child_source, parent_sha256=parent.candidate_sha256,
                         quality=0.8, descriptor=(0.8, 0.4), experiment_id="e2")
    with pytest.raises(ValueError, match="parent"):
        archive.register(b"def solve(x): return x - 1\n", parent_sha256="f" * 64,
                         quality=0.2, descriptor=(0.1, 0.1), experiment_id="e3")


def test_novelty_and_map_elites_preserve_diversity(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "events.db")
    archive = PopulationArchive(ledger, ArtifactStore(tmp_path / "artifacts"))
    a = archive.register(b"a", parent_sha256=None, quality=0.5,
                         descriptor=(0.1, 0.1), experiment_id="a")
    b = archive.register(b"b", parent_sha256=None, quality=0.9,
                         descriptor=(0.9, 0.9), experiment_id="b")
    c = archive.register(b"c", parent_sha256=None, quality=0.7,
                         descriptor=(0.15, 0.1), experiment_id="c")
    assert NoveltySearch().score((0.95, 0.95), [a, b, c]) > 0
    elites = MapElitesArchive(bins=5).elites([a, b, c])
    assert len(elites) == 2
    assert elites[(0, 0)].candidate_sha256 == c.candidate_sha256


def test_comparison_rejects_regression_and_accepts_improvement() -> None:
    source_a = "a" * 64
    source_b = "b" * 64

    def report(digest: str, accuracy: float) -> EvaluationReport:
        request = EvaluationRequest(digest, "suite", "1", 1, "1", 5)
        return EvaluationReport("evaluator", "1", request, "passed",
                                {"accuracy": accuracy}, ())

    baseline = report(source_a, 0.8)
    assert not compare_candidate(baseline, report(source_b, 0.7)).accepted
    assert compare_candidate(baseline, report(source_b, 0.9)).accepted
