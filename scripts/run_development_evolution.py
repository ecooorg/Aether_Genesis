"""Run the narrow, deterministic Stage A evolution experiment.

This script is intentionally not a general-purpose untrusted-code runner.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import random
from dataclasses import asdict
from datetime import UTC, datetime
from pathlib import Path
from uuid import uuid4

from aether_genesis.artifacts import ArtifactStore
from aether_genesis.benchmark import TaskCase, TaskSuite
from aether_genesis.evaluation import EvaluationRequest
from aether_genesis.evidence import EvidenceLedger
from aether_genesis.evolution import (
    CandidateRunner,
    CandidateTrialSpec,
    EvolutionEngine,
    PopulationArchive,
    RunnerLimits,
)
from aether_genesis.mutations import DeterministicPythonMutator

PARENT_SOURCE = b"def solve(value): return value + 2\n"
MAX_CANDIDATES = 3
SEED = 7
BUDGET_SECONDS = 5


def _write_json(path: Path, value: object) -> None:
    path.write_text(
        json.dumps(value, sort_keys=True, indent=2, allow_nan=False) + "\n",
        encoding="utf-8",
    )



def _seeded_values(
    base_values: tuple[int, ...],
    *,
    seed: int,
    minimum: int,
    maximum: int,
    extra_count: int = 8,
) -> tuple[int, ...]:
    """Add reproducible, domain-bounded integer fixtures to a fixed profile."""
    if minimum > maximum or extra_count < 0:
        raise ValueError("fixture range and count are invalid")
    values = set(base_values)
    if any(value < minimum or value > maximum for value in values):
        raise ValueError("base fixtures must lie inside the configured range")
    generator = random.Random(seed)
    target_count = len(values) + extra_count
    while len(values) < target_count:
        values.add(generator.randint(minimum, maximum))
    return tuple(sorted(values))


def run(
    output_dir: Path,
    profile_id: str = "core",
    values: tuple[int, ...] = (0, 1, 2, 3),
    target_offset: int = 1,
    seed: int = SEED,
) -> dict[str, object]:
    output_dir = output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=False)
    run_id = os.environ.get("GITHUB_RUN_ID", str(uuid4()))
    code_revision = os.environ.get("GITHUB_SHA", "local-uncommitted")
    parent_digest = hashlib.sha256(PARENT_SOURCE).hexdigest()
    suite = TaskSuite(
        f"stage-a-{profile_id}",
        "1",
        tuple(
            TaskCase(f"integer-{value}", value, value + target_offset)
            for value in values
        ),
        protected=False,
    )

    ledger = EvidenceLedger(output_dir / "evidence.sqlite3")
    archive = PopulationArchive(
        ledger, ArtifactStore(output_dir / "candidate-artifacts")
    )
    parent = archive.register(
        PARENT_SOURCE,
        parent_sha256=None,
        quality=0.0,
        descriptor=(0.1,),
        experiment_id="stage-a-frozen-parent-v1",
    )

    limits = RunnerLimits(
        wall_seconds=BUDGET_SECONDS,
        memory_mb=512,
        cpu_seconds=3,
        max_input_bytes=100_000,
        max_output_bytes=100_000,
    )
    runner = CandidateRunner(
        enabled=True,
        acknowledge_local_runner_risk=True,
        limits=limits,
    )
    baseline_request = EvaluationRequest(
        parent_digest,
        suite.suite_id,
        suite.version,
        seed,
        suite.version,
        BUDGET_SECONDS,
    )
    baseline = runner.evaluate(baseline_request, suite, PARENT_SOURCE)
    if baseline.status != "completed" or baseline.metrics.get("accuracy") != 0.0:
        raise RuntimeError("frozen parent did not produce the expected baseline result")

    mutator = DeterministicPythonMutator(
        max_candidates=MAX_CANDIDATES,
        max_candidate_bytes=100_000,
    )
    proposals = mutator.generate(
        PARENT_SOURCE,
        parent_sha256=parent_digest,
        max_candidates=MAX_CANDIDATES,
        seed=seed,
    )
    if len(proposals) != 2:
        raise RuntimeError("Stage A parent must produce exactly two literal mutations")

    specs = tuple(
        CandidateTrialSpec(
            source=proposal.source,
            request=EvaluationRequest(
                proposal.candidate_sha256,
                suite.suite_id,
                suite.version,
                proposal.seed,
                suite.version,
                BUDGET_SECONDS,
            ),
            experiment_id=proposal.mutation_id,
            descriptor=(0.8,),
            minimum_quality_delta=0.01,
        )
        for proposal in proposals
    )

    pre_batch_checkpoint = ledger.export_checkpoint(
        output_dir / "pre-batch-checkpoint.json"
    )
    engine = EvolutionEngine(
        ledger,
        archive,
        runner,
        stop_file=output_dir / "STOP",
        checkpoint_path=pre_batch_checkpoint,
    )
    results = engine.trial_batch(
        specs,
        parent=parent,
        suite=suite,
        baseline=baseline,
        batch_id=f"stage-a-{profile_id}-seed-{seed}-{run_id}",
        max_candidates=MAX_CANDIDATES,
        max_total_budget_seconds=MAX_CANDIDATES * BUDGET_SECONDS,
    )
    accepted = [item for item in results if item.comparison.accepted]
    if len(accepted) != 1 or accepted[0].report.metrics.get("accuracy") != 1.0:
        raise RuntimeError("Stage A expected exactly one fully passing improvement")

    final_checkpoint = ledger.export_checkpoint(
        output_dir / "final-checkpoint.json"
    )
    if ledger.verify() or ledger.verify_against_checkpoint(pre_batch_checkpoint):
        raise RuntimeError("evidence ledger failed final verification")
    if ledger.verify_against_checkpoint(final_checkpoint):
        raise RuntimeError("final evidence checkpoint failed verification")
    for record in archive.records():
        archive.source(record)

    manifest: dict[str, object] = {
        "schema_version": 1,
        "run_id": run_id,
        "stage": "A-development-only",
        "profile_id": profile_id,
        "input_values": list(values),
        "target_offset": target_offset,
        "started_at": datetime.now(UTC).isoformat(),
        "code_revision": code_revision,
        "parent_sha256": parent_digest,
        "candidate_sha256": [proposal.candidate_sha256 for proposal in proposals],
        "generator_id": mutator.generator_id,
        "generator_version": mutator.generator_version,
        "generator_configuration_sha256": mutator.configuration_sha256,
        "seed": seed,
        "suite_id": suite.suite_id,
        "suite_version": suite.version,
        "suite_sha256": suite.digest,
        "evaluator_id": baseline.evaluator_id,
        "evaluator_version": baseline.evaluator_version,
        "budget_seconds_per_candidate": BUDGET_SECONDS,
        "worker": {
            "kind": "local-posix-development-runner",
            "python_version": platform.python_version(),
            "platform": platform.platform(),
            "policy": "stage-a-deterministic-mutation-only-v1",
            "is_security_sandbox": False,
        },
        "limits": asdict(limits),
        "credentials_provided_to_candidate": False,
        "network_policy": "best-effort audit hook; not OS-enforced",
        "pre_batch_checkpoint": pre_batch_checkpoint.name,
        "final_checkpoint": final_checkpoint.name,
    }
    canonical = json.dumps(
        manifest, sort_keys=True, separators=(",", ":"), allow_nan=False
    ).encode("utf-8")
    manifest["manifest_sha256"] = hashlib.sha256(canonical).hexdigest()
    _write_json(output_dir / "run-manifest.json", manifest)

    report_data = [
        {
            "candidate_sha256": item.report.request.candidate_sha256,
            "experiment_id": specs[index].experiment_id,
            "status": item.report.status,
            "metrics": item.report.metrics,
            "failures": list(item.report.failures),
            "accepted": item.comparison.accepted,
            "rejection_reasons": list(item.comparison.reasons),
            "archived": item.archived_candidate is not None,
        }
        for index, item in enumerate(results)
    ]
    summary: dict[str, object] = {
        "run_id": run_id,
        "parent_sha256": parent_digest,
        "suite_sha256": suite.digest,
        "profile_id": profile_id,
        "candidate_count": len(results),
        "accepted_count": len(accepted),
        "archive_candidate_count": len(archive.records()),
        "ledger_event_count": len(ledger),
        "ledger_verified": True,
        "results": report_data,
    }
    _write_json(output_dir / "results.json", summary)
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("artifacts/development-evolution"),
    )
    parser.add_argument(
        "--matrix",
        action="store_true",
        help="Run the full deterministic multi-suite Stage A matrix.",
    )
    args = parser.parse_args()
    if args.matrix:
        profiles = {
            "small-positive": ((0, 1, 2, 3), 1, 0, 100),
            "negative-zero": ((-5, -1, 0, 1, 5), 3, -100, 100),
            "wide-range": ((-1000, -17, 17, 1000), 1, -1_000_000, 1_000_000),
            "sparse-extremes": ((-9999, -100, 100, 9999), 3, -100_000_000, 100_000_000),
            "mixed-regression": ((-42, -7, 7, 42, 2026), 1, -2026, 2026),
        }
        seeds = tuple(range(5))
        args.output_dir.mkdir(parents=True, exist_ok=False)
        runs = []
        for profile_id, (base_values, target_offset, minimum, maximum) in profiles.items():
            for seed in seeds:
                values = _seeded_values(
                    base_values,
                    seed=seed,
                    minimum=minimum,
                    maximum=maximum,
                )
                scenario_id = f"{profile_id}-seed-{seed}"
                runs.append(
                    run(
                        args.output_dir / profile_id / f"seed-{seed}",
                        scenario_id,
                        values,
                        target_offset,
                        seed,
                    )
                )
        matrix = {
            "base_profile_count": len(profiles),
            "seed_count": len(seeds),
            "profile_count": len(runs),
            "candidate_trials": sum(int(item["candidate_count"]) for item in runs),
            "accepted_count": sum(int(item["accepted_count"]) for item in runs),
            "all_ledgers_verified": all(bool(item["ledger_verified"]) for item in runs),
            "profiles": runs,
        }
        _write_json(args.output_dir / "matrix-summary.json", matrix)
        result = matrix
    else:
        result = run(args.output_dir)
    print(json.dumps(result, sort_keys=True, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
