from __future__ import annotations

import hashlib
import json

import pytest

from scripts.build_runtime_evidence_manifest import build_manifest


def _bundle(directory) -> None:
    documents = {
        "worker-manifest.json": {
            "commit": "a" * 40,
            "worker_image_id": "sha256:" + "b" * 64,
        },
        "resource-limits.json": {"memory_max_bytes": 268435456},
        "worker-attestation.json": {"backend": "docker-rootless"},
    }
    directory.mkdir(parents=True, exist_ok=True)
    for name, document in documents.items():
        (directory / name).write_text(json.dumps(document), encoding="utf-8")


def test_runtime_manifest_binds_each_evidence_digest_and_source_commit(tmp_path) -> None:
    _bundle(tmp_path)
    manifest = build_manifest(tmp_path, commit="a" * 40, run_id=123)
    assert manifest["source_commit"] == "a" * 40
    assert manifest["workflow_run_id"] == 123
    assert manifest["worker_image_id"] == "sha256:" + "b" * 64
    for name in (
        "worker-manifest.json", "resource-limits.json", "worker-attestation.json"
    ):
        raw = (tmp_path / name).read_bytes()
        assert manifest["evidence"][name]["sha256"] == hashlib.sha256(raw).hexdigest()


def test_runtime_manifest_rejects_commit_mismatch(tmp_path) -> None:
    _bundle(tmp_path)
    with pytest.raises(ValueError, match="does not match"):
        build_manifest(tmp_path, commit="c" * 40, run_id=123)


def test_runtime_manifest_requires_all_bounded_json_evidence(tmp_path) -> None:
    tmp_path.mkdir()
    with pytest.raises(FileNotFoundError):
        build_manifest(tmp_path, commit="a" * 40, run_id=123)
