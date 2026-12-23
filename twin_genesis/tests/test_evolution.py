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
from aether_genesis.experiment_queue import ExperimentQueue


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
    network = b"def solve(value):\n    import socket\n    return socket.socket()\n"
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
    request = EvaluationRequest(hashlib.sha256(source).hexdigest(), "increment", "1", 7, "1", 5)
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
    parent = archive.register(
        b"def solve(x): return x\n",
        parent_sha256=None,
        quality=0.5,
        descriptor=(0.2, 0.4),
        experiment_id="e0",
    )
    child_source = b"def solve(x): return x + 1\n"
    child = archive.register(
        child_source,
        parent_sha256=parent.candidate_sha256,
        quality=0.8,
        descriptor=(0.8, 0.4),
        experiment_id="e1",
    )
    assert child.generation == 1
    assert archive.source(child) == child_source
    assert len(archive.records()) == 2
    with pytest.raises(ValueError, match="already registered"):
        archive.register(
            child_source,
            parent_sha256=parent.candidate_sha256,
            quality=0.8,
            descriptor=(0.8, 0.4),
            experiment_id="e2",
        )
    with pytest.raises(ValueError, match="parent"):
        archive.register(
            b"def solve(x): return x - 1\n",
            parent_sha256="f" * 64,
            quality=0.2,
            descriptor=(0.1, 0.1),
            experiment_id="e3",
        )


def test_novelty_and_map_elites_preserve_diversity(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "events.db")
    archive = PopulationArchive(ledger, ArtifactStore(tmp_path / "artifacts"))
    a = archive.register(
        b"a", parent_sha256=None, quality=0.5, descriptor=(0.1, 0.1), experiment_id="a"
    )
    b = archive.register(
        b"b", parent_sha256=None, quality=0.9, descriptor=(0.9, 0.9), experiment_id="b"
    )
    c = archive.register(
        b"c", parent_sha256=None, quality=0.7, descriptor=(0.15, 0.1), experiment_id="c"
    )
    assert NoveltySearch().score((0.95, 0.95), [a, b, c]) > 0
    elites = MapElitesArchive(bins=5).elites([a, b, c])
    assert len(elites) == 2
    assert elites[(0, 0)].candidate_sha256 == c.candidate_sha256


def test_comparison_rejects_regression_and_accepts_improvement() -> None:
    source_a = "a" * 64
    source_b = "b" * 64

    def report(digest: str, accuracy: float) -> EvaluationReport:
        request = EvaluationRequest(digest, "suite", "1", 1, "1", 5)
        return EvaluationReport("evaluator", "1", request, "passed", {"accuracy": accuracy}, ())

    baseline = report(source_a, 0.8)
    assert not compare_candidate(baseline, report(source_b, 0.7)).accepted
    assert compare_candidate(baseline, report(source_b, 0.9)).accepted


def test_parent_selector_is_deterministic_and_prefers_quality_novelty(tmp_path) -> None:
    from aether_genesis.evolution import ParentSelector
    from aether_genesis.parent_selection import ParentSelector as ModularParentSelector

    assert ParentSelector is ModularParentSelector

    ledger = EvidenceLedger(tmp_path / "events.db")
    archive = PopulationArchive(ledger, ArtifactStore(tmp_path / "artifacts"))
    first = archive.register(
        b"first", parent_sha256=None, quality=0.5, descriptor=(0.1, 0.1), experiment_id="p1"
    )
    second = archive.register(
        b"second", parent_sha256=None, quality=0.9, descriptor=(0.9, 0.9), experiment_id="p2"
    )
    selector = ParentSelector()
    assert selector.select([first, second]) == second
    assert selector.select([second, first]) == second


def test_evolution_engine_archives_only_passing_improvement(tmp_path) -> None:
    from aether_genesis.evolution import EvolutionEngine

    ledger = EvidenceLedger(tmp_path / "events.db")
    archive = PopulationArchive(ledger, ArtifactStore(tmp_path / "artifacts"))
    parent_source = b"def solve(value): return 2 if value == 1 else -1\n"
    parent = archive.register(
        parent_source,
        parent_sha256=None,
        quality=0.5,
        descriptor=(0.1, 0.1),
        experiment_id="parent",
    )
    candidate_source = b"def solve(value): return value + 1\n"
    suite = TaskSuite(
        "increment",
        "1",
        (TaskCase("one", 1, 2), TaskCase("two", 2, 3)),
        protected=True,
    )
    candidate_request = EvaluationRequest(
        hashlib.sha256(candidate_source).hexdigest(), "increment", "1", 3, "1", 5
    )
    baseline_request = EvaluationRequest(parent.candidate_sha256, "increment", "1", 3, "1", 5)
    runner = CandidateRunner(
        enabled=True,
        acknowledge_local_runner_risk=True,
        limits=RunnerLimits(wall_seconds=5, memory_mb=512, cpu_seconds=3),
    )
    baseline = runner.evaluate(baseline_request, suite, parent_source)
    assert baseline.status == "completed"
    assert baseline.metrics["accuracy"] == 0.5
    engine = EvolutionEngine(ledger, archive, runner)
    trial = engine.trial(
        candidate_source,
        parent=parent,
        request=candidate_request,
        suite=suite,
        baseline=baseline,
        experiment_id="child-1",
        descriptor=(0.8, 0.8),
    )
    assert trial.comparison.accepted
    assert trial.archived_candidate is not None
    assert trial.archived_candidate.parent_sha256 == parent.candidate_sha256
    assert trial.event_sequence > 0


def test_evolution_engine_records_rejected_candidate_without_archiving(tmp_path) -> None:
    from aether_genesis.evolution import EvolutionEngine

    ledger = EvidenceLedger(tmp_path / "events.db")
    archive = PopulationArchive(ledger, ArtifactStore(tmp_path / "artifacts"))
    parent = archive.register(
        b"parent", parent_sha256=None, quality=0.9, descriptor=(0.1,), experiment_id="p"
    )
    source = b"def solve(value): return value\n"
    suite = TaskSuite("s", "1", (TaskCase("x", 1, 2),), protected=True)
    request = EvaluationRequest(hashlib.sha256(source).hexdigest(), "s", "1", 1, "1", 5)
    baseline = EvaluationReport(
        "genesis.local-restricted-runner",
        "0.1",
        EvaluationRequest(parent.candidate_sha256, "s", "1", 1, "1", 5),
        "passed",
        {"accuracy": 1.0},
        (),
    )
    runner = CandidateRunner(enabled=False)
    trial = EvolutionEngine(ledger, archive, runner).trial(
        source,
        parent=parent,
        request=request,
        suite=suite,
        baseline=baseline,
        experiment_id="rejected",
        descriptor=(0.5,),
    )
    assert not trial.comparison.accepted
    assert trial.archived_candidate is None
    assert any(event["event_type"] == "evolution.candidate.compared" for event in ledger.events())


def test_evaluator_rejects_unpinned_suite_version(tmp_path) -> None:
    source = b"def solve(value): return value\n"
    suite = TaskSuite("identity", "2", (TaskCase("one", 1, 1),), protected=True)
    request = EvaluationRequest(hashlib.sha256(source).hexdigest(), "identity", "1", 1, "1", 5)
    runner = CandidateRunner(enabled=False)
    with pytest.raises(ValueError, match="task suite"):
        runner.evaluate(request, suite, source)


def test_rejected_candidate_artifact_is_preserved(tmp_path) -> None:
    from aether_genesis.evolution import EvolutionEngine

    ledger = EvidenceLedger(tmp_path / "events.db")
    artifacts = ArtifactStore(tmp_path / "artifacts")
    archive = PopulationArchive(ledger, artifacts)
    parent = archive.register(
        b"parent", parent_sha256=None, quality=1.0, descriptor=(0.1,), experiment_id="parent"
    )
    source = b"candidate rejected"
    suite = TaskSuite("suite", "1", (TaskCase("x", 1, 1),), protected=True)
    request = EvaluationRequest(hashlib.sha256(source).hexdigest(), "suite", "1", 1, "1", 5)
    baseline = EvaluationReport(
        "genesis.local-restricted-runner",
        "0.1",
        EvaluationRequest(parent.candidate_sha256, "suite", "1", 1, "1", 5),
        "passed",
        {"accuracy": 1.0},
        (),
    )
    trial = EvolutionEngine(ledger, archive, CandidateRunner(enabled=False)).trial(
        source,
        parent=parent,
        request=request,
        suite=suite,
        baseline=baseline,
        experiment_id="rejected",
        descriptor=(0.2,),
    )
    assert trial.archived_candidate is None
    event = next(
        item for item in ledger.events() if item["event_type"] == "evolution.candidate.compared"
    )
    assert artifacts.get(event["payload"]["artifact_sha256"]) == source


def test_comparison_allows_improvement_but_rejects_new_failures() -> None:
    request_a = EvaluationRequest("a" * 64, "suite", "1", 1, "1", 5)
    request_b = EvaluationRequest("b" * 64, "suite", "1", 1, "1", 5)
    baseline = EvaluationReport(
        "evaluator",
        "1",
        request_a,
        "completed",
        {"accuracy": 0.5},
        ("case-b: output mismatch",),
    )
    improved = EvaluationReport(
        "evaluator",
        "1",
        request_b,
        "passed",
        {"accuracy": 1.0},
        (),
    )
    assert compare_candidate(baseline, improved).accepted
    regressed = EvaluationReport(
        "evaluator",
        "1",
        request_b,
        "completed",
        {"accuracy": 0.75},
        ("case-a: output mismatch",),
    )
    comparison = compare_candidate(baseline, regressed)
    assert not comparison.accepted
    assert any("new failures" in reason for reason in comparison.reasons)


def test_evolution_trial_automatically_ingests_research_observation(tmp_path) -> None:
    from aether_genesis.evolution import EvolutionEngine
    from aether_genesis.research import ResearchOrchestrator

    ledger = EvidenceLedger(tmp_path / "events.db")
    archive = PopulationArchive(ledger, ArtifactStore(tmp_path / "artifacts"))
    parent_source = b"def solve(value): return -1\n"
    parent = archive.register(
        parent_source,
        parent_sha256=None,
        quality=0.0,
        descriptor=(0.1,),
        experiment_id="parent",
    )
    candidate_source = b"def solve(value): return 0\n"
    suite = TaskSuite("identity", "1", (TaskCase("hidden-case", 1, 1),), protected=True)
    request = EvaluationRequest(
        hashlib.sha256(candidate_source).hexdigest(), "identity", "1", 9, "1", 5
    )
    baseline = EvaluationReport(
        "genesis.local-restricted-runner",
        "0.1",
        EvaluationRequest(parent.candidate_sha256, "identity", "1", 9, "1", 5),
        "completed",
        {"accuracy": 0.0},
        ("hidden-case: candidate error or output mismatch",),
    )
    runner = CandidateRunner(
        enabled=True,
        acknowledge_local_runner_risk=True,
        limits=RunnerLimits(wall_seconds=5, memory_mb=512, cpu_seconds=3),
    )
    research = ResearchOrchestrator(ledger)
    engine = EvolutionEngine(
        ledger, archive, runner, research_orchestrator=research, capability="identity"
    )
    trial = engine.trial(
        candidate_source,
        parent=parent,
        request=request,
        suite=suite,
        baseline=baseline,
        experiment_id="feedback-child",
        descriptor=(0.9,),
    )
    assert trial.comparison.accepted
    assert trial.observation_sequence is not None
    summary = research.observations.summary("identity")
    assert summary["observations"] == 1
    assert summary["failures"] == 1
    observation_event = next(
        event for event in ledger.events() if event["event_type"] == "self_observation.recorded"
    )
    context = observation_event["payload"]["context"]
    assert context["failures"] == ["protected suite case-level failures withheld"]
    assert "hidden-case" not in repr(context)
    assert "hidden-case" in repr(trial.report.failures)


def test_archive_write_kill_switch_preserves_comparison_evidence(tmp_path) -> None:
    from aether_genesis.evolution import EvolutionEngine

    ledger = EvidenceLedger(tmp_path / "events.db")
    archive = PopulationArchive(ledger, ArtifactStore(tmp_path / "artifacts"))
    parent_source = b"def solve(value): return value\n"
    parent = archive.register(
        parent_source,
        parent_sha256=None,
        quality=0.5,
        descriptor=(0.1,),
        experiment_id="parent",
    )
    candidate_source = b"def solve(value): return value + 1\n"
    suite = TaskSuite("increment", "1", (TaskCase("one", 1, 2),), protected=True)
    request = EvaluationRequest(
        hashlib.sha256(candidate_source).hexdigest(), "increment", "1", 1, "1", 5
    )
    baseline = EvaluationReport(
        "genesis.local-restricted-runner",
        "0.1",
        EvaluationRequest(parent.candidate_sha256, "increment", "1", 1, "1", 5),
        "completed",
        {"accuracy": 0.0},
        ("one: output mismatch",),
    )
    runner = CandidateRunner(
        enabled=True,
        acknowledge_local_runner_risk=True,
        limits=RunnerLimits(wall_seconds=5, memory_mb=512, cpu_seconds=3),
    )
    trial = EvolutionEngine(ledger, archive, runner, archive_writes_enabled=False).trial(
        candidate_source,
        parent=parent,
        request=request,
        suite=suite,
        baseline=baseline,
        experiment_id="archive-disabled",
        descriptor=(0.8,),
    )
    assert trial.comparison.accepted
    assert trial.archived_candidate is None
    assert len(archive.records()) == 1
    event = next(
        item for item in ledger.events() if item["event_type"] == "evolution.candidate.compared"
    )
    assert event["payload"]["archive_writes_enabled"] is False


def test_local_runner_denies_host_file_reads_and_subprocesses() -> None:
    source = (
        b"def solve(value):\n"
        b"    import pathlib\n"
        b"    return pathlib.Path('/etc/passwd').read_text()\n"
    )
    runner = CandidateRunner(
        enabled=True,
        acknowledge_local_runner_risk=True,
        limits=RunnerLimits(wall_seconds=5, memory_mb=512, cpu_seconds=3),
    )
    result = runner.run(source, [1])
    assert result.status == "completed"
    assert result.results[0]["ok"] is False
    assert result.results[0]["error"] == "PermissionError"

    process_source = (
        b"def solve(value):\n    import subprocess\n    return subprocess.run(['id'])\n"
    )
    blocked = runner.run(process_source, [1])
    assert blocked.results[0]["ok"] is False
    assert blocked.results[0]["error"] in {"PermissionError", "ModuleNotFoundError"}


def test_bounded_trial_batch_runs_children_and_reports_population_statistics(
    tmp_path,
) -> None:
    from aether_genesis.evolution import CandidateTrialSpec, EvolutionEngine

    ledger = EvidenceLedger(tmp_path / "events.db")
    archive = PopulationArchive(ledger, ArtifactStore(tmp_path / "artifacts"))
    parent_source = b"def solve(value): return 0\n"
    parent = archive.register(
        parent_source,
        parent_sha256=None,
        quality=0.0,
        descriptor=(0.0,),
        experiment_id="parent",
    )
    suite = TaskSuite("increment", "1", (TaskCase("one", 1, 2),), protected=True)
    baseline_request = EvaluationRequest(parent.candidate_sha256, "increment", "1", 42, "1", 5)
    baseline = EvaluationReport(
        "genesis.local-restricted-runner",
        "0.1",
        baseline_request,
        "completed",
        {"accuracy": 0.0},
        ("one: output mismatch",),
    )
    source_a = b"def solve(value): return value + 1\n"
    source_b = b"def solve(value):\n    result = value + 1\n    return result\n"
    specs = tuple(
        CandidateTrialSpec(
            source=source,
            request=EvaluationRequest(
                hashlib.sha256(source).hexdigest(), "increment", "1", 42, "1", 5
            ),
            experiment_id=f"batch-child-{index}",
            descriptor=(0.8 + index * 0.1,),
        )
        for index, source in enumerate((source_a, source_b))
    )
    runner = CandidateRunner(
        enabled=True,
        acknowledge_local_runner_risk=True,
        limits=RunnerLimits(wall_seconds=5, memory_mb=512, cpu_seconds=3),
    )
    engine = EvolutionEngine(ledger, archive, runner)
    results = engine.trial_batch(
        specs,
        parent=parent,
        suite=suite,
        baseline=baseline,
        batch_id="batch-001",
        max_candidates=3,
        max_total_budget_seconds=10,
    )
    assert len(results) == 2
    assert all(item.comparison.accepted for item in results)
    assert all(item.archived_candidate is not None for item in results)
    summary = archive.statistics()
    assert summary["candidate_count"] == 3
    assert summary["generation_count"] == 2
    assert summary["elite_cell_count"] >= 1
    event_types = [item["event_type"] for item in ledger.events()]
    assert "evolution.batch.started" in event_types
    assert "evolution.batch.completed" in event_types


def test_bounded_trial_batch_rejects_excess_budget_before_execution(tmp_path) -> None:
    from aether_genesis.evolution import CandidateTrialSpec, EvolutionEngine

    ledger = EvidenceLedger(tmp_path / "events.db")
    archive = PopulationArchive(ledger, ArtifactStore(tmp_path / "artifacts"))
    parent_source = b"def solve(value): return value\n"
    parent = archive.register(
        parent_source,
        parent_sha256=None,
        quality=1.0,
        descriptor=(0.1,),
        experiment_id="parent",
    )
    source = b"def solve(value): return value + 1\n"
    spec = CandidateTrialSpec(
        source=source,
        request=EvaluationRequest(hashlib.sha256(source).hexdigest(), "suite", "1", 1, "1", 8),
        experiment_id="over-budget",
        descriptor=(0.2,),
    )
    baseline = EvaluationReport(
        "genesis.local-restricted-runner",
        "0.1",
        EvaluationRequest(parent.candidate_sha256, "suite", "1", 1, "1", 8),
        "passed",
        {"accuracy": 1.0},
        (),
    )
    engine = EvolutionEngine(ledger, archive, CandidateRunner(enabled=False))
    with pytest.raises(ValueError, match="total time budget"):
        engine.trial_batch(
            [spec],
            parent=parent,
            suite=TaskSuite("suite", "1", (TaskCase("x", 1, 1),)),
            baseline=baseline,
            batch_id="too-long",
            max_total_budget_seconds=5,
        )
    assert not any(event["event_type"] == "evolution.batch.started" for event in ledger.events())


def test_versioned_evaluation_policy_enforces_capability_hard_floors() -> None:
    from aether_genesis.evaluation import EvaluationPolicy

    baseline_request = EvaluationRequest("a" * 64, "suite", "1", 5, "1", 10)
    candidate_request = EvaluationRequest("b" * 64, "suite", "1", 5, "1", 10)
    baseline = EvaluationReport(
        "evaluator",
        "1",
        baseline_request,
        "completed",
        {"accuracy": 0.5, "transfer": 0.4},
        (),
    )
    candidate = EvaluationReport(
        "evaluator",
        "1",
        candidate_request,
        "passed",
        {"accuracy": 0.9, "transfer": 0.45},
        (),
    )
    policy = EvaluationPolicy(
        policy_id="protected-capability-gates",
        version="2",
        metric_floors={"accuracy": 0.7, "transfer": 0.6},
    )
    comparison = compare_candidate(baseline, candidate, policy=policy)
    assert not comparison.accepted
    assert any("transfer" in reason for reason in comparison.reasons)


def test_evaluation_policy_rejects_missing_metric_and_invalid_floor() -> None:
    from aether_genesis.evaluation import EvaluationPolicy

    with pytest.raises(ValueError, match="normalized"):
        EvaluationPolicy("policy", "1", {"accuracy": 1.5})
    policy = EvaluationPolicy("policy", "1", {"transfer": 0.5})
    request = EvaluationRequest("a" * 64, "suite", "1", 1, "1", 5)
    report = EvaluationReport("evaluator", "1", request, "completed", {"accuracy": 1.0}, ())
    assert policy.rejection_reasons(report) == ("required capability metric is missing: transfer",)


def test_local_runner_denies_symlink_escape_and_fork() -> None:
    runner = CandidateRunner(
        enabled=True,
        acknowledge_local_runner_risk=True,
        limits=RunnerLimits(wall_seconds=5, memory_mb=512, cpu_seconds=3),
    )
    symlink_source = (
        b"def solve(value):\n"
        b"    import os\n"
        b"    os.symlink('/etc/passwd', '/tmp/aether-outside')\n"
        b"    return open('/tmp/aether-outside').read()\n"
    )
    symlink_result = runner.run(symlink_source, [1])
    assert symlink_result.results[0]["ok"] is False

    fork_source = b"def solve(value):\n    import os\n    return os.fork()\n"
    fork_result = runner.run(fork_source, [1])
    assert fork_result.results[0]["ok"] is False
    assert fork_result.results[0]["error"] == "PermissionError"


def test_local_runner_uses_evaluation_seed_for_deterministic_randomness() -> None:
    source = b"import random\ndef solve(value): return random.randint(0, 1000000)\n"
    runner = CandidateRunner(
        enabled=True,
        acknowledge_local_runner_risk=True,
        limits=RunnerLimits(wall_seconds=5, memory_mb=512, cpu_seconds=3),
    )
    first = runner.run(source, [0], seed=42)
    replay = runner.run(source, [0], seed=42)
    different = runner.run(source, [0], seed=43)
    assert first.results[0]["value"] == replay.results[0]["value"]
    assert first.results[0]["value"] != different.results[0]["value"]


def test_local_runner_rejects_symlink_escape_from_workspace() -> None:
    source = b"""import os
def solve(value):
    try:
        os.symlink('/etc/passwd', 'escape-link')
        open('escape-link', encoding='utf-8').read()
    except OSError:
        return 'blocked'
    return 'unexpected-access'
"""
    runner = CandidateRunner(
        enabled=True,
        acknowledge_local_runner_risk=True,
        limits=RunnerLimits(wall_seconds=5, memory_mb=512, cpu_seconds=3),
    )
    result = runner.run(source, [None])
    assert result.status == "completed", result.error
    assert result.results[0]["value"] == "blocked"


def test_comparator_rejects_accuracy_outside_normalized_range() -> None:
    baseline_request = EvaluationRequest("a" * 64, "suite", "1", 1, "1", 5)
    candidate_request = EvaluationRequest("b" * 64, "suite", "1", 1, "1", 5)
    baseline = EvaluationReport(
        "evaluator",
        "1",
        baseline_request,
        "passed",
        {"accuracy": 0.8},
        (),
    )
    forged = EvaluationReport(
        "evaluator",
        "1",
        candidate_request,
        "passed",
        {"accuracy": 1.2},
        (),
    )
    comparison = compare_candidate(baseline, forged)
    assert not comparison.accepted
    assert any("outside [0, 1]" in reason for reason in comparison.reasons)


def test_evolution_trial_binds_baseline_to_parent_and_request_to_source(tmp_path) -> None:
    from aether_genesis.evolution import EvolutionEngine

    ledger = EvidenceLedger(tmp_path / "events.db")
    archive = PopulationArchive(ledger, ArtifactStore(tmp_path / "artifacts"))
    parent = archive.register(
        b"parent",
        parent_sha256=None,
        quality=1.0,
        descriptor=(0.1,),
        experiment_id="parent",
    )
    source = b"candidate"
    suite = TaskSuite("suite", "1", (TaskCase("case", 1, 1),), protected=True)
    request = EvaluationRequest(
        hashlib.sha256(source).hexdigest(),
        "suite",
        "1",
        1,
        "1",
        5,
    )
    wrong_baseline = EvaluationReport(
        "evaluator",
        "1",
        EvaluationRequest("f" * 64, "suite", "1", 1, "1", 5),
        "passed",
        {"accuracy": 1.0},
        (),
    )
    with pytest.raises(ValueError, match="not bound to the selected parent"):
        EvolutionEngine(ledger, archive, CandidateRunner()).trial(
            source,
            parent=parent,
            request=request,
            suite=suite,
            baseline=wrong_baseline,
            experiment_id="child",
            descriptor=(0.2,),
        )

    correct_baseline = EvaluationReport(
        "evaluator",
        "1",
        EvaluationRequest(parent.candidate_sha256, "suite", "1", 1, "1", 5),
        "passed",
        {"accuracy": 1.0},
        (),
    )
    wrong_request = EvaluationRequest("e" * 64, "suite", "1", 1, "1", 5)
    with pytest.raises(ValueError, match="does not bind the supplied candidate"):
        EvolutionEngine(ledger, archive, CandidateRunner()).trial(
            source,
            parent=parent,
            request=wrong_request,
            suite=suite,
            baseline=correct_baseline,
            experiment_id="child",
            descriptor=(0.2,),
        )


def test_local_evaluator_uses_type_sensitive_json_comparison() -> None:
    source = b"def solve(value): return True\n"
    suite = TaskSuite("typed", "1", (TaskCase("boolean-is-not-integer", 0, 1),))
    request = EvaluationRequest(
        hashlib.sha256(source).hexdigest(),
        "typed",
        "1",
        1,
        "1",
        5,
    )
    runner = CandidateRunner(
        enabled=True,
        acknowledge_local_runner_risk=True,
        limits=RunnerLimits(wall_seconds=5, memory_mb=512, cpu_seconds=3),
    )
    report = runner.evaluate(request, suite, source)
    assert report.status == "completed"
    assert report.metrics["accuracy"] == 0.0


def test_local_runner_blocks_destructive_filesystem_operations(tmp_path) -> None:
    runner = CandidateRunner(
        enabled=True,
        acknowledge_local_runner_risk=True,
        limits=RunnerLimits(wall_seconds=5, memory_mb=512, cpu_seconds=3),
    )
    actions = (
        "os.remove({path})",
        "os.rename({path}, {other})",
        "os.truncate({path}, 0)",
        "os.open({path}, os.O_WRONLY | os.O_TRUNC)",
    )
    for index, action in enumerate(actions):
        target = tmp_path / f"protected-{index}.txt"
        other = tmp_path / f"renamed-{index}.txt"
        target.write_text("preserve-me", encoding="utf-8")
        expression = action.format(path=repr(str(target)), other=repr(str(other)))
        source = (
            f"def solve(value):\n    import os\n    {expression}\n    return 'unexpected'\n"
        ).encode()
        result = runner.run(source, [None])
        assert result.status == "completed"
        assert result.results[0]["ok"] is False
        assert target.read_text(encoding="utf-8") == "preserve-me"
        assert not other.exists()


def test_evolution_lane_resume_requires_automated_recovery_verifier(tmp_path) -> None:
    from aether_genesis.evolution import EvolutionEngine

    ledger = EvidenceLedger(tmp_path / "events.db")
    archive = PopulationArchive(ledger, ArtifactStore(tmp_path / "artifacts"))
    engine = EvolutionEngine(ledger, archive, CandidateRunner())
    engine.stop_lane("test stop condition")
    assert engine.lane_stopped
    with pytest.raises(PermissionError, match="verifier is not configured"):
        engine.resume_lane(reason="recovery checks passed")

    rejecting = EvolutionEngine(
        ledger,
        archive,
        CandidateRunner(),
        lane_recovery_check=lambda stop_reason, recovery: False,
    )
    with pytest.raises(PermissionError, match="rejected lane resume"):
        rejecting.resume_lane(reason="recovery checks failed")
    assert rejecting.lane_stopped

    accepting = EvolutionEngine(
        ledger,
        archive,
        CandidateRunner(),
        lane_recovery_check=lambda stop_reason, recovery: (
            stop_reason == "test stop condition" and recovery == "automated recovery checks passed"
        ),
    )
    accepting.resume_lane(reason="automated recovery checks passed")
    assert not accepting.lane_stopped
    resumed = ledger.events()[-1]
    assert resumed["event_type"] == "evolution.lane.resumed"
    assert resumed["payload"]["recovery_verifier"] == "configured-machine-check"
    assert ledger.verify() == []


def test_evolution_engine_checks_checkpoint_anchor_before_running(tmp_path) -> None:
    import sqlite3

    from aether_genesis.evolution import EvolutionEngine

    database = tmp_path / "events.db"
    ledger = EvidenceLedger(database)
    archive = PopulationArchive(ledger, ArtifactStore(tmp_path / "artifacts"))
    parent = archive.register(
        b"parent",
        parent_sha256=None,
        quality=1.0,
        descriptor=(0.1,),
        experiment_id="parent",
    )
    checkpoint = ledger.export_checkpoint(tmp_path / "checkpoint.json")
    with sqlite3.connect(database) as connection:
        connection.execute("DROP TRIGGER evidence_events_no_delete")
        connection.execute("DELETE FROM evidence_events WHERE seq = 1")
    engine = EvolutionEngine(
        ledger,
        archive,
        CandidateRunner(),
        checkpoint_path=checkpoint,
    )
    source = b"candidate"
    suite = TaskSuite("suite", "1", (TaskCase("case", 1, 1),))
    request = EvaluationRequest(
        hashlib.sha256(source).hexdigest(),
        "suite",
        "1",
        1,
        "1",
        5,
    )
    baseline = EvaluationReport(
        "evaluator",
        "1",
        EvaluationRequest(parent.candidate_sha256, "suite", "1", 1, "1", 5),
        "passed",
        {"accuracy": 1.0},
        (),
    )
    with pytest.raises(ValueError, match="shorter than the checkpoint"):
        engine.trial(
            source,
            parent=parent,
            request=request,
            suite=suite,
            baseline=baseline,
            experiment_id="child",
            descriptor=(0.2,),
        )


def test_deterministic_mutator_completes_bounded_evolution_cycle(tmp_path) -> None:
    from aether_genesis.evolution import CandidateTrialSpec, EvolutionEngine
    from aether_genesis.mutations import DeterministicPythonMutator

    ledger = EvidenceLedger(tmp_path / "events.db")
    archive = PopulationArchive(ledger, ArtifactStore(tmp_path / "artifacts"))
    parent_source = b"def solve(value): return value + 2\n"
    parent_digest = hashlib.sha256(parent_source).hexdigest()
    parent = archive.register(
        parent_source,
        parent_sha256=None,
        quality=0.0,
        descriptor=(0.1,),
        experiment_id="frozen-parent",
    )
    suite = TaskSuite(
        "increment-one",
        "1",
        tuple(TaskCase(f"case-{value}", value, value + 1) for value in range(4)),
        protected=True,
    )
    runner = CandidateRunner(
        enabled=True,
        acknowledge_local_runner_risk=True,
        limits=RunnerLimits(wall_seconds=5, memory_mb=512, cpu_seconds=3),
    )
    baseline_request = EvaluationRequest(
        parent_digest,
        suite.suite_id,
        suite.version,
        7,
        suite.version,
        5,
    )
    baseline = runner.evaluate(baseline_request, suite, parent_source)
    assert baseline.metrics["accuracy"] == 0.0

    proposals = DeterministicPythonMutator(max_candidates=2).generate(
        parent_source,
        parent_sha256=parent_digest,
        max_candidates=2,
        seed=7,
    )
    assert len(proposals) == 2
    specs = tuple(
        CandidateTrialSpec(
            source=proposal.source,
            request=EvaluationRequest(
                proposal.candidate_sha256,
                suite.suite_id,
                suite.version,
                proposal.seed,
                suite.version,
                5,
            ),
            experiment_id=proposal.mutation_id,
            descriptor=(0.8,),
            minimum_quality_delta=0.01,
        )
        for proposal in proposals
    )
    results = EvolutionEngine(ledger, archive, runner).trial_batch(
        specs,
        parent=parent,
        suite=suite,
        baseline=baseline,
        batch_id="deterministic-first-batch",
        max_candidates=3,
        max_total_budget_seconds=10,
    )
    accepted = [result for result in results if result.comparison.accepted]
    assert len(accepted) == 1
    assert accepted[0].report.metrics["accuracy"] == 1.0
    assert accepted[0].archived_candidate is not None
    assert accepted[0].archived_candidate.parent_sha256 == parent_digest
    assert len(archive.records()) == 2
    assert ledger.verify() == []


def test_queued_evolution_batch_completes_and_persists_task_results(tmp_path) -> None:
    from aether_genesis.evolution import CandidateTrialSpec, EvolutionEngine

    ledger = EvidenceLedger(tmp_path / "events.db")
    archive = PopulationArchive(ledger, ArtifactStore(tmp_path / "artifacts"))
    parent_source = b"def solve(value): return 0\n"
    parent = archive.register(
        parent_source,
        parent_sha256=None,
        quality=0.0,
        descriptor=(0.0,),
        experiment_id="queued-parent",
    )
    suite = TaskSuite("queued-suite", "1", (TaskCase("one", 1, 2),), protected=True)
    baseline = EvaluationReport(
        "genesis.local-restricted-runner",
        "0.1",
        EvaluationRequest(parent.candidate_sha256, "queued-suite", "1", 5, "1", 5),
        "completed",
        {"accuracy": 0.0},
        ("one: output mismatch",),
    )
    source = b"def solve(value): return value + 1\n"
    spec = CandidateTrialSpec(
        source,
        EvaluationRequest(hashlib.sha256(source).hexdigest(), "queued-suite", "1", 5, "1", 5),
        "queued-child",
        (0.8,),
    )
    runner = CandidateRunner(
        enabled=True,
        acknowledge_local_runner_risk=True,
        limits=RunnerLimits(wall_seconds=5, memory_mb=512, cpu_seconds=3),
    )
    engine = EvolutionEngine(ledger, archive, runner)
    queue = ExperimentQueue(ledger, clock=lambda: 100.0)

    results = engine.trial_batch_queued(
        [spec],
        parent=parent,
        suite=suite,
        baseline=baseline,
        batch_id="queued-batch",
        queue=queue,
        worker_id="test-worker",
    )

    assert len(results) == 1 and results[0].comparison.accepted
    task = queue.list(status="completed")
    assert len(task) == 1
    assert task[0].result is not None
    assert task[0].result["candidate_sha256"] == spec.request.candidate_sha256
    assert any(event["event_type"] == "evolution.batch.completed" for event in ledger.events())


def test_queued_batch_recovers_crash_before_ack(tmp_path, monkeypatch) -> None:
    from aether_genesis.evolution import CandidateTrialSpec, EvolutionEngine

    ledger = EvidenceLedger(tmp_path / "events.db")
    archive = PopulationArchive(ledger, ArtifactStore(tmp_path / "artifacts"))
    parent_source = b"def solve(value): return 0\n"
    parent = archive.register(
        parent_source,
        parent_sha256=None,
        quality=0.0,
        descriptor=(0.0,),
        experiment_id="restart-parent",
    )
    suite = TaskSuite("restart-suite", "1", (TaskCase("one", 1, 2),), protected=True)
    baseline = EvaluationReport(
        "genesis.local-restricted-runner",
        "0.1",
        EvaluationRequest(parent.candidate_sha256, "restart-suite", "1", 5, "1", 5),
        "completed",
        {"accuracy": 0.0},
        ("one: output mismatch",),
    )
    source = b"def solve(value): return value + 1\n"
    spec = CandidateTrialSpec(
        source,
        EvaluationRequest(hashlib.sha256(source).hexdigest(), "restart-suite", "1", 5, "1", 5),
        "restart-child",
        (0.8,),
    )

    class CountingRunner(CandidateRunner):
        calls = 0

        def evaluate(self, request, selected_suite, candidate_source):
            self.calls += 1
            return super().evaluate(request, selected_suite, candidate_source)

    runner = CountingRunner(
        enabled=True,
        acknowledge_local_runner_risk=True,
        limits=RunnerLimits(wall_seconds=5, memory_mb=512, cpu_seconds=3),
    )
    engine = EvolutionEngine(ledger, archive, runner)
    clock = [100.0]
    queue = ExperimentQueue(ledger, clock=lambda: clock[0])

    def crash_before_ack(*args, **kwargs):
        raise KeyboardInterrupt("simulated coordinator crash")

    monkeypatch.setattr(queue, "complete", crash_before_ack)
    with pytest.raises(KeyboardInterrupt, match="simulated coordinator crash"):
        engine.trial_batch_queued(
            [spec],
            parent=parent,
            suite=suite,
            baseline=baseline,
            batch_id="restart-batch",
            queue=queue,
            worker_id="worker-a",
        )
    assert runner.calls == 1
    assert queue.list(status="leased")

    clock[0] += 61.0
    resumed_queue = ExperimentQueue(ledger, clock=lambda: clock[0])
    resumed = engine.trial_batch_queued(
        [spec],
        parent=parent,
        suite=suite,
        baseline=baseline,
        batch_id="restart-batch",
        queue=resumed_queue,
        worker_id="worker-b",
    )

    assert runner.calls == 1
    assert len(resumed) == 1 and resumed[0].comparison.accepted
    assert len(resumed_queue.list(status="completed")) == 1
    comparison_events = [
        event
        for event in ledger.events()
        if event["event_type"] == "evolution.candidate.compared"
        and event["payload"]["experiment_id"] == "restart-child"
    ]
    assert len(comparison_events) == 1


def test_worker_cleanup_uncertainty_stops_evolution_lane(tmp_path) -> None:
    from aether_genesis.evolution import EvolutionEngine, WorkerCleanupError

    ledger = EvidenceLedger(tmp_path / "events.db")
    archive = PopulationArchive(ledger, ArtifactStore(tmp_path / "artifacts"))
    parent_source = b"def solve(value): return -1\n"
    parent = archive.register(
        parent_source,
        parent_sha256=None,
        quality=0.0,
        descriptor=(0.0,),
        experiment_id="cleanup-parent",
    )
    source = b"def solve(value): return value\n"
    suite = TaskSuite("cleanup-suite", "1", (TaskCase("one", 1, 1),), protected=True)
    request = EvaluationRequest(hashlib.sha256(source).hexdigest(), "cleanup-suite", "1", 3, "1", 5)
    baseline = EvaluationReport(
        "genesis.local-restricted-runner",
        "0.1",
        EvaluationRequest(parent.candidate_sha256, "cleanup-suite", "1", 3, "1", 5),
        "completed",
        {"accuracy": 0.0},
        ("one: candidate error or output mismatch",),
    )

    class CleanupUncertainRunner:
        def evaluate(self, request, selected_suite, candidate_source):
            raise WorkerCleanupError("container absence was not confirmed")

    engine = EvolutionEngine(ledger, archive, CleanupUncertainRunner())
    with pytest.raises(WorkerCleanupError, match="absence was not confirmed"):
        engine.trial(
            source,
            parent=parent,
            request=request,
            suite=suite,
            baseline=baseline,
            experiment_id="cleanup-child",
            descriptor=(0.5,),
        )

    assert engine.lane_stopped
    assert ledger.events()[-1]["event_type"] == "evolution.lane.stopped"
