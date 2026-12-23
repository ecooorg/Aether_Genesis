from __future__ import annotations

import hashlib
import json
import sqlite3
from dataclasses import replace
from datetime import UTC, datetime

import pytest

from aether.core.transfer_validation import (
    RollbackReceipt,
    TransferEnvelope,
    TransferPolicy,
    TransferValidationError,
    TransferValidator,
    persist_transfer_decision,
    verify_transfer_ledger,
)

NOW = datetime(2026, 12, 22, 12, tzinfo=UTC)
SHA = "a" * 64
ENV = "b" * 64
EVALUATOR = "c" * 64
ROLLBACK = "d" * 64
ARTIFACT = json.dumps(
    {"files": [{"path": "aether/core/new_module.py", "content": "value = 1"}]},
    sort_keys=True,
    separators=(",", ":"),
)


def envelope(**changes):
    values = {
        "transfer_id": "transfer-1",
        "sender_repo": "ecooorg/Aether_Genesis",
        "receiver_repo": "ecooorg/Aether_Reverse",
        "source_sha": SHA,
        "artifact_schema": "patch-manifest@1",
        "artifact_json": ARTIFACT,
        "artifact_sha256": hashlib.sha256(ARTIFACT.encode()).hexdigest(),
        "target_baseline_sha": SHA,
        "environment_sha256": ENV,
        "dependencies": ("stdlib",),
        "test_verdict": "passed",
        "evaluator_id": "ecooorg/Aether_Lab",
        "evaluator_sha256": EVALUATOR,
        "evidence_refs": ("lab-evidence://run/123",),
        "rollback_snapshot_sha256": ROLLBACK,
        "limitations": (),
        "created_at": NOW,
    }
    values.update(changes)
    return TransferEnvelope(**values)


def policy(**changes):
    values = {
        "receiver_repo": "ecooorg/Aether_Reverse",
        "expected_baseline_sha": SHA,
        "environment_sha256": ENV,
        "accepted_schemas": ("patch-manifest@1",),
        "allowed_dependencies": ("stdlib",),
        "allowed_source_repos": ("ecooorg/Aether_Genesis",),
    }
    values.update(changes)
    return TransferPolicy(**values)


def test_accepts_receiver_validated_transfer_and_persists_with_hash_chain(tmp_path, monkeypatch):
    item = envelope()
    decision = TransferValidator().validate(item, policy(), now=NOW)
    assert decision.status == "ACCEPTED"
    monkeypatch.setenv("AETHER_LAB_LEDGER_DIR", str(tmp_path))
    first = persist_transfer_decision(decision)
    limited = TransferValidator().validate(
        envelope(limitations=("independent semantic review required",)), policy(), now=NOW
    )
    second = persist_transfer_decision(limited)
    assert first["seq"] == 1
    assert second["seq"] == 2
    rejected = TransferValidator().validate(envelope(test_verdict="failed"), policy(), now=NOW)
    review = TransferValidator().validate(envelope(evidence_refs=()), policy(), now=NOW)
    rolled = TransferValidator().record_rollback(
        decision,
        RollbackReceipt(
            transfer_id="transfer-1", rollback_snapshot_sha256=ROLLBACK,
            rollback_result_sha256="e" * 64, verifier_id="independent-rollback-verifier",
            evidence_refs=("rollback-evidence://1",), occurred_at=NOW,
        ),
    )
    assert persist_transfer_decision(rejected)["seq"] == 3
    assert persist_transfer_decision(review)["seq"] == 4
    assert persist_transfer_decision(rolled)["seq"] == 5
    assert verify_transfer_ledger(tmp_path / "reverse-transfer-decisions.sqlite3") == []


def test_rejects_corruption_stale_baseline_sender_substitution_and_unsafe_paths():
    validator = TransferValidator()
    corrupt = validator.validate(envelope(artifact_sha256="f" * 64), policy(), now=NOW)
    stale = validator.validate(envelope(target_baseline_sha="e" * 40), policy(), now=NOW)
    substituted = validator.validate(envelope(sender_repo="attacker/repo"), policy(), now=NOW)
    unsafe_payload = json.dumps({"files": [{"path": "../outside.py", "content": "x"}]})
    unsafe = validator.validate(
        envelope(
            artifact_json=unsafe_payload,
            artifact_sha256=hashlib.sha256(unsafe_payload.encode()).hexdigest(),
        ),
        policy(),
        now=NOW,
    )
    assert "artifact_digest_mismatch" in corrupt.reasons
    assert "stale_target_baseline" in stale.reasons
    assert "sender_not_allowlisted" in substituted.reasons
    assert "unsafe_or_invalid_path" in unsafe.reasons


def test_schema_dependency_tests_and_untrusted_claims_fail_closed():
    payload = json.dumps(
        {"files": [{"path": "aether/new.py", "content": "x"}],
         "claims_verified_improvement": True}
    )
    decision = TransferValidator().validate(
        envelope(
            artifact_schema="patch-manifest@99",
            artifact_json=payload,
            artifact_sha256=hashlib.sha256(payload.encode()).hexdigest(),
            dependencies=("unknown",),
            test_verdict="failed",
        ),
        policy(),
        now=NOW,
    )
    assert decision.status == "REJECTED"
    assert {
        "incompatible_schema", "dependency_not_allowlisted",
        "tests_not_passed", "untrusted_improvement_claim",
    } <= set(decision.reasons)


def test_missing_evidence_requires_review_and_limitations_are_explicit():
    validator = TransferValidator()
    review = validator.validate(envelope(evidence_refs=()), policy(), now=NOW)
    limited = validator.validate(
        envelope(limitations=("source semantics require additional independent review",)),
        policy(),
        now=NOW,
    )
    assert review.status == "NEEDS_REVIEW"
    assert limited.status == "ACCEPTED_WITH_LIMITATIONS"


def test_rollback_requires_independent_receipt():
    validator = TransferValidator()
    accepted = validator.validate(envelope(), policy(), now=NOW)
    receipt = RollbackReceipt(
        transfer_id="transfer-1",
        rollback_snapshot_sha256=ROLLBACK,
        rollback_result_sha256="e" * 64,
        verifier_id="independent-rollback-verifier",
        evidence_refs=("rollback-evidence://run/1",),
        occurred_at=NOW,
    )
    rolled_back = validator.record_rollback(accepted, receipt)
    assert rolled_back.status == "ROLLED_BACK"
    assert rolled_back.rollback_required is False
    with pytest.raises(TransferValidationError, match="independent"):
        validator.record_rollback(
            accepted,
            replace(receipt, verifier_id="ecooorg/Aether_Genesis"),
        )


def test_private_ledger_refuses_public_or_unconfigured_write(tmp_path, monkeypatch):
    decision = TransferValidator().validate(envelope(), policy(), now=NOW)
    monkeypatch.delenv("AETHER_LAB_LEDGER_DIR", raising=False)
    with pytest.raises(PermissionError, match="not configured"):
        persist_transfer_decision(decision)
    monkeypatch.setenv("AETHER_LAB_LEDGER_DIR", str(tmp_path))
    other = tmp_path / "other"
    other.mkdir()
    with pytest.raises(PermissionError, match="only be written"):
        persist_transfer_decision(decision, store_dir=other)


def test_append_only_ledger_rejects_update_and_delete(tmp_path, monkeypatch):
    decision = TransferValidator().validate(envelope(), policy(), now=NOW)
    monkeypatch.setenv("AETHER_LAB_LEDGER_DIR", str(tmp_path))
    persist_transfer_decision(decision)
    database = tmp_path / "reverse-transfer-decisions.sqlite3"
    with sqlite3.connect(database) as connection:
        with pytest.raises(sqlite3.IntegrityError, match="append-only"):
            connection.execute("UPDATE transfer_events SET status='REJECTED' WHERE seq=1")
        with pytest.raises(sqlite3.IntegrityError, match="append-only"):
            connection.execute("DELETE FROM transfer_events WHERE seq=1")
