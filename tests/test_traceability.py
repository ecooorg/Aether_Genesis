from __future__ import annotations

from dataclasses import replace
from datetime import UTC, datetime

import pytest

from aether_genesis.evidence import EvidenceLedger
from aether_genesis.traceability import (
    RequirementEvidence,
    TraceabilityError,
    TraceabilityValidator,
    persist_traceability_decision,
    stale_evidence,
)

NOW = datetime(2026, 12, 22, 12, tzinfo=UTC)
COMMIT = "a" * 40
SHA = "b" * 64


def evidence(**changes):
    values = {
        "requirement_id": "SIS-003",
        "component_id": "model-router",
        "repository": "ecooorg/Aether_Genesis",
        "commit_sha": COMMIT,
        "source_path": "src/aether_genesis/model_orchestration.py",
        "source_sha256": SHA,
        "artifact_sha256": "c" * 64,
        "test_ids": ("test_router_selects_best_profile",),
        "ci_run_id": "51143033493",
        "ci_sha": COMMIT,
        "ci_conclusion": "success",
        "model_id": "qualified-model@rev",
        "role_id": "engineer",
        "occurred_at": NOW,
        "result": "passed",
        "provenance_sha256": "d" * 64,
        "independent_validator": "independent-critic@rev",
        "independent_validation_sha256": "e" * 64,
        "independent_validation_result": "passed",
        "evidence_refs": ("actions://run/51143033493",),
    }
    values.update(changes)
    return RequirementEvidence(**values)


def test_done_requires_implementation_tests_exact_sha_ci_and_independent_evidence() -> None:
    decision = TraceabilityValidator().evaluate(evidence(), now=NOW)
    assert decision.status == "DONE"
    assert decision.exact_sha_verified is True
    assert len(decision.evidence_digest) == 64
    assert len(decision.decision_digest) == 64


@pytest.mark.parametrize(
    ("change", "status", "reason"),
    [
        ({"test_ids": ()}, "INCOMPLETE", "missing_test_ids"),
        ({"ci_run_id": ""}, "INCOMPLETE", "missing_ci_run_id"),
        ({"ci_conclusion": "failure"}, "BLOCKED", "ci_not_successful"),
        ({"ci_sha": "f" * 40}, "BLOCKED", "ci_sha_mismatch"),
        ({"result": "failed"}, "BLOCKED", "implementation_or_test_result_not_passed"),
        (
            {"independent_validator": "qualified-model@rev"},
            "BLOCKED",
            "independent_validator_matches_model",
        ),
        ({"source_path": "../outside.py"}, "BLOCKED", "unsafe_source_path"),
        (
            {"independent_validation_result": "pending"},
            "BLOCKED",
            "independent_validation_not_passed",
        ),
    ],
)
def test_incomplete_or_invalid_evidence_never_becomes_done(change, status, reason) -> None:
    decision = TraceabilityValidator().evaluate(evidence(**change), now=NOW)
    assert decision.status == status
    assert reason in decision.reasons


def test_stale_evidence_is_detected_against_current_repository_sha() -> None:
    records = (evidence(), evidence(requirement_id="SIS-004", commit_sha="f" * 40))
    stale = stale_evidence(records, {"ecooorg/Aether_Genesis": COMMIT})
    assert stale == ("SIS-004",)


def test_traceability_decision_is_persisted_in_append_only_evidence_ledger(tmp_path) -> None:
    item = evidence()
    decision = TraceabilityValidator().evaluate(item, now=NOW)
    ledger = EvidenceLedger(tmp_path / "traceability.sqlite3")
    event = persist_traceability_decision(ledger, item, decision)
    assert event["seq"] == 1
    assert ledger.verify() == []
    assert ledger.events()[0]["event_type"] == "requirement.traceability_decided"


def test_cannot_persist_a_decision_for_another_requirement(tmp_path) -> None:
    item = evidence()
    decision = TraceabilityValidator().evaluate(item, now=NOW)
    ledger = EvidenceLedger(tmp_path / "traceability.sqlite3")
    with pytest.raises(TraceabilityError, match="identity mismatch"):
        persist_traceability_decision(ledger, replace(item, requirement_id="SIS-999"), decision)
