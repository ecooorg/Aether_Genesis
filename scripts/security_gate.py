"""Deterministic repository security policy gate.

This is an automated policy check, not an independent AI model security audit.
It intentionally checks only repository-visible controls and never executes
candidate code.
"""
from __future__ import annotations

import argparse
import json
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

    checks: list[Check] = []

    def require(check_id: str, text: str, fragments: Sequence[str]) -> None:
        missing = _contains(text, fragments)
        checks.append(Check(
            check_id, not missing,
            "required controls present" if not missing else "missing: " + ", ".join(missing),
        ))

    def forbid(check_id: str, text: str, fragments: Sequence[str]) -> None:
        found = [fragment for fragment in fragments if fragment in text]
        checks.append(Check(
            check_id, not found,
            "forbidden controls absent" if not found else "forbidden: " + ", ".join(found),
        ))

    require("ci-least-privilege", ci, (
        "permissions:", "contents: read", "ruff check .", "mypy", "pytest"
    ))
    require("rootless-checkout-no-token", rootless, (
        "permissions:", "contents: read", "persist-credentials: false"
    ))
    require("signed-ci-security-report", ci, (
        "attestations: write", "id-token: write", "artifact-metadata: write",
        "actions/attest@1e69f48acb82d1966a394da916b4c1698aa569d6",
        "gh attestation verify", "attest-security-review",
    ))
    require("signed-stage-a-ledger-evidence", development, (
        "scripts/build_stage_a_evidence_manifest.py", "attest-stage-a-evidence",
        "attestations: write", "id-token: write", "artifact-metadata: write",
        "actions/attest@1e69f48acb82d1966a394da916b4c1698aa569d6",
        "gh attestation verify",
    ))
    require("signed-rootless-runtime-evidence", rootless, (
        "attestations: write", "id-token: write", "artifact-metadata: write",
        "actions/attest@1e69f48acb82d1966a394da916b4c1698aa569d6",
        "build_runtime_evidence_manifest.py", "gh attestation verify",
    ))
    require("rootless-runtime-policy", sandbox, (
        '"--pull=never"', '"--network=none"', '"--read-only"',
        '"--cap-drop=ALL"', '"--security-opt=no-new-privileges:true"',
        '"--pids-limit"', '"--memory"', '"--memory-swap"',
        '"--tmpfs"', '"--log-opt"', '"--user"',
    ))
    forbid("no-privileged-or-host-access", sandbox, (
        '"--privileged"', '"--network=host"', '"--volume"', '"--mount"',
        '"/var/run/docker.sock"',
    ))
    require("cleanup-fail-closed", sandbox, (
        "def _remove_container_and_verify", "WorkerCleanupError",
        "def evaluate(", "candidate_runner.run(", "[case.input_value]",
    ))
    require("isolated-evaluator-container", sandbox, (
        "_EVALUATOR_SOURCE", "worker_uid=65533", "worker_uid != 65532", "evaluator_runner.run(",
    ))
    require("ephemeral-differential-holdout", holdout, (
        "secrets.randbits(128)", "parent_runner.config.enabled",
        "protected=True", "self.artifacts.put(",
    ))
    require("durable-crash-recovery", evidence + artifacts + recovery_tests + evidence_tests, (
        "PRAGMA synchronous = FULL", "_fsync_directory(target.parent)",
        "os._exit(86)", "max_page_count", "wal_checkpoint(TRUNCATE)", "shutil.copytree",
    ))
    require("protected-feedback-redaction", evolution, (
        "protected suite case-level failures withheld", "stop_lane(",
    ))
    require("execution-default-off", sandbox, ("enabled: bool = False",))
    forbid("no-model-secrets-in-worker-adapter", sandbox, (
        "GEMINI_API_KEY", "OPENAI_API_KEY", "GITHUB_TOKEN", "secrets.",
    ))
    require("model-proposals-not-executed", gemini, (
        "persist-credentials: false", "contents: read",
    ))
    forbid("no-privileged-pull-request-workflow", "\n".join(
        path.read_text(encoding="utf-8")
        for path in sorted((root / ".github/workflows").glob("*.yml"))
    ), ("pull_request_target:", "permissions: write-all"))
    require("explicit-stage-b-boundary", agents + safety, (
        "independent launch review", "explicitly authorizes",
        "Candidate execution is disabled by default",
    ))

    try:
        commit = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=root, check=True,
            capture_output=True, text=True, timeout=5,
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
