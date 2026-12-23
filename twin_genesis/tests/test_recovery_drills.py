from __future__ import annotations

import hashlib
import shutil
import sqlite3
import subprocess
import sys
import time
from pathlib import Path

from aether_genesis.artifacts import ArtifactStore
from aether_genesis.benchmark import TaskCase, TaskSuite
from aether_genesis.contracts import ResearchEvent
from aether_genesis.evaluation import EvaluationReport, EvaluationRequest
from aether_genesis.evidence import EvidenceLedger
from aether_genesis.evolution import (
    CandidateTrialSpec,
    EvolutionEngine,
    PopulationArchive,
)
from aether_genesis.experiment_queue import ExperimentQueue


def _batch(parent_sha256: str) -> tuple[TaskSuite, EvaluationReport, CandidateTrialSpec]:
    suite = TaskSuite(
        "process-crash-recovery",
        "v1",
        (TaskCase("one", 1, 2),),
        protected=True,
    )
    baseline_request = EvaluationRequest(
        parent_sha256, suite.suite_id, suite.version, 9, suite.version, 5
    )
    baseline = EvaluationReport(
        "fault-injection-evaluator",
        "1",
        baseline_request,
        "completed",
        {"accuracy": 0.0, "passed": 0.0, "total": 1.0},
        ("one: mismatch",),
    )
    source = b"candidate source bytes"
    request = EvaluationRequest(
        hashlib.sha256(source).hexdigest(),
        suite.suite_id,
        suite.version,
        9,
        suite.version,
        5,
    )
    spec = CandidateTrialSpec(source, request, "process-crash-child", (0.75,))
    return suite, baseline, spec


def test_real_process_exit_after_comparison_recovers_without_rerunning_trial(
    tmp_path: Path,
) -> None:
    database = tmp_path / "evidence.sqlite3"
    artifact_root = tmp_path / "artifacts"
    ledger = EvidenceLedger(database)
    archive = PopulationArchive(ledger, ArtifactStore(artifact_root))
    parent = archive.register(
        b"frozen parent source",
        parent_sha256=None,
        quality=0.0,
        descriptor=(0.0,),
        experiment_id="process-crash-parent",
    )
    suite, baseline, spec = _batch(parent.candidate_sha256)

    child = r"""
import os
import sys
from aether_genesis.artifacts import ArtifactStore
from aether_genesis.benchmark import TaskCase, TaskSuite
from aether_genesis.evaluation import EvaluationReport, EvaluationRequest
from aether_genesis.evolution import CandidateTrialSpec, EvolutionEngine, PopulationArchive
from aether_genesis.evidence import EvidenceLedger
from aether_genesis.experiment_queue import ExperimentQueue

database, artifact_root = sys.argv[1:3]
ledger = EvidenceLedger(database)
archive = PopulationArchive(ledger, ArtifactStore(artifact_root))
parent = archive.records()[0]
suite = TaskSuite(
    "process-crash-recovery", "v1", (TaskCase("one", 1, 2),), protected=True
)
baseline_request = EvaluationRequest(
    parent.candidate_sha256, suite.suite_id, suite.version, 9, suite.version, 5
)
baseline = EvaluationReport(
    "fault-injection-evaluator", "1", baseline_request, "completed",
    {"accuracy": 0.0, "passed": 0.0, "total": 1.0}, ("one: mismatch",),
)
source = b"candidate source bytes"
request = EvaluationRequest(
    __import__("hashlib").sha256(source).hexdigest(),
    suite.suite_id, suite.version, 9, suite.version, 5,
)
spec = CandidateTrialSpec(source, request, "process-crash-child", (0.75,))

class Runner:
    def evaluate(self, request, selected_suite, source):
        return EvaluationReport(
            "fault-injection-evaluator", "1", request, "passed",
            {"accuracy": 1.0, "passed": 1.0, "total": 1.0}, (),
        )

queue = ExperimentQueue(ledger)
def crash_after_comparison(*args, **kwargs):
    os._exit(86)
queue.complete = crash_after_comparison
engine = EvolutionEngine(ledger, archive, Runner())
engine.trial_batch_queued(
    [spec], parent=parent, suite=suite, baseline=baseline,
    batch_id="process-crash-batch", queue=queue, worker_id="crashing-worker",
)
os._exit(87)
"""
    process = subprocess.run(
        [sys.executable, "-c", child, str(database), str(artifact_root)],
        cwd=Path(__file__).resolve().parents[1],
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )
    assert process.returncode == 86, process.stderr

    recovered_ledger = EvidenceLedger(database)
    assert recovered_ledger.verify() == []
    recovered_archive = PopulationArchive(recovered_ledger, ArtifactStore(artifact_root))
    recovered_parent = next(
        record
        for record in recovered_archive.records()
        if record.candidate_sha256 == parent.candidate_sha256
    )
    comparison_events = [
        event
        for event in recovered_ledger.events()
        if event["event_type"] == "evolution.candidate.compared"
        and event["payload"]["experiment_id"] == spec.experiment_id
    ]
    assert len(comparison_events) == 1

    queue = ExperimentQueue(recovered_ledger, clock=lambda: time.time() + 120.0)
    assert queue.recover_expired() == (
        hashlib.sha256(f"process-crash-batch:{spec.request.candidate_sha256}".encode()).hexdigest(),
    )

    class NeverRerun:
        def evaluate(self, request, selected_suite, source):
            raise AssertionError("recovery must reuse the committed comparison")

    engine = EvolutionEngine(recovered_ledger, recovered_archive, NeverRerun())
    resumed = engine.trial_batch_queued(
        [spec],
        parent=recovered_parent,
        suite=suite,
        baseline=baseline,
        batch_id="process-crash-batch",
        queue=queue,
        worker_id="recovery-worker",
    )
    assert len(resumed) == 1
    assert resumed[0].comparison.accepted
    assert len(queue.list(status="completed")) == 1
    assert (
        len(
            [
                event
                for event in recovered_ledger.events()
                if event["event_type"] == "evolution.candidate.compared"
                and event["payload"]["experiment_id"] == spec.experiment_id
            ]
        )
        == 1
    )


def test_clean_copy_restore_preserves_ledger_and_content_addressed_artifacts(
    tmp_path: Path,
) -> None:
    source_root = tmp_path / "source"
    source_root.mkdir()
    database = source_root / "evidence.sqlite3"
    artifact_store = ArtifactStore(source_root / "artifacts")
    payload = b"checkpointed candidate evidence"
    reference = artifact_store.put(payload)
    ledger = EvidenceLedger(database)
    ledger.append(
        ResearchEvent(
            event_type="artifact.registered",
            payload={"artifact_sha256": reference.sha256},
        )
    )
    with sqlite3.connect(database) as connection:
        checkpoint = connection.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchone()
    assert checkpoint is not None and checkpoint[0] == 0

    restored_root = tmp_path / "restored"
    shutil.copytree(source_root, restored_root)
    restored_ledger = EvidenceLedger(restored_root / "evidence.sqlite3")
    restored_artifacts = ArtifactStore(restored_root / "artifacts")

    assert restored_ledger.verify() == []
    assert restored_ledger.events()[-1]["payload"]["artifact_sha256"] == reference.sha256
    assert restored_artifacts.get(reference.sha256) == payload
