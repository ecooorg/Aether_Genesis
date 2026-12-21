"""Provider-neutral, bounded candidate-generation contracts."""
from __future__ import annotations

import hashlib
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True, slots=True)
class CandidateProposal:
    parent_sha256: str
    candidate_sha256: str
    source: bytes
    generator_id: str
    generator_version: str
    configuration_sha256: str
    seed: int
    mutation_id: str


class CandidateGenerator(Protocol):
    """A generator proposes source artifacts; it never evaluates or archives them."""

    def generate(
        self,
        parent_source: bytes,
        *,
        parent_sha256: str,
        max_candidates: int,
        seed: int,
    ) -> Sequence[CandidateProposal]:
        """Return no more than max_candidates immutable candidate proposals."""


def validate_batch(
    proposals: Sequence[CandidateProposal],
    *,
    parent_source: bytes,
    parent_sha256: str,
    max_candidates: int,
    max_candidate_bytes: int,
) -> tuple[CandidateProposal, ...]:
    """Fail closed on unpinned, duplicated, oversized or misattributed proposals."""
    if max_candidates <= 0 or max_candidate_bytes <= 0:
        raise ValueError("candidate count and byte limits must be positive")
    if hashlib.sha256(parent_source).hexdigest() != parent_sha256:
        raise ValueError("parent source does not match the pinned parent digest")
    if len(proposals) > max_candidates:
        raise ValueError("generator exceeded the candidate batch limit")
    seen: set[str] = set()
    for proposal in proposals:
        if proposal.parent_sha256 != parent_sha256:
            raise ValueError("proposal references a different parent candidate")
        digest = hashlib.sha256(proposal.source).hexdigest()
        if digest != proposal.candidate_sha256:
            raise ValueError("proposal source digest mismatch")
        if digest in seen:
            raise ValueError("candidate batch contains duplicate source")
        seen.add(digest)
        if len(proposal.source) > max_candidate_bytes:
            raise ValueError("candidate source exceeds the per-candidate byte limit")
        if not proposal.generator_id.strip() or not proposal.generator_version.strip():
            raise ValueError("generator identity and version are required")
        if not proposal.mutation_id.strip() or proposal.seed < 0:
            raise ValueError("mutation identity and non-negative seed are required")
        if (
            len(proposal.configuration_sha256) != 64
            or any(char not in "0123456789abcdef" for char in proposal.configuration_sha256)
        ):
            raise ValueError("generator configuration must be pinned by SHA-256")
    return tuple(proposals)
