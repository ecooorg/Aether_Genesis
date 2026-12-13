"""Import verified ACE skill-example records into Genesis without executing predecessor code."""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections.abc import Sequence
from pathlib import Path

from aether_genesis.evidence import EvidenceLedger
from aether_genesis.research_controls import AceCurriculumAdapter

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_ROOT = REPOSITORY_ROOT / "artifacts" / "ace-curriculum"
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
    if partition not in {"train", "holdout"}:
        print("Partition must be train or holdout.", file=sys.stderr)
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
        adapter = AceCurriculumAdapter(ledger)
        imported = [
            adapter.import_skill_file(path, commit_sha, partition=partition)
            for path in skill_paths
        ]
        suites = []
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
            suites.append({
                "suite_id": item.suite.suite_id,
                "suite_sha256": item.suite.digest,
                "case_count": len(item.suite.cases),
                "source_path": item.source_path,
            })
        manifest = {
            "schema_version": 1,
            "source_repository": "ecooorg/Cognitive_Lab",
            "source_commit_sha": commit_sha,
            "genesis_partition": partition,
            "suites": suites,
            "source_code_executed": False,
            "trusted_tree_modified": False,
        }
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
