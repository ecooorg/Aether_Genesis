"""Small, dependency-free contracts for auditable research events."""

from __future__ import annotations

import hashlib
import json
import math
from dataclasses import asdict, dataclass, field
from datetime import UTC, datetime
from typing import Any
from uuid import uuid4

SCHEMA_VERSION = "1.0"


def _canonical_json(value: Any) -> str:
    return json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    )


@dataclass(frozen=True, slots=True)
class ResearchEvent:
    """Immutable event envelope; payloads must be JSON-serializable."""

    event_type: str
    payload: dict[str, Any]
    event_id: str = field(default_factory=lambda: str(uuid4()))
    occurred_at: str = field(default_factory=lambda: datetime.now(UTC).isoformat())
    schema_version: str = SCHEMA_VERSION
    source: str = "aether-genesis"
    provenance: dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.event_type.strip():
            raise ValueError("event_type must not be empty")
        if not self.event_id.strip():
            raise ValueError("event_id must not be empty")
        if not self.schema_version.strip():
            raise ValueError("schema_version must not be empty")
        try:
            datetime.fromisoformat(self.occurred_at)
        except ValueError as exc:
            raise ValueError("occurred_at must be an ISO-8601 timestamp") from exc
        # Fail early if a payload cannot be safely persisted as JSON.
        _canonical_json(self.to_dict(include_digest=False))

    def to_dict(self, *, include_digest: bool = True) -> dict[str, Any]:
        data = asdict(self)
        if include_digest:
            data["content_sha256"] = self.content_sha256
        return data

    @property
    def content_sha256(self) -> str:
        encoded = _canonical_json(self.to_dict(include_digest=False)).encode("utf-8")
        return hashlib.sha256(encoded).hexdigest()


@dataclass(frozen=True, slots=True)
class ExperimentResult:
    """Normalized outcome; incomplete and failed runs cannot be treated as success."""

    experiment_id: str
    status: str
    metrics: dict[str, float] = field(default_factory=dict)
    artifact_sha256: str | None = None
    evaluator_version: str | None = None
    notes: str = ""

    def __post_init__(self) -> None:
        allowed = {"passed", "failed", "inconclusive", "timed_out", "cancelled"}
        if self.status not in allowed:
            raise ValueError(f"status must be one of {sorted(allowed)}")
        if not self.experiment_id.strip():
            raise ValueError("experiment_id must not be empty")
        if any(
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not math.isfinite(value)
            for value in self.metrics.values()
        ):
            raise ValueError("all metric values must be finite numbers")
        if self.status == "passed" and not self.evaluator_version:
            raise ValueError("a passed result requires evaluator_version")
