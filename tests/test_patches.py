from __future__ import annotations

import hashlib

import pytest

from aether_genesis.patches import (
    CandidateFilePatch,
    CandidatePatchSet,
    validate_candidate_patch_set,
)


def test_patch_set_accepts_only_digest_pinned_allowlisted_source_files() -> None:
    patch = CandidateFilePatch.create(
        "src/aether_genesis/reasoning.py", b"def solve(value): return value + 1\n"
    )
    patch_set = CandidatePatchSet("a" * 64, (patch,))
    accepted = validate_candidate_patch_set(
        patch_set,
        allowed_paths={"src/aether_genesis/reasoning.py"},
        max_changed_files=2,
        max_total_bytes=1024,
    )
    assert accepted == (patch,)


@pytest.mark.parametrize(
    "path",
    (
        "../src/aether_genesis/reasoning.py",
        "src/aether_genesis/../evaluation.py",
        "/src/aether_genesis/reasoning.py",
        "src\\aether_genesis\\reasoning.py",
        "tests/test_reasoning.py",
    ),
)
def test_patch_set_rejects_traversal_and_non_source_paths(path: str) -> None:
    patch = CandidateFilePatch.create(path, b"candidate")
    with pytest.raises(ValueError, match="path"):
        validate_candidate_patch_set(
            CandidatePatchSet("a" * 64, (patch,)),
            allowed_paths={path},
            max_changed_files=2,
            max_total_bytes=1024,
        )


def test_patch_set_protects_evaluator_governance_and_worker_policy() -> None:
    for path in (
        "src/aether_genesis/evaluation.py",
        "src/aether_genesis/evidence.py",
        "src/aether_genesis/sandbox.py",
        "src/aether_genesis/config.py",
    ):
        patch = CandidateFilePatch.create(path, b"candidate")
        with pytest.raises(ValueError, match="protected"):
            validate_candidate_patch_set(
                CandidatePatchSet("a" * 64, (patch,)),
                allowed_paths={path},
                max_changed_files=2,
                max_total_bytes=1024,
            )


def test_patch_set_enforces_count_size_and_content_integrity() -> None:
    first = CandidateFilePatch.create("src/aether_genesis/first.py", b"one")
    second = CandidateFilePatch.create("src/aether_genesis/second.py", b"two")
    allowlist = {"src/aether_genesis/first.py", "src/aether_genesis/second.py"}
    with pytest.raises(ValueError, match="changed-file"):
        validate_candidate_patch_set(
            CandidatePatchSet("a" * 64, (first, second)),
            allowed_paths=allowlist,
            max_changed_files=1,
            max_total_bytes=100,
        )
    with pytest.raises(ValueError, match="total byte"):
        validate_candidate_patch_set(
            CandidatePatchSet("a" * 64, (first, second)),
            allowed_paths=allowlist,
            max_changed_files=2,
            max_total_bytes=5,
        )
    forged = CandidateFilePatch(first.path, first.content, "f" * 64)
    with pytest.raises(ValueError, match="digest mismatch"):
        validate_candidate_patch_set(
            CandidatePatchSet("a" * 64, (forged,)),
            allowed_paths=allowlist,
            max_changed_files=2,
            max_total_bytes=100,
        )


def test_patch_set_rejects_duplicate_paths_and_invalid_parent_digest() -> None:
    patch = CandidateFilePatch.create("src/aether_genesis/feature.py", b"data")
    with pytest.raises(ValueError, match="duplicate"):
        validate_candidate_patch_set(
            CandidatePatchSet("a" * 64, (patch, patch)),
            allowed_paths={patch.path},
            max_changed_files=3,
            max_total_bytes=100,
        )
    with pytest.raises(ValueError, match="parent tree"):
        validate_candidate_patch_set(
            CandidatePatchSet("not-a-digest", (patch,)),
            allowed_paths={patch.path},
            max_changed_files=3,
            max_total_bytes=100,
        )
