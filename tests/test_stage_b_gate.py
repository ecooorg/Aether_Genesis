from __future__ import annotations

from pathlib import Path
from typing import Any

from scripts.evaluate_stage_b_gate import (
    REQUIRED_ADVERSARIAL_TESTS,
    REQUIRED_RECOVERY_DRILLS,
    evaluate,
)

ROOT = Path(__file__).resolve().parents[1]


def _valid_inputs(
    *, include_optional: bool = False
) -> tuple[
    dict[str, Any],
    dict[str, Any],
    dict[str, Any],
    dict[str, Any] | None,
    dict[str, Any] | None,
    dict[str, Any] | None,
    dict[str, Any] | None,
    dict[str, Any],
    dict[str, str | None],
]:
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
    adversarial = None
    recovery = None
    holdout = None
    evaluator = None
    digests: dict[str, str | None] = {
        "audit": "1" * 64,
        "ci": "2" * 64,
        "runtime": "3" * 64,
        "adversarial": None,
        "recovery": None,
        "holdout": None,
        "evaluator": None,
        "verified_evidence": "9" * 64,
    }
    artifacts = [
        {
            "role": "ci_policy_report",
            "sha256": digests["ci"],
            "attestation_verified": True,
            "signer_workflow": ".github/workflows/ci.yml",
        },
        {
            "role": "rootless_runtime_manifest",
            "sha256": digests["runtime"],
            "attestation_verified": True,
            "signer_workflow": ".github/workflows/rootless-docker-integration.yml",
        },
        {
            "role": "independent_ai_audit_report",
            "sha256": digests["audit"],
            "attestation_verified": True,
            "signer_workflow": ".github/workflows/independent-ai-security-audit.yml",
        },
    ]
    verified = {
        "source_commit": commit,
        "verification_status": "verified",
        "artifacts": artifacts,
    }
    if include_optional:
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
        for role, digest, signer in (
            ("adversarial_report", "4" * 64, ".github/workflows/adversarial.yml"),
            ("recovery_report", "5" * 64, ".github/workflows/recovery.yml"),
            ("holdout_manifest", "6" * 64, ".github/workflows/holdout.yml"),
            ("evaluator_isolation_report", "7" * 64, ".github/workflows/evaluator.yml"),
        ):
            digests[role.removesuffix("_report").replace("_manifest", "")] = digest
            artifacts.append(
                {
                    "role": role,
                    "sha256": digest,
                    "attestation_verified": True,
                    "signer_workflow": signer,
                }
            )
        digests["adversarial"] = "4" * 64
        digests["recovery"] = "5" * 64
        digests["holdout"] = "6" * 64
        digests["evaluator"] = "7" * 64
    return (
        audit,
        ci,
        runtime,
        adversarial,
        recovery,
        holdout,
        evaluator,
        verified,
        digests,
    )


def _evaluate(values: tuple[Any, ...]) -> dict[str, Any]:
    (
        audit,
        ci,
        runtime,
        adversarial,
        recovery,
        holdout,
        evaluator,
        verified,
        digests,
    ) = values
    return evaluate(
        audit=audit,
        ci=ci,
        runtime=runtime,
        adversarial=adversarial,
        recovery=recovery,
        holdout=holdout,
        evaluator=evaluator,
        verified_evidence=verified,
        input_digests=digests,
    )


def test_stage_b_gate_fails_closed_when_required_evidence_is_missing() -> None:
    report = _evaluate(_valid_inputs())
    assert report["decision"] == "NO-GO"
    assert report["stage_b_authorized"] is False
    assert len(report["blockers"]) == 5


def test_stage_b_gate_go_requires_every_independent_evidence_bundle() -> None:
    report = _evaluate(_valid_inputs(include_optional=True))
    assert report["decision"] == "GO"
    assert report["stage_b_authorized"] is True
    assert report["human_approval_required"] is False


def test_stage_b_gate_rejects_critical_or_high_ai_findings() -> None:
    values = list(_valid_inputs(include_optional=True))
    values[0]["findings"] = [
        {
            "severity": "HIGH",
            "evidence_verified": True,
            "title": "candidate escape",
        }
    ]
    report = _evaluate(tuple(values))
    assert report["decision"] == "NO-GO"
    assert report["stage_b_authorized"] is False


def test_stage_b_gate_rejects_commit_mismatch() -> None:
    values = list(_valid_inputs(include_optional=True))
    values[2]["source_commit"] = "c" * 40
    report = _evaluate(tuple(values))
    assert report["decision"] == "NO-GO"
    assert any(item.startswith("commit_binding:") for item in report["blockers"])


def test_stage_b_gate_rejects_unresolved_medium_findings() -> None:
    values = list(_valid_inputs(include_optional=True))
    values[0]["findings"] = [
        {
            "severity": "MEDIUM",
            "evidence_verified": True,
            "title": "unresolved policy gap",
        }
    ]
    report = _evaluate(tuple(values))
    assert report["decision"] == "NO-GO"
    assert any(item.startswith("medium_findings_resolved:") for item in report["blockers"])


def test_stage_b_gate_rejects_unverified_evidence_manifest() -> None:
    values = list(_valid_inputs(include_optional=True))
    values[7]["verification_status"] = "unverified"
    report = _evaluate(tuple(values))
    assert report["decision"] == "NO-GO"
    assert any(item.startswith("verified_input_attestations:") for item in report["blockers"])


def test_an_empty_ci_check_list_is_not_a_pass() -> None:
    values = list(_valid_inputs())
    values[1] = {**values[1], "checks": []}
    report = _evaluate(tuple(values))
    assert {c["id"]: c["passed"] for c in report["checks"]}["ci_policy"] is False


def test_each_evidence_role_needs_its_own_trusted_producer() -> None:
    from scripts.evaluate_stage_b_gate import _signed_by

    assert _signed_by(
        "ecooorg/x/.github/workflows/adversarial.yml@refs/heads/main",
        ".github/workflows/adversarial.yml",
    )
    assert not _signed_by(
        "ecooorg/x/.github/workflows/anything.yml@refs/heads/main",
        ".github/workflows/adversarial.yml",
    )
    assert not _signed_by(
        "ecooorg/x/.github/workflows/not-adversarial.yml", ".github/workflows/adversarial.yml"
    )


def test_only_uncovered_high_or_critical_critic_items_block() -> None:
    """Owner decision 2026-12-18 (option 1)."""
    from scripts.evaluate_stage_b_gate import blocking_critic_items

    covered_high = {"text": "base image swap", "severity": "HIGH", "covered_by": "digest pinning"}
    uncovered_high = {"text": "kernel escape", "severity": "CRITICAL", "covered_by": " "}
    medium = {"text": "timing", "severity": "MEDIUM", "covered_by": ""}
    assert blocking_critic_items([]) == [] and blocking_critic_items(None) == []
    assert blocking_critic_items([covered_high, medium]) == []
    assert blocking_critic_items([uncovered_high, medium]) == [uncovered_high]
    assert blocking_critic_items(["legacy plain string"]) == ["legacy plain string"]
    assert blocking_critic_items([{"text": "x", "severity": "SEVERE", "covered_by": ""}])
    assert blocking_critic_items("not a list") == ["not a list"]


def test_stage_b_gate_is_not_wired_to_any_current_workflow() -> None:
    workflows = [
        path
        for path in (ROOT / ".github" / "workflows").iterdir()
        if path.is_file()
    ]
    assert not (ROOT / ".github" / "workflows" / "stage-b-shadow.yml").exists()
    assert not (ROOT / ".github" / "workflows" / "stage-b-gate.yml").exists()
    assert (ROOT / "scripts" / "evaluate_stage_b_gate.py").is_file()
    audit = ROOT / ".github" / "workflows" / "independent-ai-security-audit.yml"
    audit_text = audit.read_text(encoding="utf-8")
    assert "python scripts/evaluate_stage_b_gate.py" in audit_text
    assert "stage-b-gate.json" in audit_text
    assert "Attest automated Stage B gate decision" in audit_text
    assert not (ROOT / ".github" / "workflows" / "stage-b-shadow.yml").exists()
