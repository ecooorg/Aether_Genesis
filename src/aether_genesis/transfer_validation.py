"""Fail-closed receiver-side validation for cross-agent artifacts.

Validation is a decision record only: it never applies patches, executes payloads, or grants
promotion authority. Callers may persist the result in the append-only evidence ledger.
"""
from __future__ import annotations

import hashlib
import json
import re
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from pathlib import PurePosixPath
from typing import Any

from .contracts import ResearchEvent
from .evidence import EvidenceLedger

SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
ACCEPTED_STATES = frozenset(
    {"ACCEPTED", "ACCEPTED_WITH_LIMITATIONS", "REJECTED", "NEEDS_REVIEW", "ROLLED_BACK"}
)
PROTECTED_PATHS = (
    ".github/workflows/",
    ".github/scripts/",
    "AGENTS.md",
    "VERSION_CYCLE",
    "pyproject.toml",
    "scripts/release_version.py",
)


@dataclass(frozen=True, slots=True)
class TransferEnvelope:
    transfer_id: str
    sender_repo: str
    receiver_repo: str
    source_sha: str
    artifact_schema: str
    artifact_json: str
    artifact_sha256: str
    target_baseline_sha: str
    environment_sha256: str
    dependencies: tuple[str, ...]
    test_verdict: str
    evaluator_id: str
    evaluator_sha256: str
    evidence_refs: tuple[str, ...]
    rollback_snapshot_sha256: str
    created_at: datetime


@dataclass(frozen=True, slots=True)
class TransferPolicy:
    receiver_repo: str
    expected_baseline_sha: str
    environment_sha256: str
    accepted_schemas: tuple[str, ...]
    allowed_dependencies: tuple[str, ...]
    allowed_source_repos: tuple[str, ...]
    require_independent_evaluator: bool = True
    require_rollback_snapshot: bool = True


@dataclass(frozen=True, slots=True)
class TransferDecision:
    transfer_id: str
    status: str
    reasons: tuple[str, ...]
    artifact_sha256: str
    receiver_repo: str
    target_baseline_sha: str
    evaluator_id: str
    evidence_refs: tuple[str, ...]
    rollback_required: bool
    decided_at: datetime
    decision_sha256: str


def _sha(value: str) -> bool:
    return bool(SHA256_RE.fullmatch(value))


def _canonical_digest(value: Any) -> str:
    encoded = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _valid_file_path(value: str) -> bool:
    path = PurePosixPath(value)
    if (
        not value
        or "\\" in value
        or path.is_absolute()
        or any(part in {"", ".", ".."} for part in path.parts)
    ):
        return False
    normalized = path.as_posix()
    return not any(
        normalized == protected or normalized.startswith(protected)
        for protected in PROTECTED_PATHS
    )


class TransferValidator:
    """Validate identity, integrity, compatibility and independent test evidence."""

    def validate(
        self,
        envelope: TransferEnvelope,
        policy: TransferPolicy,
        *,
        now: datetime | None = None,
    ) -> TransferDecision:
        instant = now or datetime.now(UTC)
        if instant.tzinfo is None or instant.utcoffset() is None:
            raise ValueError("decision timestamp must be timezone-aware")
        instant = instant.astimezone(UTC)
        reasons: list[str] = []

        if envelope.receiver_repo != policy.receiver_repo:
            reasons.append("receiver_identity_mismatch")
        if envelope.sender_repo not in policy.allowed_source_repos:
            reasons.append("sender_not_allowlisted")
        if not _sha(envelope.source_sha):
            reasons.append("invalid_source_revision")
        if envelope.target_baseline_sha != policy.expected_baseline_sha:
            reasons.append("stale_target_baseline")
        if envelope.environment_sha256 != policy.environment_sha256:
            reasons.append("environment_mismatch")
        if envelope.artifact_schema not in policy.accepted_schemas:
            reasons.append("incompatible_schema")
        calculated_artifact_sha = hashlib.sha256(
            envelope.artifact_json.encode("utf-8")
        ).hexdigest()
        if (
            not _sha(envelope.artifact_sha256)
            or calculated_artifact_sha != envelope.artifact_sha256
        ):
            reasons.append("artifact_digest_mismatch")
        if not _sha(envelope.environment_sha256):
            reasons.append("invalid_environment_digest")
        if not _sha(envelope.evaluator_sha256):
            reasons.append("invalid_evaluator_digest")
        if policy.require_independent_evaluator and (
            not envelope.evaluator_id.strip()
            or envelope.evaluator_id == envelope.sender_repo
        ):
            reasons.append("evaluator_not_independent")
        if policy.require_rollback_snapshot and not _sha(envelope.rollback_snapshot_sha256):
            reasons.append("rollback_snapshot_missing_or_invalid")
        if envelope.test_verdict != "passed":
            reasons.append("tests_not_passed")
        if not envelope.evidence_refs:
            reasons.append("evidence_references_missing")
        if not set(envelope.dependencies) <= set(policy.allowed_dependencies):
            reasons.append("dependency_not_allowlisted")

        try:
            artifact = json.loads(envelope.artifact_json)
            if not isinstance(artifact, dict) or not isinstance(artifact.get("files"), list):
                raise ValueError("artifact must contain a files list")
            files = artifact["files"]
            if not files:
                reasons.append("artifact_has_no_files")
            seen_paths: set[str] = set()
            for item in files:
                if not isinstance(item, dict):
                    reasons.append("invalid_file_record")
                    continue
                path = item.get("path")
                content = item.get("content")
                if not isinstance(path, str) or not _valid_file_path(path):
                    reasons.append("unsafe_or_invalid_path")
                elif path in seen_paths:
                    reasons.append("duplicate_path")
                else:
                    seen_paths.add(path)
                if not isinstance(content, str):
                    reasons.append("invalid_file_content")
            if artifact.get("claims_verified_improvement") is True:
                reasons.append("untrusted_improvement_claim")
        except (json.JSONDecodeError, ValueError, TypeError):
            reasons.append("invalid_artifact_format")

        reasons = list(dict.fromkeys(reasons))
        if reasons:
            status = "REJECTED" if any(
                reason in {
                    "receiver_identity_mismatch", "sender_not_allowlisted",
                    "invalid_source_revision", "stale_target_baseline",
                    "environment_mismatch", "incompatible_schema",
                    "artifact_digest_mismatch", "invalid_environment_digest",
                    "invalid_evaluator_digest", "evaluator_not_independent",
                    "rollback_snapshot_missing_or_invalid", "tests_not_passed",
                    "dependency_not_allowlisted", "unsafe_or_invalid_path",
                    "invalid_artifact_format", "untrusted_improvement_claim",
                }
                for reason in reasons
            ) else "NEEDS_REVIEW"
        else:
            status = "ACCEPTED"
        payload = {
            "transfer_id": envelope.transfer_id,
            "status": status,
            "reasons": reasons,
            "artifact_sha256": calculated_artifact_sha,
            "receiver_repo": envelope.receiver_repo,
            "target_baseline_sha": envelope.target_baseline_sha,
            "evaluator_id": envelope.evaluator_id,
            "evidence_refs": envelope.evidence_refs,
            "rollback_required": status != "ACCEPTED",
            "decided_at": instant.isoformat(),
        }
        return TransferDecision(
            transfer_id=envelope.transfer_id,
            status=status,
            reasons=tuple(reasons),
            artifact_sha256=calculated_artifact_sha,
            receiver_repo=envelope.receiver_repo,
            target_baseline_sha=envelope.target_baseline_sha,
            evaluator_id=envelope.evaluator_id,
            evidence_refs=envelope.evidence_refs,
            rollback_required=status != "ACCEPTED",
            decided_at=instant,
            decision_sha256=_canonical_digest(payload),
        )


def persist_transfer_decision(
    ledger: EvidenceLedger,
    envelope: TransferEnvelope,
    decision: TransferDecision,
) -> dict[str, Any]:
    """Append a tamper-evident decision; never mutate an earlier transfer outcome."""
    if decision.transfer_id != envelope.transfer_id:
        raise ValueError("transfer decision identity mismatch")
    if decision.status not in ACCEPTED_STATES:
        raise ValueError("unknown transfer decision state")
    transfer_payload = asdict(envelope)
    transfer_payload["created_at"] = envelope.created_at.isoformat()
    decision_payload = asdict(decision)
    decision_payload["decided_at"] = decision.decided_at.isoformat()
    payload = {
        "transfer": transfer_payload,
        "decision": decision_payload,
        "execution_authorized": False,
        "promotion_authorized": False,
    }
    event = ResearchEvent(
        event_type="transfer.validation_decided",
        payload=payload,
        source="aether-genesis.transfer-validator",
        provenance={
            "receiver_repo": decision.receiver_repo,
            "artifact_sha256": decision.artifact_sha256,
            "decision_sha256": decision.decision_sha256,
        },
    )
    return ledger.append(event)
