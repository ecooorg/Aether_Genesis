"""Requirement-to-evidence traceability with fail-closed exact-SHA completion.

A requirement can be DONE only when implementation, artifact, tests, successful CI on the
same commit, provenance and independent validation are all present and digest-bound.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from pathlib import PurePosixPath
from typing import Any

from .contracts import ResearchEvent
from .evidence import EvidenceLedger

SHA256_LENGTH = 64
SHA40_LENGTH = 40


class TraceabilityError(ValueError):
    """Invalid traceability evidence or persistence request."""


def _sha(value: str, length: int = SHA256_LENGTH) -> bool:
    return len(value) == length and all(char in "0123456789abcdef" for char in value)


def _canonical(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def _digest(value: Any) -> str:
    return hashlib.sha256(_canonical(value).encode("utf-8")).hexdigest()


def _safe_source_path(value: str) -> bool:
    path = PurePosixPath(value)
    return bool(value) and not path.is_absolute() and all(
        part not in {"", ".", ".."} for part in path.parts
    )


@dataclass(frozen=True, slots=True)
class RequirementEvidence:
    requirement_id: str
    component_id: str
    repository: str
    commit_sha: str
    source_path: str
    source_sha256: str
    artifact_sha256: str
    test_ids: tuple[str, ...]
    ci_run_id: str
    ci_sha: str
    ci_conclusion: str
    model_id: str
    role_id: str
    occurred_at: datetime
    result: str
    provenance_sha256: str
    independent_validator: str
    independent_validation_sha256: str
    independent_validation_result: str
    evidence_refs: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class TraceabilityDecision:
    requirement_id: str
    component_id: str
    status: str
    reasons: tuple[str, ...]
    exact_sha_verified: bool
    evidence_digest: str
    decided_at: datetime
    decision_digest: str


class TraceabilityValidator:
    """Evaluate the full Requirement → Design → Code → Test → CI → SHA → Independent Validation chain."""

    def evaluate(
        self, evidence: RequirementEvidence, *, now: datetime | None = None
    ) -> TraceabilityDecision:
        instant = now or datetime.now(UTC)
        if instant.tzinfo is None or instant.utcoffset() is None:
            raise TraceabilityError("decision timestamp must be timezone-aware")
        instant = instant.astimezone(UTC)
        missing: list[str] = []
        blocked: list[str] = []

        for field in (
            "requirement_id", "component_id", "repository", "commit_sha", "source_path",
            "ci_run_id", "model_id", "role_id", "independent_validator",
        ):
            if not getattr(evidence, field).strip():
                missing.append(f"missing_{field}")
        if not evidence.test_ids:
            missing.append("missing_test_ids")
        if not evidence.evidence_refs:
            missing.append("missing_evidence_refs")
        for name in (
            "commit_sha", "ci_sha",
        ):
            if not _sha(getattr(evidence, name), SHA40_LENGTH):
                blocked.append(f"invalid_{name}")
        for name in (
            "source_sha256", "artifact_sha256", "provenance_sha256",
            "independent_validation_sha256",
        ):
            if not _sha(getattr(evidence, name)):
                blocked.append(f"invalid_{name}")
        if evidence.ci_sha != evidence.commit_sha:
            blocked.append("ci_sha_mismatch")
        if evidence.ci_conclusion != "success":
            blocked.append("ci_not_successful")
        if evidence.result != "passed":
            blocked.append("implementation_or_test_result_not_passed")
        if evidence.independent_validation_result != "passed":
            blocked.append("independent_validation_not_passed")
        if evidence.independent_validator == evidence.model_id:
            blocked.append("independent_validator_matches_model")
        if not _safe_source_path(evidence.source_path):
            blocked.append("unsafe_source_path")
        if any(not item.strip() for item in evidence.test_ids):
            blocked.append("invalid_test_id")
        if any(not item.strip() for item in evidence.evidence_refs):
            blocked.append("invalid_evidence_reference")

        if blocked:
            status = "BLOCKED"
        elif missing:
            status = "INCOMPLETE"
        else:
            status = "DONE"
        exact_sha = (
            _sha(evidence.commit_sha, SHA40_LENGTH)
            and evidence.ci_sha == evidence.commit_sha
            and evidence.ci_conclusion == "success"
        )
        evidence_payload = asdict(evidence)
        evidence_payload["occurred_at"] = evidence.occurred_at.isoformat()
        evidence_digest = _digest(evidence_payload)
        decision_payload = {
            "requirement_id": evidence.requirement_id,
            "component_id": evidence.component_id,
            "status": status,
            "reasons": tuple(blocked + missing),
            "exact_sha_verified": exact_sha,
            "evidence_digest": evidence_digest,
            "decided_at": instant.isoformat(),
        }
        return TraceabilityDecision(
            requirement_id=evidence.requirement_id,
            component_id=evidence.component_id,
            status=status,
            reasons=tuple(blocked + missing),
            exact_sha_verified=exact_sha,
            evidence_digest=evidence_digest,
            decided_at=instant,
            decision_digest=_digest(decision_payload),
        )


def stale_evidence(
    records: tuple[RequirementEvidence, ...], current_sha_by_repo: dict[str, str]
) -> tuple[str, ...]:
    """Return requirement IDs whose evidence is not bound to the repository's current commit."""
    stale = []
    for item in records:
        current = current_sha_by_repo.get(item.repository)
        if current is None or current != item.commit_sha or item.ci_sha != item.commit_sha:
            stale.append(item.requirement_id)
    return tuple(sorted(set(stale)))


def persist_traceability_decision(
    ledger: EvidenceLedger,
    evidence: RequirementEvidence,
    decision: TraceabilityDecision,
) -> dict[str, Any]:
    """Append a traceability result; DONE carries no execution or promotion authority."""
    if evidence.requirement_id != decision.requirement_id:
        raise TraceabilityError("requirement identity mismatch")
    if decision.status not in {"DONE", "INCOMPLETE", "BLOCKED"}:
        raise TraceabilityError("unknown traceability state")
    evidence_payload = asdict(evidence)
    evidence_payload["occurred_at"] = evidence.occurred_at.isoformat()
    decision_payload = asdict(decision)
    decision_payload["decided_at"] = decision.decided_at.isoformat()
    payload = {
        "requirement_evidence": evidence_payload,
        "traceability_decision": decision_payload,
        "execution_authorized": False,
        "promotion_authorized": False,
    }
    event = ResearchEvent(
        event_type="requirement.traceability_decided",
        payload=payload,
        source="aether-genesis.traceability",
        provenance={
            "repository": evidence.repository,
            "commit_sha": evidence.commit_sha,
            "evidence_digest": decision.evidence_digest,
            "decision_digest": decision.decision_digest,
        },
    )
    return ledger.append(event)
