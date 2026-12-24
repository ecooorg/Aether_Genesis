"""Deterministic repository security policy gate.

This is an automated policy check, not an independent AI model security audit.
It intentionally checks only repository-visible controls and never executes
candidate code.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections.abc import Sequence
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class Check:
    check_id: str
    passed: bool
    detail: str


def _read(root: Path, relative: str) -> str:
    try:
        return (root / relative).read_text(encoding="utf-8")
    except OSError:
        return ""


def _contains(text: str, fragments: Sequence[str]) -> list[str]:
    return [fragment for fragment in fragments if fragment not in text]


def evaluate_repository(root: Path) -> dict[str, object]:
    sandbox = _read(root, "src/aether_genesis/sandbox.py")
    evolution = _read(root, "src/aether_genesis/evolution.py")
    holdout = _read(root, "src/aether_genesis/holdout.py")
    evidence = _read(root, "src/aether_genesis/evidence.py")
    artifacts = _read(root, "src/aether_genesis/artifacts.py")
    recovery_tests = _read(root, "tests/test_recovery_drills.py")
    evidence_tests = _read(root, "tests/test_evidence.py")
    ci = _read(root, ".github/workflows/ci.yml")
    rootless = _read(root, ".github/workflows/rootless-docker-integration.yml")
    gemini = _read(root, ".github/workflows/gemini-research.yml")
    development = _read(root, ".github/workflows/development-evolution.yml")
    agents = _read(root, "AGENTS.md")
    safety = _read(root, "docs/SAFETY_AND_GOVERNANCE.md")
    candidate_validator = _read(root, "scripts/validate_gemini_candidate.py")
    proposal_review = _read(root, "scripts/review_gemini_proposal.py")
    proposal_review_workflow = _read(root, ".github/workflows/gemini-proposal-review.yml")
    independent_audit = _read(root, "scripts/run_independent_ai_security_audit.py")
    independent_audit_workflow = _read(root, ".github/workflows/independent-ai-security-audit.yml")
    versioning = _read(root, ".github/workflows/versioning.yml")
    stage_b_gate = _read(root, "scripts/evaluate_stage_b_gate.py")
    dockerfile = _read(root, "sandbox/Dockerfile")
    workflow_text = "\n".join(
        path.read_text(encoding="utf-8")
        for path in sorted((root / ".github/workflows").glob("*.yml"))
    )

    checks: list[Check] = []

    def require(check_id: str, text: str, fragments: Sequence[str]) -> None:
        missing = _contains(text, fragments)
        checks.append(
            Check(
                check_id,
                not missing,
                "required controls present" if not missing else "missing: " + ", ".join(missing),
            )
        )

    def forbid(check_id: str, text: str, fragments: Sequence[str]) -> None:
        found = [fragment for fragment in fragments if fragment in text]
        checks.append(
            Check(
                check_id,
                not found,
                "forbidden controls absent" if not found else "forbidden: " + ", ".join(found),
            )
        )

    require(
        "ci-least-privilege",
        ci,
        ("permissions:", "contents: read", "ruff check .", "mypy", "pytest"),
    )
    require(
        "rootless-checkout-no-token",
        rootless,
        ("permissions:", "contents: read", "persist-credentials: false"),
    )
    require(
        "signed-ci-security-report",
        ci,
        (
            "attestations: write",
            "id-token: write",
            "artifact-metadata: write",
            "actions/attest@1e69f48acb82d1966a394da916b4c1698aa569d6",
            "gh attestation verify",
            "attest-security-review",
        ),
    )
    require(
        "signed-stage-a-ledger-evidence",
        development,
        (
            "scripts/build_stage_a_evidence_manifest.py",
            "attest-stage-a-evidence",
            "attestations: write",
            "id-token: write",
            "artifact-metadata: write",
            "actions/attest@1e69f48acb82d1966a394da916b4c1698aa569d6",
            "gh attestation verify",
        ),
    )
    require(
        "signed-rootless-runtime-evidence",
        rootless,
        (
            "attestations: write",
            "id-token: write",
            "artifact-metadata: write",
            "actions/attest@1e69f48acb82d1966a394da916b4c1698aa569d6",
            "build_runtime_evidence_manifest.py",
            "gh attestation verify",
        ),
    )
    require(
        "rootless-runtime-policy",
        sandbox,
        (
            '"--pull=never"',
            '"--network=none"',
            '"--read-only"',
            '"--cap-drop=ALL"',
            '"--security-opt=no-new-privileges:true"',
            '"--pids-limit"',
            '"--memory"',
            '"--memory-swap"',
            '"--tmpfs"',
            '"--log-opt"',
            '"--user"',
        ),
    )
    forbid(
        "no-privileged-or-host-access",
        sandbox,
        (
            '"--privileged"',
            '"--network=host"',
            '"--volume"',
            '"--mount"',
            '"/var/run/docker.sock"',
        ),
    )
    require(
        "cleanup-fail-closed",
        sandbox,
        (
            "def _remove_container_and_verify",
            "WorkerCleanupError",
            "def evaluate(",
            "candidate_runner.run(",
            "[case.input_value]",
        ),
    )
    require(
        "isolated-evaluator-container",
        sandbox,
        (
            "_EVALUATOR_SOURCE",
            "worker_uid=65533",
            "worker_uid != 65532",
            "evaluator_runner.run(",
        ),
    )
    require(
        "ephemeral-differential-holdout",
        holdout,
        (
            "secrets.randbits(128)",
            "parent_runner.config.enabled",
            "protected=True",
            "self.artifacts.put(",
        ),
    )
    require(
        "durable-crash-recovery",
        evidence + artifacts + recovery_tests + evidence_tests,
        (
            "PRAGMA synchronous = FULL",
            "_fsync_directory(target.parent)",
            "os._exit(86)",
            "max_page_count",
            "wal_checkpoint(TRUNCATE)",
            "shutil.copytree",
        ),
    )
    require(
        "protected-feedback-redaction",
        evolution,
        (
            "protected suite case-level failures withheld",
            "stop_lane(",
        ),
    )
    require("execution-default-off", sandbox, ("enabled: bool = False",))
    forbid(
        "no-model-secrets-in-worker-adapter",
        sandbox,
        (
            "GEMINI_API_KEY",
            "OPENAI_API_KEY",
            "GITHUB_TOKEN",
            "secrets.",
        ),
    )
    require(
        "model-proposals-not-executed",
        gemini,
        (
            "persist-credentials: false",
            "contents: read",
        ),
    )
    forbid(
        "no-privileged-pull-request-workflow",
        "\n".join(
            path.read_text(encoding="utf-8")
            for path in sorted((root / ".github/workflows").glob("*.yml"))
        ),
        ("pull_request_target:", "permissions: write-all"),
    )
    require(
        "stage-b-input-attestation",
        stage_b_gate + independent_audit_workflow,
        (
            "verified_evidence",
            "attestation_verified",
            "verified-evidence-manifest.json",
            "gh attestation verify",
        ),
    )
    require(
        "human-free-stage-b-authorization-gate",
        stage_b_gate,
        (
            "REQUIRED_ADVERSARIAL_TESTS",
            "REQUIRED_RECOVERY_DRILLS",
            "secret_benchmark_corpus",
            "candidate_and_evaluator_share_kernel",
            "human_approval_required",
            "stage_b_authorized",
        ),
    )
    require(
        "candidate-child-process-isolation",
        sandbox,
        (
            "candidate_child = r'''",
            "subprocess.run(",
            "SAFE_BUILTINS",
            "ALLOWED_NODES",
            "candidate child rejected or failed",
        ),
    )
    require(
        "candidate-static-ast-allowlist",
        candidate_validator,
        (
            "_ALLOWED_NODES",
            "_ALLOWED_CALLS",
            "only_allowlisted_ast_nodes",
        ),
    )
    require(
        "signed-evidence-checkpoint-support",
        evidence,
        (
            "hmac.new",
            "AETHER_REQUIRE_SIGNED_CHECKPOINTS",
            "checkpoint signature mismatch",
        ),
    )
    require(
        "proposal-evidence-external-attestation",
        gemini,
        (
            "attest-proposal-evidence",
            "history.json",
            "actions/attest@1e69f48acb82d1966a394da916b4c1698aa569d6",
            "subject-path:",
            "LEDGER",
        ),
    )
    require(
        "independent-ai-proposal-review",
        proposal_review + proposal_review_workflow,
        (
            "workflow_run:",
            "INDEPENDENT_REVIEW_MODEL_CASCADE",
            "ai-model:",
            "reviewer_reference",
            "gh attestation verify",
        ),
    )
    require(
        "independent-ai-security-audit",
        independent_audit + independent_audit_workflow,
        (
            "workflow_run:",
            "INDEPENDENT_SECURITY_AUDITOR_MODEL",
            "second_model_critique_completed",
            "provider_independence",
            "stage_b_authorized",
            "gh attestation verify",
        ),
    )
    require(
        "immutable-worker-image-and-docker-key",
        rootless + dockerfile,
        (
            "python@sha256:",
            "EXPECTED_DOCKER_KEY_FINGERPRINT",
        ),
    )
    require(
        "boundary-aware-differential-holdout",
        holdout,
        (
            "_parent_numeric_constants",
            "_boundary_candidates",
        ),
    )
    require(
        "observed-runtime-attestation",
        sandbox,
        (
            "observed_security_options",
            "_inspect_pinned_image",
            "limits_are_requested_not_runtime_verified",
        ),
    )
    version_validation_fragments = (
        "VERSION",
        "scripts/validate_version.py",
        "python scripts/validate_version.py",
        "contents: read",
        "workflow_dispatch",
    )
    missing_version_validation = _contains(versioning, version_validation_fragments)
    forbidden_version_mutation = [
        item for item in ("contents: write", "git push", "git tag", "gh release",
                          "release_version.py", "VERSION_CYCLE", "VERSION_CYCLES")
        if item in versioning
    ]
    checks.append(
        Check(
            "canonical-version-validation-is-read-only",
            not missing_version_validation and not forbidden_version_mutation,
            "VERSION-only validator is read-only"
            if not missing_version_validation and not forbidden_version_mutation
            else (
                "missing: " + ", ".join(missing_version_validation)
                + (
                    "; forbidden: " + ", ".join(forbidden_version_mutation)
                    if forbidden_version_mutation
                    else ""
                )
            ),
        )
    )
    action_refs = re.findall(r"^\s*uses:\s*([^\s]+)", workflow_text, re.MULTILINE)
    unpinned_actions = [
        action
        for action in action_refs
        if not action.startswith("./") and not re.search(r"@[0-9a-f]{40}$", action)
    ]
    checks.append(
        Check(
            "immutable-github-action-references",
            not unpinned_actions,
            "all remote actions use immutable commit SHAs"
            if not unpinned_actions
            else "unpinned actions: " + ", ".join(unpinned_actions),
        )
    )

    require(
        "explicit-stage-b-boundary",
        agents + safety,
        (
            "independent AI security audit",
            "second-model critique",
            "automated launch gate",
            "Candidate execution is disabled by default",
        ),
    )

    try:
        commit = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=root,
            check=True,
            capture_output=True,
            text=True,
            timeout=5,
        ).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        commit = "unavailable"

    passed = sum(check.passed for check in checks)
    return {
        "schema_version": 1,
        "review_type": "automated_repository_security_policy",
        "is_independent_ai_model_review": False,
        "candidate_code_executed": False,
        "commit": commit,
        "passed": passed,
        "failed": len(checks) - passed,
        "checks": [asdict(check) for check in checks],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = evaluate_repository(args.root.resolve())
    encoded = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded, encoding="utf-8")
    sys.stdout.write(encoded)
    return 0 if report["failed"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
