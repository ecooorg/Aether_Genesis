from __future__ import annotations

import hashlib

import pytest

from aether_genesis.artifacts import ArtifactStore
from aether_genesis.benchmark import TaskCase, TaskSuite
from aether_genesis.evolution import CandidateRun
from aether_genesis.holdout import EphemeralHoldoutStore
from aether_genesis.sandbox import DockerRootlessRunner, DockerSandboxConfig


class IntegerParent(DockerRootlessRunner):
    def __init__(self) -> None:
        super().__init__(DockerSandboxConfig(image="sha256:" + "a" * 64, enabled=True))

    def run(self, source: bytes, inputs: list[object], *, seed: int = 0) -> CandidateRun:
        assert source == b"frozen-parent"
        return CandidateRun(
            hashlib.sha256(source).hexdigest(),
            "completed",
            tuple({"ok": True, "value": value + 7} for value in inputs),
        )


def _public_suite() -> TaskSuite:
    return TaskSuite(
        "integer-transform",
        "v1",
        (TaskCase("sample-a", 1, 8), TaskCase("sample-b", 2, 9)),
    )


def test_ephemeral_holdout_is_randomized_parent_bound_and_reloadable(tmp_path) -> None:
    store = EphemeralHoldoutStore(
        ArtifactStore(tmp_path / "artifacts"), IntegerParent()
    )
    first = store.create(b"frozen-parent", _public_suite(), sample_count=12, seed=41)
    second = store.create(b"frozen-parent", _public_suite(), sample_count=12, seed=42)

    assert first.suite.protected is True
    assert len(first.suite.cases) == 12
    assert first.suite.digest != _public_suite().digest
    assert first.suite.digest != second.suite.digest
    assert first.parent_sha256 == hashlib.sha256(b"frozen-parent").hexdigest()
    assert first.public_suite_digest == _public_suite().digest
    assert all(case.expected_value == case.input_value + 7 for case in first.suite.cases)

    restored = store.load(first.artifact_sha256)
    assert restored.suite == first.suite
    assert restored.seed_commitment == first.seed_commitment


def test_ephemeral_holdout_never_accepts_parent_execution_errors(tmp_path) -> None:
    class BrokenParent(DockerRootlessRunner):
        def __init__(self) -> None:
            super().__init__(DockerSandboxConfig(image="sha256:" + "a" * 64, enabled=True))

        def run(self, source: bytes, inputs: list[object], *, seed: int = 0) -> CandidateRun:
            return CandidateRun(hashlib.sha256(source).hexdigest(), "failed", error="crash")

    store = EphemeralHoldoutStore(ArtifactStore(tmp_path / "artifacts"), BrokenParent())
    with pytest.raises(RuntimeError, match="could not establish"):
        store.create(b"parent", _public_suite(), sample_count=2, seed=3)


def test_ephemeral_holdout_requires_bounded_sample_count(tmp_path) -> None:
    store = EphemeralHoldoutStore(
        ArtifactStore(tmp_path / "artifacts"), IntegerParent()
    )
    with pytest.raises(ValueError, match="between one and 256"):
        store.create(b"frozen-parent", _public_suite(), sample_count=257, seed=1)


def test_ephemeral_holdout_rejects_tampered_artifact(tmp_path) -> None:
    artifacts = ArtifactStore(tmp_path / "artifacts")
    store = EphemeralHoldoutStore(artifacts, IntegerParent())
    holdout = store.create(b"frozen-parent", _public_suite(), sample_count=2, seed=5)
    target = artifacts._path(holdout.artifact_sha256)
    target.write_bytes(b"tampered")
    with pytest.raises(ValueError, match="SHA-256"):
        store.load(holdout.artifact_sha256)



def test_ephemeral_holdout_rejects_default_disabled_parent_runner(tmp_path) -> None:
    runner = DockerRootlessRunner(
        DockerSandboxConfig(image="sha256:" + "c" * 64)
    )
    with pytest.raises(ValueError, match="must be enabled"):
        EphemeralHoldoutStore(ArtifactStore(tmp_path / "artifacts"), runner)


def test_boundary_holdout_includes_values_adjacent_to_parent_threshold_literals() -> None:
    from aether_genesis.holdout import _boundary_candidates, _parent_numeric_constants

    parent = b"def solve(value):\n    return 1 if value < 10 else 2\n"
    constants = _parent_numeric_constants(parent)
    candidates = _boundary_candidates(0, constants)
    assert 9 in candidates
    assert 10 in candidates
    assert 11 in candidates


@pytest.mark.parametrize(
    "value",
    [True, None, {"fixed": None}],
)
def test_holdout_rejects_finite_domains_instead_of_looping_forever(tmp_path, value) -> None:
    suite = TaskSuite("finite-domain", "v1", (TaskCase("sample", value, value),))
    store = EphemeralHoldoutStore(ArtifactStore(tmp_path / "artifacts"), IntegerParent())
    with pytest.raises(ValueError, match="domain is too small"):
        store.create(b"frozen-parent", suite, sample_count=8, seed=11)
