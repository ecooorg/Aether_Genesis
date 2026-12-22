from __future__ import annotations

import hashlib
import json
from dataclasses import replace
from datetime import UTC, datetime

from aether_genesis.evidence import EvidenceLedger
from aether_genesis.transfer_validation import (
    TransferEnvelope,
    TransferPolicy,
    TransferValidator,
    persist_transfer_decision,
)

NOW = datetime(2026, 12, 22, 12, tzinfo=UTC)
SHA = "a" * 64
ENV = "b" * 64
EVALUATOR = "c" * 64
ROLLBACK = "d" * 64
ARTIFACT = json.dumps(
    {"files": [{"path": "src/package/module.py", "content": "value = 1"}]},
    sort_keys=True,
    separators=(",", ":"),
)


def envelope(**changes: object) -> TransferEnvelope:
    values: dict[str, object] = {
        "transfer_id": "transfer-1",
        "sender_repo": "ecooorg/Aether_Reverse",
        "receiver_repo": "ecooorg/Aether_Genesis",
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
        "created_at": NOW,
    }
    values.update(changes)
    return TransferEnvelope(**values)  # type: ignore[arg-type]


def policy(**changes: object) -> TransferPolicy:
    values: dict[str, object] = {
        "receiver_repo": "ecooorg/Aether_Genesis",
        "expected_baseline_sha": SHA,
        "environment_sha256": ENV,
        "accepted_schemas": ("patch-manifest@1",),
        "allowed_dependencies": ("stdlib",),
        "allowed_source_repos": ("ecooorg/Aether_Reverse",),
    }
    values.update(changes)
    return TransferPolicy(**values)  # type: ignore[arg-type]


def test_accepts_complete_receiver_validated_transfer() -> None:
    decision = TransferValidator().validate(envelope(), policy(), now=NOW)
    assert decision.status == "ACCEPTED"
    assert decision.rollback_required is False
    assert len(decision.decision_sha256) == 64


def test_rejects_corrupt_digest_stale_baseline_and_source_substitution() -> None:
    validator = TransferValidator()
    corrupt = validator.validate(envelope(artifact_sha256="f" * 64), policy(), now=NOW)
    stale = validator.validate(envelope(target_baseline_sha="e" * 40), policy(), now=NOW)
    substituted = validator.validate(envelope(sender_repo="attacker/repo"), policy(), now=NOW)
    assert "artifact_digest_mismatch" in corrupt.reasons
    assert "stale_target_baseline" in stale.reasons
    assert "sender_not_allowlisted" in substituted.reasons
    assert all(item.rollback_required for item in (corrupt, stale, substituted))


def test_rejects_schema_dependency_and_failed_evaluator() -> None:
    validator = TransferValidator()
    decision = validator.validate(
        envelope(
            artifact_schema="patch-manifest@99",
            dependencies=("unknown-package",),
            test_verdict="inconclusive",
        ),
        policy(),
        now=NOW,
    )
    assert decision.status == "REJECTED"
    assert {"incompatible_schema", "dependency_not_allowlisted", "tests_not_passed"} <= set(
        decision.reasons
    )


def test_rejects_path_traversal_protected_workflow_and_self_reported_improvement() -> None:
    validator = TransferValidator()
    for path in ("../outside.py", "/etc/passwd", ".github/workflows/evil.yml"):
        payload = json.dumps({"files": [{"path": path, "content": "x"}]})
        decision = validator.validate(
            envelope(
                artifact_json=payload,
                artifact_sha256=hashlib.sha256(payload.encode()).hexdigest(),
            ),
            policy(),
            now=NOW,
        )
        assert "unsafe_or_invalid_path" in decision.reasons
    claim = json.dumps(
        {"files": [{"path": "src/module.py", "content": "x"}],
         "claims_verified_improvement": True}
    )
    decision = validator.validate(
        envelope(
            artifact_json=claim,
            artifact_sha256=hashlib.sha256(claim.encode()).hexdigest(),
        ),
        policy(),
        now=NOW,
    )
    assert "untrusted_improvement_claim" in decision.reasons


def test_requires_independent_evaluator_rollback_and_evidence() -> None:
    decision = TransferValidator().validate(
        envelope(
            evaluator_id="ecooorg/Aether_Reverse",
            rollback_snapshot_sha256="missing",
            evidence_refs=(),
        ),
        policy(),
        now=NOW,
    )
    assert decision.status == "REJECTED"
    assert "evaluator_not_independent" in decision.reasons
    assert "rollback_snapshot_missing_or_invalid" in decision.reasons
    assert "evidence_references_missing" in decision.reasons


def test_transfer_decision_is_persisted_in_append_only_ledger(tmp_path) -> None:
    item = envelope()
    decision = TransferValidator().validate(item, policy(), now=NOW)
    ledger = EvidenceLedger(tmp_path / "transfers.sqlite3")
    record = persist_transfer_decision(ledger, item, decision)
    assert record["seq"] == 1
    assert ledger.verify() == []
    assert ledger.events()[0]["event_type"] == "transfer.validation_decided"
