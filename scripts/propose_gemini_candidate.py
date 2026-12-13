"""Create an inert, hash-pinned Gemini candidate proposal artifact; never execute it."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import UTC, datetime
from pathlib import Path

from aether_genesis.evidence import EvidenceLedger
from aether_genesis.providers import GeminiClient, GeminiRequestError
from aether_genesis.research_controls import GeminiCodeProposalGenerator

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = REPOSITORY_ROOT / "src" / "aether_genesis"
OUTPUT_ROOT = REPOSITORY_ROOT / "artifacts" / "candidate-proposals"


def run(
    parent_path: Path,
    objective: str,
    output_path: Path,
    *,
    task_context: str = "",
    repository_root: Path = REPOSITORY_ROOT,
) -> int:
    root = repository_root.resolve()
    source_root = (root / "src" / "aether_genesis").resolve()
    output_root = (root / "artifacts" / "candidate-proposals").resolve()
    parent = parent_path if parent_path.is_absolute() else root / parent_path
    parent = parent.resolve()
    output = output_path if output_path.is_absolute() else root / output_path
    output = output.resolve()
    if not parent.is_relative_to(source_root) or parent.suffix != ".py" or not parent.is_file():
        print("Parent must be an existing Python file under src/aether_genesis.", file=sys.stderr)
        return 2
    if not output.is_relative_to(output_root) or output.suffix.lower() != ".json":
        print("Output must be a JSON file under artifacts/candidate-proposals.", file=sys.stderr)
        return 2
    if not objective.strip():
        print("Objective must not be empty.", file=sys.stderr)
        return 2
    try:
        parent_source = parent.read_text(encoding="utf-8")
        proposal = GeminiCodeProposalGenerator(
            GeminiClient.from_environment(),
            ledger=EvidenceLedger(output_root / "proposals.sqlite3"),
        ).generate(
            objective=objective,
            parent_source=parent_source,
            task_context=task_context,
        )
        document = {
            "schema_version": 1,
            "status": "untrusted_proposal",
            "created_at": datetime.now(UTC).isoformat(),
            "candidate_source": proposal.candidate_source,
            "candidate_sha256": proposal.candidate_sha256,
            "rationale": proposal.rationale,
            "provenance": {
                "provider": "google-gemini",
                "model": proposal.model,
                "key_slot": proposal.key_slot,
                "total_tokens": proposal.total_tokens,
                "parent_path": parent.relative_to(root).as_posix(),
                "parent_sha256": hashlib.sha256(
                    parent_source.encode("utf-8")
                ).hexdigest(),
            },
            "execution_performed": False,
            "trusted_tree_modified": False,
            "promotion_performed": False,
        }
        output.parent.mkdir(parents=True, exist_ok=True)
        temporary = output.with_suffix(".json.tmp")
        temporary.write_text(
            json.dumps(document, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
            encoding="utf-8",
        )
        temporary.replace(output)
    except (GeminiRequestError, OSError, ValueError) as exc:
        print(f"Candidate proposal failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1
    print(f"Untrusted candidate proposal written: {output.relative_to(root)}")
    print(f"Candidate SHA-256: {proposal.candidate_sha256}")
    print("Candidate execution: false")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parent", required=True, type=Path)
    parser.add_argument("--objective", required=True)
    parser.add_argument("--task-context", default="")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("artifacts/candidate-proposals/latest.json"),
    )
    args = parser.parse_args()
    return run(
        args.parent, args.objective, args.output, task_context=args.task_context
    )


if __name__ == "__main__":
    raise SystemExit(main())
