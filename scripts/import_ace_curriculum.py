"""Import verified ACE skill-example records into Genesis without executing predecessor code."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import re
import sys
from collections.abc import Sequence
from pathlib import Path

from aether_genesis.benchmark import TaskCase, TaskSuite
from aether_genesis.evidence import EvidenceLedger
from aether_genesis.research_controls import AceCurriculumAdapter
from aether_genesis.skill_learning import SkillDefinition, SkillLearningEngine

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_ROOT = REPOSITORY_ROOT / "artifacts" / "ace-curriculum"
ACE_OPERATIONS = {
    "count_above_2": "ace_count_above_2",
    "sorted_unique": "ace_sorted_unique",
    "sum_even": "ace_sum_even",
    "sum_top3_unique": "ace_sum_top3_unique",
    "top3_desc": "ace_top3_desc",
    "value_span": "ace_value_span",
}


def _reference_output(task_name: str, values: list[int]) -> object:
    if task_name == "count_above_2":
        return sum(value > 2 for value in values)
    if task_name == "sorted_unique":
        return sorted(set(values))
    if task_name == "sum_even":
        return sum(value for value in values if value % 2 == 0)
    if task_name == "sum_top3_unique":
        return sum(sorted(set(values), reverse=True)[:3])
    if task_name == "top3_desc":
        return sorted(values, reverse=True)[:3]
    if task_name == "value_span":
        return max(values) - min(values)
    raise ValueError(f"no trusted reference for ACE task {task_name!r}")


def _transfer_suite(task_name: str, *, seed: int, count: int = 100) -> TaskSuite:
    generator = random.Random(seed)
    cases = []
    seen: set[tuple[int, ...]] = set()
    while len(cases) < count:
        values = [generator.randint(-9, 9) for _ in range(generator.randint(1, 12))]
        key = tuple(values)
        if key in seen:
            continue
        seen.add(key)
        cases.append(
            TaskCase(
                f"{task_name}-generated-{len(cases):04d}",
                values,
                _reference_output(task_name, values),
            )
        )
    return TaskSuite(
        f"ace-transfer.{task_name}.seed-{seed}",
        "1",
        tuple(cases),
        holdout=True,
    )


DEFAULT_SKILL_PATHS = (
    "state/examples/ledger/skills/count_above_2.json",
    "state/examples/ledger/skills/sorted_unique.json",
    "state/examples/ledger/skills/sum_even.json",
    "state/examples/ledger/skills/sum_top3_unique.json",
    "state/examples/ledger/skills/top3_desc.json",
    "state/examples/ledger/skills/value_span.json",
)


def run(
    commit_sha: str,
    partition: str,
    output_dir: Path,
    *,
    skill_paths: Sequence[str] = DEFAULT_SKILL_PATHS,
    repository_root: Path = REPOSITORY_ROOT,
) -> int:
    root = repository_root.resolve()
    expected_output_root = (root / "artifacts" / "ace-curriculum").resolve()
    output = output_dir if output_dir.is_absolute() else root / output_dir
    output = output.resolve()
    if not re.fullmatch(r"[0-9a-f]{40}", commit_sha):
        print("ACE source must be pinned to a full 40-character commit SHA.", file=sys.stderr)
        return 2
    if partition != "train":
        print(
            "Native ACE skill records contain training examples only; use --partition train.",
            file=sys.stderr,
        )
        return 2
    if not output.is_relative_to(expected_output_root):
        print("Output must remain under artifacts/ace-curriculum.", file=sys.stderr)
        return 2
    if not skill_paths or len(skill_paths) > 50:
        print("Provide between one and fifty ACE skill paths.", file=sys.stderr)
        return 2
    try:
        output.mkdir(parents=True, exist_ok=True)
        ledger = EvidenceLedger(output / "evidence.sqlite3")
        adapter = AceCurriculumAdapter(
            ledger, github_token=os.environ.get("COGNITIVE_LAB_READ_TOKEN") or None
        )
        imported = [
            adapter.import_skill_file(path, commit_sha, partition=partition) for path in skill_paths
        ]
        suites = []
        transfer_reports = []
        learner = SkillLearningEngine(ledger)
        for item in imported:
            suite = {
                "suite_id": item.suite.suite_id,
                "version": item.suite.version,
                "suite_sha256": item.suite.digest,
                "holdout": item.suite.holdout,
                "cases": [
                    {
                        "task_id": case.task_id,
                        "input": case.input_value,
                        "expected": case.expected_value,
                    }
                    for case in item.suite.cases
                ],
                "source": {
                    "repository": item.source_repository,
                    "commit_sha": item.source_commit_sha,
                    "path": item.source_path,
                    "document_sha256": item.source_document_sha256,
                    "partition": item.partition,
                },
                "source_code_executed": False,
            }
            file_name = re.sub(r"[^a-z0-9_.-]", "_", item.suite.suite_id) + ".json"
            temporary = output / f"{file_name}.tmp"
            temporary.write_text(
                json.dumps(suite, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
                encoding="utf-8",
            )
            temporary.replace(output / file_name)
            suites.append(
                {
                    "suite_id": item.suite.suite_id,
                    "suite_sha256": item.suite.digest,
                    "case_count": len(item.suite.cases),
                    "source_path": item.source_path,
                }
            )
            task_name = item.suite.suite_id.removeprefix("ace.train.")
            operation = ACE_OPERATIONS.get(task_name)
            if operation is None:
                raise ValueError(f"no allowlisted Genesis skill mapping for {task_name}")
            skill = SkillDefinition(
                skill_id=task_name,
                version=item.suite.version,
                capability="ace:" + task_name,
                operation=operation,
                description=f"Allowlisted declarative implementation of ACE task {task_name}",
            )
            acquisition = learner.acquire(skill, item.suite)
            if not acquisition.verified:
                raise ValueError(
                    f"Genesis skill did not reproduce ACE training examples: {task_name}"
                )
            transfer_suite = _transfer_suite(task_name, seed=7, count=100)
            transfer_suite_path = output / f"transfer.{task_name}.json"
            transfer_suite_document = {
                "schema_version": 1,
                "suite_id": transfer_suite.suite_id,
                "version": transfer_suite.version,
                "suite_sha256": transfer_suite.digest,
                "holdout": True,
                "holdout_kind": "genesis_generated_public_not_ace_hidden_holdout",
                "generator": "python.random.Random",
                "seed": 7,
                "case_count": len(transfer_suite.cases),
                "reference_implementation": "genesis.ace-reference.v1",
                "cases": [
                    {
                        "task_id": case.task_id,
                        "input": case.input_value,
                        "expected": case.expected_value,
                    }
                    for case in transfer_suite.cases
                ],
            }
            temporary_transfer = output / f"transfer.{task_name}.json.tmp"
            temporary_transfer.write_text(
                json.dumps(transfer_suite_document, ensure_ascii=False, sort_keys=True, indent=2)
                + "\n",
                encoding="utf-8",
            )
            temporary_transfer.replace(transfer_suite_path)
            transfer = learner.evaluate_transfer(skill, item.suite, transfer_suite)
            if transfer.target_accuracy != 1.0 or transfer.retention_accuracy != 1.0:
                raise ValueError(f"ACE transfer benchmark failed for {task_name}")
            transfer_reports.append(
                {
                    "task_name": task_name,
                    "skill_sha256": skill.digest,
                    "training_suite_sha256": item.suite.digest,
                    "generated_holdout_suite_id": transfer_suite.suite_id,
                    "generated_holdout_suite_sha256": transfer_suite.digest,
                    "generated_holdout_cases": len(transfer_suite.cases),
                    "generated_holdout_artifact": transfer_suite_path.name,
                    "seed": 7,
                    "reference_implementation": "genesis.ace-reference.v1",
                    "training_accuracy": acquisition.accuracy,
                    "transfer_accuracy": transfer.target_accuracy,
                    "retention_accuracy": transfer.retention_accuracy,
                    "transfer_gap": transfer.transfer_gap,
                    "holdout_kind": "genesis_generated_public_not_ace_hidden_holdout",
                    "candidate_code_executed": False,
                }
            )
        ledger_problems = ledger.verify()
        if ledger_problems:
            raise ValueError(f"ACE evidence ledger failed verification: {ledger_problems[0]}")
        evidence_checkpoint = ledger.checkpoint()
        (output / "evidence-checkpoint.json").write_text(
            json.dumps(evidence_checkpoint, sort_keys=True, indent=2) + "\n",
            encoding="utf-8",
        )
        manifest = {
            "schema_version": 1,
            "source_repository": "ecooorg/Cognitive_Lab",
            "source_commit_sha": commit_sha,
            "genesis_partition": partition,
            "suites": suites,
            "transfer_benchmarks": transfer_reports,
            "evidence_checkpoint": evidence_checkpoint,
            "source_code_executed": False,
            "trusted_tree_modified": False,
        }
        manifest_canonical = json.dumps(
            manifest, sort_keys=True, separators=(",", ":"), allow_nan=False
        ).encode("utf-8")
        manifest["manifest_sha256"] = hashlib.sha256(manifest_canonical).hexdigest()
        temporary_manifest = output / "manifest.json.tmp"
        temporary_manifest.write_text(
            json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
            encoding="utf-8",
        )
        temporary_manifest.replace(output / "manifest.json")
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"ACE curriculum import failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1
    print(f"Imported {len(imported)} verified ACE task suites.")
    print(
        f"Completed {len(transfer_reports)} seeded Genesis transfer benchmarks "
        f"({sum(item['generated_holdout_cases'] for item in transfer_reports)} cases)."
    )
    print(f"Evidence ledger: {(output / 'evidence.sqlite3').relative_to(root)}")
    print("Predecessor code executed: false")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--commit", required=True)
    parser.add_argument("--partition", choices=("train", "holdout"), default="train")
    parser.add_argument("--output", type=Path, default=Path("artifacts/ace-curriculum"))
    parser.add_argument("--skill-path", action="append", dest="skill_paths")
    args = parser.parse_args()
    return run(
        args.commit,
        args.partition,
        args.output,
        skill_paths=args.skill_paths or DEFAULT_SKILL_PATHS,
    )


if __name__ == "__main__":
    raise SystemExit(main())
