"""Immutable, replay-oriented run manifests."""
from __future__ import annotations

import hashlib
import json
import os
import tempfile
from dataclasses import asdict, dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from uuid import uuid4


def _canonical(value: dict[str, Any]) -> bytes:
    return json.dumps(
        value, sort_keys=True, separators=(",", ":"), allow_nan=False
    ).encode("utf-8")


def _digest(value: str) -> bool:
    return len(value) == 64 and all(char in "0123456789abcdef" for char in value)


@dataclass(frozen=True, slots=True)
class RunManifest:
    """Capture all immutable inputs needed to identify and replay an experiment."""

    code_revision: str
    configuration_sha256: str
    evaluator_id: str
    evaluator_version: str
    task_suite_id: str
    task_suite_version: str
    protected_suite_version: str
    worker_image: str
    worker_policy_version: str
    parent_candidate_sha256: str
    candidate_sha256: tuple[str, ...]
    seeds: tuple[int, ...]
    budgets_seconds: tuple[int, ...]
    run_id: str = field(default_factory=lambda: str(uuid4()))
    started_at: str = field(default_factory=lambda: datetime.now(UTC).isoformat())
    schema_version: int = 1
    evaluation_policy_id: str = "unspecified"
    evaluation_policy_version: str = "1"

    def __post_init__(self) -> None:
        digests = (
            self.code_revision,
            self.configuration_sha256,
            self.parent_candidate_sha256,
            *self.candidate_sha256,
        )
        if any(not _digest(value) for value in digests):
            raise ValueError("all code, configuration and candidate identities must be SHA-256")
        if (
            not self.run_id.strip()
            or not self.evaluator_id.strip()
            or not self.evaluator_version.strip()
        ):
            raise ValueError("run and evaluator identities must not be empty")
        if not self.task_suite_id.strip() or not self.task_suite_version.strip():
            raise ValueError("task suite identity and version are required")
        if not self.protected_suite_version.strip() or not self.worker_policy_version.strip():
            raise ValueError("protected suite and worker policy versions are required")
        if not self.worker_image.strip() or "@sha256:" not in self.worker_image:
            raise ValueError("worker image must be immutable and digest-pinned")
        if (
            not self.candidate_sha256
            or len(set(self.candidate_sha256)) != len(self.candidate_sha256)
        ):
            raise ValueError("candidate list must be non-empty and unique")
        if len(self.seeds) != len(self.budgets_seconds) or len(self.seeds) != len(
            self.candidate_sha256
        ):
            raise ValueError("each candidate requires one seed and one budget")
        if any(seed < 0 for seed in self.seeds) or any(
            budget <= 0 for budget in self.budgets_seconds
        ):
            raise ValueError("seeds must be non-negative and budgets positive")
        try:
            parsed = datetime.fromisoformat(self.started_at)
        except ValueError as exc:
            raise ValueError("started_at must be an ISO-8601 timestamp") from exc
        if parsed.tzinfo is None:
            raise ValueError("started_at must include a timezone")

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["manifest_sha256"] = hashlib.sha256(_canonical(data)).hexdigest()
        return data

    def write_once(self, path: str | Path) -> Path:
        """Atomically create a manifest; never overwrite a prior run record."""
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        content = json.dumps(self.to_dict(), sort_keys=True, indent=2) + "\n"
        descriptor, temporary = tempfile.mkstemp(prefix=".run-manifest-", dir=target.parent)
        try:
            with os.fdopen(descriptor, "w", encoding="utf-8") as stream:
                stream.write(content)
                stream.flush()
                os.fsync(stream.fileno())
            try:
                os.link(temporary, target)
            except FileExistsError as exc:
                raise FileExistsError(f"run manifest already exists: {target}") from exc
        finally:
            Path(temporary).unlink(missing_ok=True)
        return target
