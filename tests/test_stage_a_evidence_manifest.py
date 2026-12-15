from __future__ import annotations

import hashlib
import json

import pytest

from aether_genesis.artifacts import ArtifactStore
from aether_genesis.evidence import EvidenceLedger
from aether_genesis.evolution import PopulationArchive
from scripts.build_stage_a_evidence_manifest import build_manifest


def _fixture(directory, commit: str) -> None:
    run_dir = directory / "profile-a" / "seed-0"
    run_dir.mkdir(parents=True)
    ledger = EvidenceLedger(run_dir / "evidence.sqlite3")
    PopulationArchive(ledger, ArtifactStore(run_dir / "candidate-artifacts"))
    pre = ledger.export_checkpoint(run_dir / "pre-batch-checkpoint.json")
    final = ledger.export_checkpoint(run_dir / "final-checkpoint.json")
    run_manifest = {
        "code_revision": commit,
        "profile_id": "profile-a",
        "pre_batch_checkpoint": pre.name,
        "final_checkpoint": final.name,
        "worker": {
            "kind": "local-posix-development-runner",
            "is_security_sandbox": False,
        },
    }
    canonical = json.dumps(
        run_manifest, sort_keys=True, separators=(",", ":"), allow_nan=False
    ).encode("utf-8")
    run_manifest["manifest_sha256"] = hashlib.sha256(canonical).hexdigest()
    (run_dir / "run-manifest.json").write_text(
        json.dumps(run_manifest, sort_keys=True, indent=2), encoding="utf-8"
    )
    (run_dir / "results.json").write_text(
        json.dumps(
            {
                "ledger_verified": True,
                "candidate_count": 0,
                "accepted_count": 0,
            }
        ),
        encoding="utf-8",
    )
    (directory / "matrix-summary.json").write_text(
        json.dumps(
            {
                "profile_count": 1,
                "candidate_trials": 0,
                "accepted_count": 0,
                "all_ledgers_verified": True,
            }
        ),
        encoding="utf-8",
    )


def test_stage_a_manifest_reverifies_and_binds_all_run_evidence(tmp_path) -> None:
    commit = "a" * 40
    _fixture(tmp_path, commit)
    manifest = build_manifest(tmp_path, commit=commit, run_id=456)
    assert manifest["source_commit"] == commit
    assert manifest["verified_run_count"] == 1
    assert manifest["candidate_trial_count"] == 0
    paths = {item["path"] for item in manifest["files"]}
    assert "profile-a/seed-0/evidence.sqlite3" in paths
    assert "profile-a/seed-0/final-checkpoint.json" in paths
    assert "matrix-summary.json" in paths


def test_stage_a_manifest_rejects_wrong_source_revision(tmp_path) -> None:
    _fixture(tmp_path, "a" * 40)
    with pytest.raises(ValueError, match="source revision mismatch"):
        build_manifest(tmp_path, commit="b" * 40, run_id=456)


def test_stage_a_manifest_rejects_tampered_run_manifest(tmp_path) -> None:
    _fixture(tmp_path, "a" * 40)
    path = tmp_path / "profile-a" / "seed-0" / "run-manifest.json"
    document = json.loads(path.read_text(encoding="utf-8"))
    document["profile_id"] = "tampered"
    path.write_text(json.dumps(document), encoding="utf-8")
    with pytest.raises(ValueError, match="manifest digest mismatch"):
        build_manifest(tmp_path, commit="a" * 40, run_id=456)
