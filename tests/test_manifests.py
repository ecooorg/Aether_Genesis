from __future__ import annotations

import json

import pytest

from aether_genesis.manifests import RunManifest


def make_manifest() -> RunManifest:
    return RunManifest(
        code_revision="a" * 64,
        configuration_sha256="b" * 64,
        evaluator_id="independent-evaluator",
        evaluator_version="2.1",
        task_suite_id="protected-regression",
        task_suite_version="3",
        protected_suite_version="3",
        worker_image="registry.example/python@sha256:" + "c" * 64,
        worker_policy_version="rootless-v1",
        parent_candidate_sha256="d" * 64,
        candidate_sha256=("e" * 64,),
        seeds=(42,),
        budgets_seconds=(10,),
    )


def test_run_manifest_is_content_addressed_and_replay_complete(tmp_path) -> None:
    manifest = make_manifest()
    output = manifest.write_once(tmp_path / "runs" / "run.json")
    payload = json.loads(output.read_text(encoding="utf-8"))
    assert payload["manifest_sha256"] == manifest.to_dict()["manifest_sha256"]
    assert payload["worker_policy_version"] == "rootless-v1"
    assert payload["schema_version"] == 1
    assert payload["evaluation_policy_id"] == "unspecified"
    assert payload["seeds"] == [42]
    assert payload["budgets_seconds"] == [10]


def test_run_manifest_cannot_overwrite_existing_record(tmp_path) -> None:
    manifest = make_manifest()
    target = tmp_path / "run.json"
    manifest.write_once(target)
    with pytest.raises(FileExistsError, match="already exists"):
        manifest.write_once(target)


def test_run_manifest_rejects_non_digest_pins() -> None:
    with pytest.raises(ValueError, match="SHA-256"):
        RunManifest(
            code_revision="main",
            configuration_sha256="b" * 64,
            evaluator_id="e",
            evaluator_version="1",
            task_suite_id="suite",
            task_suite_version="1",
            protected_suite_version="1",
            worker_image="image@sha256:" + "c" * 64,
            worker_policy_version="p1",
            parent_candidate_sha256="d" * 64,
            candidate_sha256=("e" * 64,),
            seeds=(1,),
            budgets_seconds=(1,),
        )


def test_run_manifest_requires_timezone_aware_timestamp() -> None:
    with pytest.raises(ValueError, match="timezone"):
        RunManifest(
            code_revision="a" * 64,
            configuration_sha256="b" * 64,
            evaluator_id="e",
            evaluator_version="1",
            task_suite_id="suite",
            task_suite_version="1",
            protected_suite_version="1",
            worker_image="image@sha256:" + "c" * 64,
            worker_policy_version="p1",
            parent_candidate_sha256="d" * 64,
            candidate_sha256=("e" * 64,),
            seeds=(1,),
            budgets_seconds=(1,),
            started_at="2026-12-13T10:00:00",
        )
