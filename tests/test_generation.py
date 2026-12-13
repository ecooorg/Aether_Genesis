from __future__ import annotations

import hashlib

import pytest

from aether_genesis.generation import CandidateProposal, validate_batch


def proposal(parent: bytes, source: bytes) -> CandidateProposal:
    return CandidateProposal(
        parent_sha256=hashlib.sha256(parent).hexdigest(),
        candidate_sha256=hashlib.sha256(source).hexdigest(),
        source=source,
        generator_id="test-generator",
        generator_version="1",
        configuration_sha256="a" * 64,
        seed=7,
        mutation_id="mutation-1",
    )


def test_candidate_batch_validates_parent_and_artifact_pins() -> None:
    parent = b"parent"
    child = proposal(parent, b"child")
    result = validate_batch(
        [child],
        parent_source=parent,
        parent_sha256=hashlib.sha256(parent).hexdigest(),
        max_candidates=3,
        max_candidate_bytes=1024,
    )
    assert result == (child,)


def test_candidate_batch_rejects_wrong_parent_and_duplicate() -> None:
    parent = b"parent"
    child = proposal(parent, b"child")
    wrong_parent = CandidateProposal(
        parent_sha256="b" * 64,
        candidate_sha256=child.candidate_sha256,
        source=child.source,
        generator_id=child.generator_id,
        generator_version=child.generator_version,
        configuration_sha256=child.configuration_sha256,
        seed=child.seed,
        mutation_id=child.mutation_id,
    )
    with pytest.raises(ValueError, match="different parent"):
        validate_batch(
            [wrong_parent],
            parent_source=parent,
            parent_sha256=hashlib.sha256(parent).hexdigest(),
            max_candidates=3,
            max_candidate_bytes=1024,
        )
    with pytest.raises(ValueError, match="duplicate"):
        validate_batch(
            [child, child],
            parent_source=parent,
            parent_sha256=hashlib.sha256(parent).hexdigest(),
            max_candidates=3,
            max_candidate_bytes=1024,
        )


def test_candidate_batch_rejects_oversized_and_excess_candidates() -> None:
    parent = b"parent"
    child = proposal(parent, b"child")
    with pytest.raises(ValueError, match="batch limit"):
        validate_batch(
            [child, child, child, child],
            parent_source=parent,
            parent_sha256=hashlib.sha256(parent).hexdigest(),
            max_candidates=3,
            max_candidate_bytes=1024,
        )
    with pytest.raises(ValueError, match="byte limit"):
        validate_batch(
            [child],
            parent_source=parent,
            parent_sha256=hashlib.sha256(parent).hexdigest(),
            max_candidates=3,
            max_candidate_bytes=1,
        )
