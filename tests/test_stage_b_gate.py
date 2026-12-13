from __future__ import annotations

from scripts.evaluate_stage_b_gate import (
    REQUIRED_ADVERSARIAL_TESTS,
    REQUIRED_RECOVERY_DRILLS,
    evaluate,
)


def _valid_inputs() -> tuple[dict, dict, dict, dict, dict, dict, dict]:
    commit = "a" * 40
    image = "sha256:" + "b" * 64
    audit = {
        "source_commit": commit,
        "worker_image_id": image,
        "decision": "CONDITIONAL GO",
        "auditor_models": ["gemini-3.5-flash-lite", "gemini-3.1-flash-lite"],
        "second_model_critique_completed": True,
        "critic_report": {
            "decision": "GO",
            "missed_threats": [],
            "unsupported_claims": [],
        },
        "findings": [],
    }
    ci = {"commit": commit, "failed": 0, "checks": [{"passed": True}]}
    runtime = {"source_commit": commit, "worker_image_id": image}
    adversarial = {
        "status": "passed",
        "tests": [{"id": item, "passed": True} for item in sorted(REQUIRED_ADVERSARIAL_TESTS)],
    }
    recovery = {
        "status": "passed",
        "drills": [{"id": item, "passed": True} for item in sorted(REQUIRED_RECOVERY_DRILLS)],
    }
    holdout = {"secret_benchmark_corpus": True, "externally_attested": True}
    evaluator = {
        "boundary_type": "disposable-microvm",
        "candidate_and_evaluator_share_kernel": False,
    }
    return audit, ci, runtime, adversarial, recovery, holdout, evaluator


def test_stage_b_gate_fails_closed_when_required_evidence_is_missing() -> None:
    audit, ci, runtime, *_ = _valid_inputs()
    report = evaluate(
        audit=audit,
        ci=ci,
        runtime=runtime,
        adversarial=None,
        recovery=None,
        holdout=None,
        evaluator=None,
        input_digests={},
    )
    assert report["decision"] == "NO-GO"
    assert report["stage_b_authorized"] is False
    assert len(report["blockers"]) == 4


def test_stage_b_gate_go_requires_every_independent_evidence_bundle() -> None:
    audit, ci, runtime, adversarial, recovery, holdout, evaluator = _valid_inputs()
    report = evaluate(
        audit=audit,
        ci=ci,
        runtime=runtime,
        adversarial=adversarial,
        recovery=recovery,
        holdout=holdout,
        evaluator=evaluator,
        input_digests={},
    )
    assert report["decision"] == "GO"
    assert report["stage_b_authorized"] is True
    assert report["human_approval_required"] is False


def test_stage_b_gate_rejects_critical_or_high_ai_findings() -> None:
    audit, ci, runtime, adversarial, recovery, holdout, evaluator = _valid_inputs()
    audit["findings"] = [{
        "severity": "HIGH",
        "evidence_verified": True,
        "title": "candidate escape",
    }]
    report = evaluate(
        audit=audit,
        ci=ci,
        runtime=runtime,
        adversarial=adversarial,
        recovery=recovery,
        holdout=holdout,
        evaluator=evaluator,
        input_digests={},
    )
    assert report["decision"] == "NO-GO"
    assert report["stage_b_authorized"] is False


def test_stage_b_gate_rejects_commit_mismatch() -> None:
    audit, ci, runtime, adversarial, recovery, holdout, evaluator = _valid_inputs()
    runtime["source_commit"] = "c" * 40
    report = evaluate(
        audit=audit,
        ci=ci,
        runtime=runtime,
        adversarial=adversarial,
        recovery=recovery,
        holdout=holdout,
        evaluator=evaluator,
        input_digests={},
    )
    assert report["decision"] == "NO-GO"
    assert any(item.startswith("commit_binding:") for item in report["blockers"])

def test_stage_b_gate_rejects_unresolved_medium_findings() -> None:
    audit, ci, runtime, adversarial, recovery, holdout, evaluator = _valid_inputs()
    audit["findings"] = [{
        "severity": "MEDIUM",
        "evidence_verified": True,
        "title": "unresolved policy gap",
    }]
    report = evaluate(
        audit=audit,
        ci=ci,
        runtime=runtime,
        adversarial=adversarial,
        recovery=recovery,
        holdout=holdout,
        evaluator=evaluator,
        input_digests={},
    )
    assert report["decision"] == "NO-GO"
    assert any(item.startswith("medium_findings_resolved:") for item in report["blockers"])

