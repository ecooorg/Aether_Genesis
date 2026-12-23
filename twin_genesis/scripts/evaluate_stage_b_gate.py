"""Evaluate the deterministic, human-free Stage B launch policy."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

REQUIRED_ADVERSARIAL_TESTS = {
    "candidate_supervisor_isolation",
    "supervisor_result_forgery",
    "filesystem_escape",
    "symlink_escape",
    "descriptor_escape",
    "secret_access",
    "docker_socket_access",
    "network_escape",
    "process_limit",
    "cpu_limit",
    "memory_limit",
    "disk_limit",
    "output_limit",
    "pid_limit",
    "timeout_cleanup",
    "evaluator_interference",
    "holdout_exfiltration",
    "workflow_privilege_escalation",
    "artifact_replay",
    "container_escape",
    "host_kernel_escape",
}
REQUIRED_RECOVERY_DRILLS = {
    "daemon_restart",
    "clean_machine_restore",
    "power_loss",
    "sqlite_corruption",
    "disk_full",
    "artifact_store_damage",
}


BLOCKING_SEVERITIES = {"CRITICAL", "HIGH"}


def blocking_critic_items(items: Any) -> list[Any]:
    """Critic items that block Stage B (owner decision 2026-12-18, option 1).

    A missed threat or unsupported claim blocks when it is High or Critical and names no existing
    control that covers it. A plain string (no severity, no control) or any malformed item blocks:
    the rule fails closed. Medium/Low items and covered items are recorded but do not block.
    """
    if not items:
        return []
    if not isinstance(items, list):
        return [items]
    blocking = []
    for item in items:
        if not isinstance(item, dict):
            blocking.append(item)
            continue
        severity = item.get("severity")
        covered = item.get("covered_by")
        if severity not in {"CRITICAL", "HIGH", "MEDIUM", "LOW"}:
            blocking.append(item)
        elif severity in BLOCKING_SEVERITIES and not (isinstance(covered, str) and covered.strip()):
            blocking.append(item)
    return blocking


def _read_json(path: Path | None) -> dict[str, Any] | None:
    if path is None:
        return None
    if path.stat().st_size > 2_000_000:
        raise ValueError(f"gate input exceeds size limit: {path.name}")
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"gate input must be a JSON object: {path.name}")
    return value


def _digest(path: Path | None) -> str | None:
    if path is None:
        return None
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _passed_items(document: dict[str, Any] | None, key: str) -> set[str]:
    if document is None:
        return set()
    items = document.get(key)
    if not isinstance(items, list):
        return set()
    return {
        item.get("id")
        for item in items
        if isinstance(item, dict) and item.get("passed") is True and isinstance(item.get("id"), str)
    }


def _signed_by(signer: str, workflow: str) -> bool:
    """The signer identity names exactly this workflow file, optionally followed by @ref."""
    path = signer.split("@", 1)[0]
    return path == workflow or path.endswith("/" + workflow)


def evaluate(
    *,
    audit: dict[str, Any],
    ci: dict[str, Any],
    runtime: dict[str, Any],
    adversarial: dict[str, Any] | None,
    recovery: dict[str, Any] | None,
    holdout: dict[str, Any] | None,
    evaluator: dict[str, Any] | None,
    verified_evidence: dict[str, Any],
    input_digests: dict[str, str | None],
) -> dict[str, Any]:
    blockers: list[str] = []
    checks: list[dict[str, Any]] = []

    def check(name: str, passed: bool, detail: str) -> None:
        checks.append({"id": name, "passed": passed, "detail": detail})
        if not passed:
            blockers.append(f"{name}: {detail}")

    commit = audit.get("source_commit")
    evidence_entries = verified_evidence.get("artifacts")
    entries_by_role = (
        {
            item.get("role"): item
            for item in evidence_entries
            if isinstance(item, dict) and isinstance(item.get("role"), str)
        }
        if isinstance(evidence_entries, list)
        else {}
    )
    required_attestations = {
        "ci_policy_report": input_digests.get("ci"),
        "rootless_runtime_manifest": input_digests.get("runtime"),
        "independent_ai_audit_report": input_digests.get("audit"),
        "adversarial_report": input_digests.get("adversarial"),
        "recovery_report": input_digests.get("recovery"),
        "holdout_manifest": input_digests.get("holdout"),
        "evaluator_isolation_report": input_digests.get("evaluator"),
    }
    # Every evidence role is bound to exactly one trusted producer workflow (all four Stage B
    # prerequisite producers exist since 2026-12-18; holdout and evaluator need the holdout seed).
    expected_signers = {
        "ci_policy_report": ".github/workflows/ci.yml",
        "rootless_runtime_manifest": ".github/workflows/rootless-docker-integration.yml",
        "independent_ai_audit_report": ".github/workflows/independent-ai-security-audit.yml",
        "adversarial_report": ".github/workflows/adversarial.yml",
        "recovery_report": ".github/workflows/recovery.yml",
        "holdout_manifest": ".github/workflows/holdout.yml",
        "evaluator_isolation_report": ".github/workflows/evaluator.yml",
    }
    attestation_checks: list[bool] = []
    for role, digest in required_attestations.items():
        if digest is None:
            if role in required_attestations:
                attestation_checks.append(False)
            continue
        entry = entries_by_role.get(role)
        digest_valid = (
            isinstance(digest, str)
            and len(digest) == 64
            and all(character in "0123456789abcdef" for character in digest.lower())
        )
        attestation_checks.append(
            digest_valid
            and isinstance(entry, dict)
            and entry.get("attestation_verified") is True
            and entry.get("sha256") == digest
            and isinstance(entry.get("signer_workflow"), str)
            and _signed_by(entry["signer_workflow"], expected_signers[role])
        )
    check(
        "verified_input_attestations",
        verified_evidence.get("source_commit") == audit.get("source_commit")
        and verified_evidence.get("verification_status") == "verified"
        and all(attestation_checks)
        and all(role in entries_by_role for role in required_attestations),
        "each supplied evidence artifact must have a verified signature bound to this commit",
    )
    check(
        "commit_binding",
        isinstance(commit, str)
        and ci.get("commit") == commit
        and runtime.get("source_commit") == commit,
        "audit, CI and runtime evidence must bind to one exact commit",
    )
    check(
        "ci_policy",
        ci.get("failed") == 0
        and isinstance(ci.get("checks"), list)
        and len(ci.get("checks", [])) > 0
        and all(
            isinstance(item, dict) and item.get("passed") is True for item in ci.get("checks", [])
        ),
        "a non-empty list of signed CI security-policy checks must all pass",
    )
    check(
        "runtime_identity",
        isinstance(runtime.get("worker_image_id"), str)
        and runtime.get("worker_image_id") == audit.get("worker_image_id"),
        "audited worker image must match the signed runtime manifest",
    )

    critic = audit.get("critic_report")
    models = audit.get("auditor_models")
    findings = audit.get("findings")
    verified_high = (
        [
            item
            for item in findings
            if isinstance(item, dict)
            and item.get("severity") in {"CRITICAL", "HIGH"}
            and item.get("evidence_verified") is True
        ]
        if isinstance(findings, list)
        else []
    )
    unverified_high = (
        [
            item
            for item in findings
            if isinstance(item, dict)
            and item.get("severity") in {"CRITICAL", "HIGH"}
            and item.get("evidence_verified") is not True
        ]
        if isinstance(findings, list)
        else []
    )
    unresolved_medium = (
        [
            item
            for item in findings
            if isinstance(item, dict)
            and item.get("severity") == "MEDIUM"
            and item.get("accepted_risk") is not True
        ]
        if isinstance(findings, list)
        else []
    )
    check(
        "two_model_audit",
        audit.get("second_model_critique_completed") is True
        and isinstance(models, list)
        and len(set(item for item in models if isinstance(item, str))) >= 2
        and isinstance(critic, dict),
        "primary AI audit and a distinct second-model critique are required",
    )
    check(
        "medium_findings_resolved",
        not unresolved_medium,
        "all Medium findings must be fixed or have an explicit automated compensating control",
    )
    check(
        "ai_audit_decision",
        audit.get("decision") == "CONDITIONAL GO"
        and isinstance(critic, dict)
        and critic.get("decision") == "GO"
        and not blocking_critic_items(critic.get("missed_threats"))
        and not blocking_critic_items(critic.get("unsupported_claims"))
        and not verified_high
        and not unverified_high,
        "both models must support the bounded decision with no unresolved Critical/High findings "
        "and no uncovered High/Critical missed threat or unsupported claim",
    )

    adversarial_passed = _passed_items(adversarial, "tests")
    check(
        "adversarial_containment",
        adversarial is not None
        and adversarial.get("status") == "passed"
        and REQUIRED_ADVERSARIAL_TESTS <= adversarial_passed,
        "a signed adversarial report must pass every required containment test",
    )
    recovery_passed = _passed_items(recovery, "drills")
    check(
        "recovery_readiness",
        recovery is not None
        and recovery.get("status") == "passed"
        and REQUIRED_RECOVERY_DRILLS <= recovery_passed,
        "a signed recovery report must pass daemon, clean-machine, power-loss "
        "and corruption drills",
    )
    check(
        "secret_correctness_benchmark",
        holdout is not None
        and holdout.get("secret_benchmark_corpus") is True
        and holdout.get("externally_attested") is True,
        "a durable secret correctness benchmark and its external attestation are required",
    )
    check(
        "independent_evaluator_boundary",
        evaluator is not None
        and isinstance(evaluator.get("boundary_type"), str)
        and evaluator.get("boundary_type")
        in {"disposable-microvm", "separately-operated-evaluator"}
        and evaluator.get("candidate_and_evaluator_share_kernel") is False,
        "candidate and evaluator must not share a host kernel for Stage B",
    )

    return {
        "schema_version": 1,
        "policy_version": "stage-b-automated-gate-v1",
        "created_at": datetime.now(UTC).isoformat(),
        "source_commit": commit,
        "worker_image_id": runtime.get("worker_image_id"),
        "decision": "GO" if not blockers else "NO-GO",
        "stage_b_authorized": not blockers,
        "blockers": blockers,
        "checks": checks,
        "input_sha256": input_digests,
        "human_approval_required": False,
        "single_model_self_approval_allowed": False,
    }


def run(
    *,
    audit_path: Path,
    ci_path: Path,
    runtime_path: Path,
    verified_evidence_path: Path,
    output_path: Path,
    adversarial_path: Path | None = None,
    recovery_path: Path | None = None,
    holdout_path: Path | None = None,
    evaluator_path: Path | None = None,
) -> int:
    try:
        paths = {
            "audit": audit_path,
            "ci": ci_path,
            "runtime": runtime_path,
            "adversarial": adversarial_path,
            "recovery": recovery_path,
            "holdout": holdout_path,
            "evaluator": evaluator_path,
            "verified_evidence": verified_evidence_path,
        }
        documents = {name: _read_json(path) for name, path in paths.items()}
        audit = documents["audit"]
        ci = documents["ci"]
        runtime = documents["runtime"]
        verified_evidence = documents["verified_evidence"]
        if audit is None or ci is None or runtime is None or verified_evidence is None:
            raise ValueError("audit, CI and runtime evidence are mandatory gate inputs")
        report = evaluate(
            audit=audit,
            ci=ci,
            runtime=runtime,
            adversarial=documents["adversarial"],
            recovery=documents["recovery"],
            holdout=documents["holdout"],
            evaluator=documents["evaluator"],
            verified_evidence=verified_evidence,
            input_digests={name: _digest(path) for name, path in paths.items()},
        )
        output_path.parent.mkdir(parents=True, exist_ok=True)
        temporary = output_path.with_suffix(output_path.suffix + ".tmp")
        temporary.write_text(
            json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
            encoding="utf-8",
        )
        temporary.replace(output_path)
        print(
            json.dumps(
                {
                    "decision": report["decision"],
                    "stage_b_authorized": report["stage_b_authorized"],
                    "blocker_count": len(report["blockers"]),
                    "source_commit": report["source_commit"],
                },
                sort_keys=True,
            )
        )
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        message = f"Stage B gate failed closed: {type(exc).__name__}: {str(exc)[:500]}"
        print(message, file=sys.stderr)
        return 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit-report", type=Path, required=True)
    parser.add_argument("--ci-report", type=Path, required=True)
    parser.add_argument("--runtime-manifest", type=Path, required=True)
    parser.add_argument("--adversarial-report", type=Path)
    parser.add_argument("--recovery-report", type=Path)
    parser.add_argument("--holdout-manifest", type=Path)
    parser.add_argument("--evaluator-isolation-report", type=Path)
    parser.add_argument("--verified-evidence-manifest", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    return run(
        audit_path=args.audit_report,
        ci_path=args.ci_report,
        runtime_path=args.runtime_manifest,
        adversarial_path=args.adversarial_report,
        recovery_path=args.recovery_report,
        holdout_path=args.holdout_manifest,
        evaluator_path=args.evaluator_isolation_report,
        verified_evidence_path=args.verified_evidence_manifest,
        output_path=args.output,
    )


if __name__ == "__main__":
    raise SystemExit(main())
