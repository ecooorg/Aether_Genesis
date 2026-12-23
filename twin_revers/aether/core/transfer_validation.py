"""Independent receiver-side artifact validation and private append-only decision ledger.

This module never applies transferred code, runs candidate payloads, or promotes an agent.
Decision persistence is permitted only in the mounted private Aether-data ledger directory.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sqlite3
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from pathlib import Path, PurePosixPath
from typing import Any

SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
BLOCKED_PATHS = (
    ".github/workflows/",
    ".github/scripts/",
    "AGENTS.md",
    "VERSION_CYCLE",
    "pyproject.toml",
    "scripts/release_version.py",
)
DECISION_STATES = frozenset({
    "ACCEPTED", "ACCEPTED_WITH_LIMITATIONS", "REJECTED", "NEEDS_REVIEW", "ROLLED_BACK"
})


class TransferValidationError(ValueError):
    """Invalid transfer, policy, rollback receipt, or evidence ledger."""


def _sha(value: str) -> bool:
    return bool(SHA256_RE.fullmatch(value))


def _canonical(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def _digest(value: Any) -> str:
    return hashlib.sha256(_canonical(value).encode("utf-8")).hexdigest()


def _utc(value: datetime) -> datetime:
    if value.tzinfo is None or value.utcoffset() is None:
        raise TransferValidationError("timestamps must be timezone-aware")
    return value.astimezone(UTC)


def _safe_path(value: str) -> bool:
    path = PurePosixPath(value)
    if (
        not value
        or "\\" in value
        or path.is_absolute()
        or any(part in {"", ".", ".."} for part in path.parts)
    ):
        return False
    normalized = path.as_posix()
    return not any(normalized == item or normalized.startswith(item) for item in BLOCKED_PATHS)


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
    limitations: tuple[str, ...]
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
    sender_repo: str
    status: str
    reasons: tuple[str, ...]
    limitations: tuple[str, ...]
    artifact_sha256: str
    receiver_repo: str
    target_baseline_sha: str
    evaluator_id: str
    evaluator_sha256: str
    rollback_snapshot_sha256: str
    evidence_refs: tuple[str, ...]
    rollback_required: bool
    decided_at: datetime
    decision_sha256: str
    rollback_result_sha256: str | None = None
    rollback_verifier_id: str | None = None


@dataclass(frozen=True, slots=True)
class RollbackReceipt:
    transfer_id: str
    rollback_snapshot_sha256: str
    rollback_result_sha256: str
    verifier_id: str
    evidence_refs: tuple[str, ...]
    occurred_at: datetime


class TransferValidator:
    """Fail closed on integrity, provenance, compatibility, safety or evaluator mismatches."""

    def validate(
        self,
        envelope: TransferEnvelope,
        policy: TransferPolicy,
        *,
        now: datetime | None = None,
    ) -> TransferDecision:
        instant = _utc(now or datetime.now(UTC))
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
        artifact_digest = hashlib.sha256(envelope.artifact_json.encode("utf-8")).hexdigest()
        if not _sha(envelope.artifact_sha256) or artifact_digest != envelope.artifact_sha256:
            reasons.append("artifact_digest_mismatch")
        if not _sha(envelope.environment_sha256):
            reasons.append("invalid_environment_digest")
        if not _sha(envelope.evaluator_sha256):
            reasons.append("invalid_evaluator_digest")
        if policy.require_independent_evaluator and (
            not envelope.evaluator_id.strip() or envelope.evaluator_id == envelope.sender_repo
        ):
            reasons.append("evaluator_not_independent")
        if policy.require_rollback_snapshot and not _sha(envelope.rollback_snapshot_sha256):
            reasons.append("rollback_snapshot_missing_or_invalid")
        if envelope.test_verdict != "passed":
            reasons.append("tests_not_passed")
        if not set(envelope.dependencies) <= set(policy.allowed_dependencies):
            reasons.append("dependency_not_allowlisted")

        try:
            artifact = json.loads(envelope.artifact_json)
            if not isinstance(artifact, dict) or not isinstance(artifact.get("files"), list):
                raise ValueError("invalid files collection")
            files = artifact["files"]
            if not files:
                reasons.append("artifact_has_no_files")
            seen: set[str] = set()
            for item in files:
                if not isinstance(item, dict):
                    reasons.append("invalid_file_record")
                    continue
                path, content = item.get("path"), item.get("content")
                if not isinstance(path, str) or not _safe_path(path):
                    reasons.append("unsafe_or_invalid_path")
                elif path in seen:
                    reasons.append("duplicate_path")
                else:
                    seen.add(path)
                if not isinstance(content, str):
                    reasons.append("invalid_file_content")
            if artifact.get("claims_verified_improvement") is True:
                reasons.append("untrusted_improvement_claim")
        except (json.JSONDecodeError, TypeError, ValueError):
            reasons.append("invalid_artifact_format")

        reasons = list(dict.fromkeys(reasons))
        critical = {
            "receiver_identity_mismatch", "sender_not_allowlisted", "invalid_source_revision",
            "stale_target_baseline", "environment_mismatch", "incompatible_schema",
            "artifact_digest_mismatch", "invalid_environment_digest", "invalid_evaluator_digest",
            "evaluator_not_independent", "rollback_snapshot_missing_or_invalid", "tests_not_passed",
            "dependency_not_allowlisted", "unsafe_or_invalid_path", "invalid_artifact_format",
            "untrusted_improvement_claim", "artifact_has_no_files", "invalid_file_content",
            "invalid_file_record", "duplicate_path", "future_transfer_timestamp",
        }
        if any(reason in critical for reason in reasons):
            status = "REJECTED"
        elif reasons or not envelope.evidence_refs:
            status = "NEEDS_REVIEW"
            if not envelope.evidence_refs:
                reasons.append("evidence_references_missing")
        elif envelope.limitations:
            status = "ACCEPTED_WITH_LIMITATIONS"
        else:
            status = "ACCEPTED"
        body = {
            "transfer_id": envelope.transfer_id,
            "sender_repo": envelope.sender_repo,
            "status": status,
            "reasons": reasons,
            "limitations": envelope.limitations,
            "artifact_sha256": artifact_digest,
            "receiver_repo": envelope.receiver_repo,
            "target_baseline_sha": envelope.target_baseline_sha,
            "evaluator_id": envelope.evaluator_id,
            "evaluator_sha256": envelope.evaluator_sha256,
            "rollback_snapshot_sha256": envelope.rollback_snapshot_sha256,
            "evidence_refs": envelope.evidence_refs,
            "rollback_required": status not in {"ACCEPTED", "ACCEPTED_WITH_LIMITATIONS"},
            "decided_at": instant.isoformat(),
            "rollback_result_sha256": None,
            "rollback_verifier_id": None,
        }
        return TransferDecision(
            transfer_id=envelope.transfer_id,
            sender_repo=envelope.sender_repo,
            status=status,
            reasons=tuple(reasons),
            limitations=envelope.limitations,
            artifact_sha256=artifact_digest,
            receiver_repo=envelope.receiver_repo,
            target_baseline_sha=envelope.target_baseline_sha,
            evaluator_id=envelope.evaluator_id,
            evaluator_sha256=envelope.evaluator_sha256,
            rollback_snapshot_sha256=envelope.rollback_snapshot_sha256,
            evidence_refs=envelope.evidence_refs,
            rollback_required=body["rollback_required"],
            decided_at=instant,
            decision_sha256=_digest(body),
            rollback_result_sha256=None,
            rollback_verifier_id=None,
        )

    def record_rollback(
        self, decision: TransferDecision, receipt: RollbackReceipt
    ) -> TransferDecision:
        if _digest(_decision_payload(decision)) != decision.decision_sha256:
            raise TransferValidationError("transfer decision digest is invalid")
        if decision.status not in {"ACCEPTED", "ACCEPTED_WITH_LIMITATIONS"}:
            raise TransferValidationError("only an accepted transfer can be rolled back")
        if receipt.transfer_id != decision.transfer_id:
            raise TransferValidationError("rollback receipt transfer identity mismatch")
        if receipt.rollback_snapshot_sha256 != decision.rollback_snapshot_sha256:
            raise TransferValidationError("rollback snapshot identity mismatch")
        if not _sha(receipt.rollback_result_sha256):
            raise TransferValidationError("rollback result digest is invalid")
        if receipt.verifier_id in {
            decision.sender_repo, decision.evaluator_id, decision.receiver_repo
        }:
            raise TransferValidationError("rollback verifier must be independent")
        if not receipt.evidence_refs:
            raise TransferValidationError("rollback evidence references are required")
        instant = _utc(receipt.occurred_at)
        body = {
            "transfer_id": decision.transfer_id,
            "sender_repo": decision.sender_repo,
            "status": "ROLLED_BACK",
            "reasons": ("rollback_receipt_verified",),
            "limitations": decision.limitations,
            "artifact_sha256": decision.artifact_sha256,
            "receiver_repo": decision.receiver_repo,
            "target_baseline_sha": decision.target_baseline_sha,
            "evaluator_id": decision.evaluator_id,
            "evaluator_sha256": decision.evaluator_sha256,
            "rollback_snapshot_sha256": decision.rollback_snapshot_sha256,
            "evidence_refs": receipt.evidence_refs,
            "rollback_required": False,
            "decided_at": instant.isoformat(),
            "rollback_result_sha256": receipt.rollback_result_sha256,
            "rollback_verifier_id": receipt.verifier_id,
        }
        return TransferDecision(
            transfer_id=decision.transfer_id,
            sender_repo=decision.sender_repo,
            status="ROLLED_BACK",
            reasons=("rollback_receipt_verified",),
            limitations=decision.limitations,
            artifact_sha256=decision.artifact_sha256,
            receiver_repo=decision.receiver_repo,
            target_baseline_sha=decision.target_baseline_sha,
            evaluator_id=decision.evaluator_id,
            evaluator_sha256=decision.evaluator_sha256,
            rollback_snapshot_sha256=decision.rollback_snapshot_sha256,
            evidence_refs=receipt.evidence_refs,
            rollback_required=False,
            decided_at=instant,
            decision_sha256=_digest(body),
            rollback_result_sha256=receipt.rollback_result_sha256,
            rollback_verifier_id=receipt.verifier_id,
        )


def _decision_payload(decision: TransferDecision) -> dict[str, Any]:
    payload = asdict(decision)
    payload.pop("decision_sha256")
    payload["decided_at"] = decision.decided_at.isoformat()
    return payload


def persist_transfer_decision(
    decision: TransferDecision, *, store_dir: Path | None = None
) -> dict[str, Any]:
    """Append a decision only to the mounted private Aether-data store; no public fallback."""
    configured = os.environ.get("AETHER_LAB_LEDGER_DIR", "").strip()
    if not configured:
        raise PermissionError("AETHER_LAB_LEDGER_DIR is not configured")
    private_root = Path(configured).resolve()
    target_root = (store_dir or private_root).resolve()
    if target_root != private_root or not target_root.is_dir():
        raise PermissionError("transfer decisions may only be written to the mounted private ledger")
    database = target_root / "reverse-transfer-decisions.sqlite3"
    if database.is_symlink():
        raise PermissionError("private transfer ledger cannot be a symlink")
    if decision.status not in DECISION_STATES:
        raise TransferValidationError("unknown transfer decision state")
    payload = _decision_payload(decision)
    if _digest(payload) != decision.decision_sha256:
        raise TransferValidationError("transfer decision digest is invalid")
    payload["decision_sha256"] = decision.decision_sha256
    encoded = _canonical(payload)
    with sqlite3.connect(database, timeout=15) as connection:
        connection.execute("PRAGMA synchronous=FULL")
        connection.execute(
            "CREATE TABLE IF NOT EXISTS transfer_events ("
            "seq INTEGER PRIMARY KEY AUTOINCREMENT, transfer_id TEXT NOT NULL, "
            "status TEXT NOT NULL, payload TEXT NOT NULL, previous_hash TEXT NOT NULL, "
            "event_hash TEXT NOT NULL UNIQUE, created_at TEXT NOT NULL)"
        )
        connection.execute(
            "CREATE TRIGGER IF NOT EXISTS transfer_events_no_update "
            "BEFORE UPDATE ON transfer_events BEGIN "
            "SELECT RAISE(ABORT, 'append-only transfer ledger'); END"
        )
        connection.execute(
            "CREATE TRIGGER IF NOT EXISTS transfer_events_no_delete "
            "BEFORE DELETE ON transfer_events BEGIN "
            "SELECT RAISE(ABORT, 'append-only transfer ledger'); END"
        )
        connection.execute("BEGIN IMMEDIATE")
        row = connection.execute(
            "SELECT seq, event_hash FROM transfer_events ORDER BY seq DESC LIMIT 1"
        ).fetchone()
        previous = row[1] if row else "0" * 64
        event_hash = hashlib.sha256((previous + encoded).encode("utf-8")).hexdigest()
        cursor = connection.execute(
            "INSERT INTO transfer_events "
            "(transfer_id, status, payload, previous_hash, event_hash, created_at) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (
                decision.transfer_id, decision.status, encoded, previous, event_hash,
                decision.decided_at.isoformat(),
            ),
        )
        sequence = int(cursor.lastrowid)
        connection.commit()
    return {
        "seq": sequence,
        "transfer_id": decision.transfer_id,
        "status": decision.status,
        "previous_hash": previous,
        "event_hash": event_hash,
    }


def verify_transfer_ledger(database: Path) -> list[str]:
    """Return chain/sequence errors; an empty list means the private ledger verifies."""
    if not database.is_file() or database.is_symlink():
        raise FileNotFoundError("private transfer ledger does not exist")
    errors: list[str] = []
    previous = "0" * 64
    with sqlite3.connect(database) as connection:
        rows = connection.execute(
            "SELECT seq, payload, previous_hash, event_hash "
            "FROM transfer_events ORDER BY seq"
        ).fetchall()
    for expected, row in enumerate(rows, start=1):
        sequence, payload, claimed_previous, claimed_hash = row
        if sequence != expected:
            errors.append(f"sequence_gap:{expected}")
        if claimed_previous != previous:
            errors.append(f"previous_hash_mismatch:{sequence}")
        actual = hashlib.sha256((previous + payload).encode("utf-8")).hexdigest()
        if actual != claimed_hash:
            errors.append(f"event_hash_mismatch:{sequence}")
        previous = claimed_hash
    return errors
