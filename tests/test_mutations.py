from __future__ import annotations

import hashlib

import pytest

from aether_genesis.mutations import DeterministicPythonMutator


def test_mutator_emits_deterministic_bounded_digest_pinned_proposals() -> None:
    source = b"def solve(value):  # preserve this comment\n    return value + 7\n"
    digest = hashlib.sha256(source).hexdigest()
    mutator = DeterministicPythonMutator(max_candidates=3)
    first = mutator.generate(
        source, parent_sha256=digest, max_candidates=3, seed=42
    )
    second = mutator.generate(
        source, parent_sha256=digest, max_candidates=3, seed=42
    )
    assert first == second
    assert 0 < len(first) <= 3
    assert len({proposal.candidate_sha256 for proposal in first}) == len(first)
    assert all(proposal.parent_sha256 == digest for proposal in first)
    assert all(
        hashlib.sha256(proposal.source).hexdigest() == proposal.candidate_sha256
        for proposal in first
    )
    assert all(b"# preserve this comment" in proposal.source for proposal in first)


def test_mutator_rejects_unpinned_parent_and_excessive_batch() -> None:
    source = b"def solve(value): return value + 1\n"
    digest = hashlib.sha256(source).hexdigest()
    mutator = DeterministicPythonMutator(max_candidates=2)
    with pytest.raises(ValueError, match="pinned parent"):
        mutator.generate(
            source, parent_sha256="0" * 64, max_candidates=1, seed=1
        )
    with pytest.raises(ValueError, match="mutator limit"):
        mutator.generate(
            source, parent_sha256=digest, max_candidates=3, seed=1
        )


def test_mutator_returns_no_proposals_without_integer_literals() -> None:
    source = b"def solve(value): return value.upper()\n"
    digest = hashlib.sha256(source).hexdigest()
    proposals = DeterministicPythonMutator().generate(
        source, parent_sha256=digest, max_candidates=3, seed=1
    )
    assert proposals == ()
