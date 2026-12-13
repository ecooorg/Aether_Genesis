"""Build a digest manifest for the rootless runtime evidence bundle."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any

_REQUIRED = (
    "worker-manifest.json",
    "resource-limits.json",
    "worker-attestation.json",
)
_COMMIT = re.compile(r"^[0-9a-f]{40}$")


def build_manifest(directory: Path, *, commit: str, run_id: int) -> dict[str, Any]:
    if not _COMMIT.fullmatch(commit):
        raise ValueError("commit must be a full lowercase Git SHA")
    if isinstance(run_id, bool) or run_id <= 0:
        raise ValueError("run_id must be positive")
    evidence: dict[str, dict[str, Any]] = {}
    for name in _REQUIRED:
        path = directory / name
        raw = path.read_bytes()
        if len(raw) > 1_000_000:
            raise ValueError(f"evidence file exceeds size limit: {name}")
        document = json.loads(raw)
        if not isinstance(document, dict):
            raise ValueError(f"evidence file must contain a JSON object: {name}")
        evidence[name] = {
            "sha256": hashlib.sha256(raw).hexdigest(),
            "size_bytes": len(raw),
        }
    worker = json.loads((directory / "worker-manifest.json").read_bytes())
    if worker.get("commit") != commit:
        raise ValueError("worker manifest commit does not match the current workflow")
    return {
        "schema_version": 1,
        "source_commit": commit,
        "workflow_run_id": run_id,
        "worker_image_id": worker["worker_image_id"],
        "evidence": evidence,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, required=True)
    parser.add_argument("--commit", required=True)
    parser.add_argument("--run-id", type=int, required=True)
    args = parser.parse_args()
    manifest = build_manifest(args.directory, commit=args.commit, run_id=args.run_id)
    output = args.directory / "evidence-manifest.json"
    output.write_text(
        json.dumps(manifest, sort_keys=True, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(manifest, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
