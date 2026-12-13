"""Path-allowlisted, digest-pinned multi-file candidate patch contracts."""

from __future__ import annotations

import hashlib
from collections.abc import Collection
from dataclasses import dataclass
from pathlib import PurePosixPath

_SHA256_LENGTH = 64

# These control evaluator trust, execution policy, evidence integrity or release.
PROTECTED_CANDIDATE_PATHS = frozenset(
    {
        "src/aether_genesis/config.py",
        "src/aether_genesis/contracts.py",
        "src/aether_genesis/evaluation.py",
        "src/aether_genesis/evidence.py",
        "src/aether_genesis/experiments.py",
        "src/aether_genesis/generation.py",
        "src/aether_genesis/manifests.py",
        "src/aether_genesis/mutations.py",
        "src/aether_genesis/sandbox.py",
        "src/aether_genesis/benchmark.py",
        "src/aether_genesis/fixtures.py",
        "pyproject.toml",
        ".github/workflows/ci.yml",
        ".github/workflows/version-cycle.yml",
        "sandbox/Dockerfile",
    }
)


def _valid_digest(value: str) -> bool:
    return len(value) == _SHA256_LENGTH and all(
        character in "0123456789abcdef" for character in value
    )


def _validate_candidate_path(path: str) -> None:
    if not path or "\\" in path or "\x00" in path:
        raise ValueError("candidate patch path must be a non-empty POSIX path")
    parsed = PurePosixPath(path)
    if (
        parsed.is_absolute()
        or path != parsed.as_posix()
        or any(part in {"", ".", ".."} for part in parsed.parts)
    ):
        raise ValueError("candidate patch path must be normalized and traversal-free")
    if not path.startswith("src/aether_genesis/") or not path.endswith(".py"):
        raise ValueError("candidate patches are restricted to allowlisted Python source files")


@dataclass(frozen=True, slots=True)
class CandidateFilePatch:
    path: str
    content: bytes
    sha256: str

    @classmethod
    def create(cls, path: str, content: bytes) -> CandidateFilePatch:
        return cls(path=path, content=content, sha256=hashlib.sha256(content).hexdigest())


@dataclass(frozen=True, slots=True)
class CandidatePatchSet:
    parent_tree_sha256: str
    patches: tuple[CandidateFilePatch, ...]


def validate_candidate_patch_set(
    patch_set: CandidatePatchSet,
    *,
    allowed_paths: Collection[str],
    max_changed_files: int,
    max_total_bytes: int,
    protected_paths: Collection[str] = PROTECTED_CANDIDATE_PATHS,
) -> tuple[CandidateFilePatch, ...]:
    """Validate a candidate patch without applying it to the trusted checkout."""
    if not _valid_digest(patch_set.parent_tree_sha256):
        raise ValueError("parent tree identity must be a SHA-256 digest")
    if max_changed_files <= 0 or max_total_bytes <= 0:
        raise ValueError("candidate patch limits must be positive")
    if not patch_set.patches:
        raise ValueError("candidate patch set must not be empty")
    if len(patch_set.patches) > max_changed_files:
        raise ValueError("candidate patch set exceeds changed-file limit")

    allowlist = frozenset(allowed_paths)
    protected = frozenset(protected_paths) | PROTECTED_CANDIDATE_PATHS
    seen: set[str] = set()
    total_bytes = 0
    for patch in patch_set.patches:
        _validate_candidate_path(patch.path)
        if patch.path in seen:
            raise ValueError("candidate patch set contains duplicate paths")
        seen.add(patch.path)
        if patch.path in protected:
            raise ValueError(f"candidate patch targets protected path: {patch.path}")
        if patch.path not in allowlist:
            raise ValueError(f"candidate patch path is not explicitly allowlisted: {patch.path}")
        digest = hashlib.sha256(patch.content).hexdigest()
        if patch.sha256 != digest:
            raise ValueError(f"candidate patch content digest mismatch: {patch.path}")
        total_bytes += len(patch.content)
        if total_bytes > max_total_bytes:
            raise ValueError("candidate patch set exceeds total byte limit")
    return tuple(patch_set.patches)
