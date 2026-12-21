"""Verify and hash the full Stage A evidence bundle before external attestation."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3
from pathlib import Path
from typing import Any

from aether_genesis.artifacts import ArtifactStore
from aether_genesis.evidence import EvidenceLedger
from aether_genesis.evolution import PopulationArchive

_COMMIT = re.compile(r"^[0-9a-f]{40}$")
_MAX_FILE_BYTES = 100_000_000
_MAX_TOTAL_BYTES = 500_000_000
_MAX_FILES = 10_000


def _load_object(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected JSON object: {path}")
    return value


def _verify_run(run_dir: Path, commit: str) -> dict[str, Any]:
    manifest_path = run_dir / "run-manifest.json"
    manifest = _load_object(manifest_path)
    claimed_digest = manifest.pop("manifest_sha256", None)
    canonical = json.dumps(manifest, sort_keys=True, separators=(",", ":"), allow_nan=False).encode(
        "utf-8"
    )
    if claimed_digest != hashlib.sha256(canonical).hexdigest():
        raise ValueError(f"run manifest digest mismatch: {run_dir}")
    if manifest.get("code_revision") != commit:
        raise ValueError(f"run source revision mismatch: {run_dir}")
    worker = manifest.get("worker")
    if not isinstance(worker, dict) or worker.get("is_security_sandbox") is not False:
        raise ValueError(f"Stage A worker identity mismatch: {run_dir}")

    results = _load_object(run_dir / "results.json")
    if results.get("ledger_verified") is not True:
        raise ValueError(f"run ledger was not marked verified: {run_dir}")
    database = run_dir / "evidence.sqlite3"
    pre_checkpoint = run_dir / str(manifest["pre_batch_checkpoint"])
    final_checkpoint = run_dir / str(manifest["final_checkpoint"])
    ledger = EvidenceLedger(database)
    if ledger.verify():
        raise ValueError(f"evidence ledger hash chain is invalid: {run_dir}")
    if ledger.verify_against_checkpoint(pre_checkpoint):
        raise ValueError(f"pre-batch checkpoint mismatch: {run_dir}")
    if ledger.verify_against_checkpoint(final_checkpoint):
        raise ValueError(f"final checkpoint mismatch: {run_dir}")
    archive = PopulationArchive(ledger, ArtifactStore(run_dir / "candidate-artifacts"))
    for record in archive.records():
        archive.source(record)
    with sqlite3.connect(database) as connection:
        checkpoint_result = connection.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchone()
    if checkpoint_result is None or checkpoint_result[0] != 0:
        raise ValueError(f"evidence WAL could not be checkpointed: {run_dir}")
    if ledger.verify():
        raise ValueError(f"evidence ledger failed verification after WAL checkpoint: {run_dir}")

    return {
        "candidate_count": int(results["candidate_count"]),
        "accepted_count": int(results["accepted_count"]),
        "run_manifest_sha256": hashlib.sha256(manifest_path.read_bytes()).hexdigest(),
    }


def build_manifest(directory: Path, *, commit: str, run_id: int) -> dict[str, Any]:
    if not _COMMIT.fullmatch(commit):
        raise ValueError("commit must be a full lowercase Git SHA")
    if isinstance(run_id, bool) or run_id <= 0:
        raise ValueError("run_id must be positive")
    summary_path = directory / "matrix-summary.json"
    summary = _load_object(summary_path)
    if summary.get("all_ledgers_verified") is not True:
        raise ValueError("matrix summary reports an unverified evidence ledger")
    run_manifests = sorted(directory.rglob("run-manifest.json"))
    if not run_manifests or len(run_manifests) != int(summary["profile_count"]):
        raise ValueError("matrix run-manifest count does not match summary")

    verified_runs = [_verify_run(path.parent, commit) for path in run_manifests]
    candidate_count = sum(item["candidate_count"] for item in verified_runs)
    accepted_count = sum(item["accepted_count"] for item in verified_runs)
    if candidate_count != int(summary["candidate_trials"]):
        raise ValueError("candidate trial count does not match verified run results")
    if accepted_count != int(summary["accepted_count"]):
        raise ValueError("accepted count does not match verified run results")

    files: list[dict[str, Any]] = []
    total_bytes = 0
    for path in sorted(directory.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"symlink is not allowed in evidence bundle: {path}")
        if not path.is_file() or path.name == "stage-a-evidence-manifest.json":
            continue
        size = path.stat().st_size
        if size > _MAX_FILE_BYTES:
            raise ValueError(f"evidence file exceeds size limit: {path}")
        total_bytes += size
        if total_bytes > _MAX_TOTAL_BYTES or len(files) >= _MAX_FILES:
            raise ValueError("evidence bundle exceeds aggregate size or file-count limit")
        relative = path.relative_to(directory).as_posix()
        files.append(
            {
                "path": relative,
                "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                "size_bytes": size,
            }
        )

    return {
        "schema_version": 1,
        "source_commit": commit,
        "workflow_run_id": run_id,
        "matrix_profile_count": int(summary["profile_count"]),
        "candidate_trial_count": candidate_count,
        "accepted_count": accepted_count,
        "verified_run_count": len(verified_runs),
        "matrix_summary_sha256": hashlib.sha256(summary_path.read_bytes()).hexdigest(),
        "files": files,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, required=True)
    parser.add_argument("--commit", required=True)
    parser.add_argument("--run-id", type=int, required=True)
    args = parser.parse_args()
    manifest = build_manifest(args.directory, commit=args.commit, run_id=args.run_id)
    output = args.directory / "stage-a-evidence-manifest.json"
    output.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                "source_commit": manifest["source_commit"],
                "workflow_run_id": manifest["workflow_run_id"],
                "verified_run_count": manifest["verified_run_count"],
                "candidate_trial_count": manifest["candidate_trial_count"],
                "accepted_count": manifest["accepted_count"],
                "file_count": len(manifest["files"]),
                "manifest_sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
