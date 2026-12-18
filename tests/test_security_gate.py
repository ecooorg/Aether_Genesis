from __future__ import annotations

from pathlib import Path

from scripts.security_gate import evaluate_repository


def _write(root: Path, relative: str, content: str) -> None:
    target = root / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def _minimal_repository(root: Path) -> None:
    _write(
        root,
        "src/aether_genesis/sandbox.py",
        """
enabled: bool = False
class WorkerCleanupError(RuntimeError): pass
def _remove_container_and_verify(): pass
def evaluate(): pass
_EVALUATOR_SOURCE = b"trusted"
worker_uid=65533
worker_uid != 65532
candidate_child = r'''
subprocess.run(
SAFE_BUILTINS
ALLOWED_NODES
candidate child rejected or failed
observed_security_options
_inspect_pinned_image
limits_are_requested_not_runtime_verified
def evaluator_runner_run(): evaluator_runner.run(
candidate_runner.run(\n    source, [case.input_value], seed=request.seed\n)
"--pull=never" "--network=none" "--read-only"
"--cap-drop=ALL" "--security-opt=no-new-privileges:true"
"--pids-limit" "--memory" "--memory-swap" "--tmpfs" "--log-opt" "--user"
""",
    )
    _write(
        root,
        "src/aether_genesis/evolution.py",
        """
protected suite case-level failures withheld
stop_lane(
""",
    )
    _write(
        root,
        "src/aether_genesis/holdout.py",
        """
secrets.randbits(128)
parent_runner.config.enabled
protected=True
self.artifacts.put(
_parent_numeric_constants
_boundary_candidates
""",
    )
    _write(
        root,
        "src/aether_genesis/evidence.py",
        "PRAGMA synchronous = FULL hmac.new AETHER_REQUIRE_SIGNED_CHECKPOINTS "
        "checkpoint signature mismatch",
    )
    _write(root, "src/aether_genesis/artifacts.py", "_fsync_directory(target.parent)")
    _write(
        root,
        "tests/test_recovery_drills.py",
        "os._exit(86) wal_checkpoint(TRUNCATE) shutil.copytree",
    )
    _write(root, "tests/test_evidence.py", "max_page_count")
    _write(
        root,
        ".github/workflows/ci.yml",
        """
permissions:
  contents: read
ruff check .
mypy
pytest
attestations: write
id-token: write
artifact-metadata: write
actions/attest@1e69f48acb82d1966a394da916b4c1698aa569d6
gh attestation verify
attest-security-review
""",
    )
    _write(
        root,
        ".github/workflows/rootless-docker-integration.yml",
        """
permissions:
  contents: read
persist-credentials: false
python@sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
EXPECTED_DOCKER_KEY_FINGERPRINT
uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262
attestations: write
id-token: write
artifact-metadata: write
actions/attest@1e69f48acb82d1966a394da916b4c1698aa569d6
build_runtime_evidence_manifest.py
gh attestation verify
""",
    )
    _write(
        root,
        ".github/workflows/development-evolution.yml",
        """
scripts/build_stage_a_evidence_manifest.py
attest-stage-a-evidence
attestations: write
id-token: write
artifact-metadata: write
actions/attest@1e69f48acb82d1966a394da916b4c1698aa569d6
gh attestation verify
uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262
""",
    )
    _write(
        root,
        ".github/workflows/gemini-research.yml",
        """
permissions:
  contents: read
persist-credentials: false
""",
    )
    _write(
        root,
        ".github/workflows/gemini-research.yml",
        """
permissions:
  contents: read
persist-credentials: false
attest-proposal-evidence
history.json
actions/attest@1e69f48acb82d1966a394da916b4c1698aa569d6
subject-path:
LEDGER
uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262
""",
    )
    _write(
        root,
        ".github/workflows/gemini-proposal-review.yml",
        """
workflow_run:
INDEPENDENT_REVIEW_MODEL_CASCADE
ai-model:
reviewer_reference
gh attestation verify
uses: actions/download-artifact@d3f86a106a0bac45b974a628896c90dbdf5c8093
""",
    )
    _write(
        root,
        "scripts/review_gemini_proposal.py",
        """
ai-model:
reviewer_reference
""",
    )
    _write(
        root,
        "scripts/validate_gemini_candidate.py",
        """
_ALLOWED_NODES
_ALLOWED_CALLS
only_allowlisted_ast_nodes
""",
    )
    _write(
        root,
        ".github/workflows/version-cycle.yml",
        """
needs: verify
contents: write
ruff check .
mypy
pytest
ref: ${{ github.sha }}
Release script changed files outside the version allowlist
test "$(git rev-parse HEAD^)" = "$GITHUB_SHA"
uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065
""",
    )
    _write(
        root,
        "sandbox/Dockerfile",
        "ARG PYTHON_BASE_IMAGE=docker.io/library/python@sha256:" + "a" * 64,
    )
    _write(
        root,
        "scripts/evaluate_stage_b_gate.py",
        """
REQUIRED_ADVERSARIAL_TESTS
REQUIRED_RECOVERY_DRILLS
verified_evidence
attestation_verified
secret_benchmark_corpus
candidate_and_evaluator_share_kernel
human_approval_required
stage_b_authorized
""",
    )
    _write(
        root,
        "scripts/run_independent_ai_security_audit.py",
        """
INDEPENDENT_SECURITY_AUDITOR_MODEL
second_model_critique_completed
provider_independence
stage_b_authorized
""",
    )
    _write(
        root,
        ".github/workflows/independent-ai-security-audit.yml",
        """
workflow_run:
INDEPENDENT_SECURITY_AUDITOR_MODEL
verified-evidence-manifest.json
gh attestation verify
uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262
uses: actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065
uses: actions/download-artifact@d3f86a106a0bac45b974a628896c90dbdf5c8093
uses: actions/attest@1e69f48acb82d1966a394da916b4c1698aa569d6
uses: actions/upload-artifact@ea165f8d65b6e75b540449e92b4886f43607fa02
""",
    )
    _write(
        root,
        "AGENTS.md",
        "independent AI security audit second-model critique automated launch gate",
    )
    _write(root, "docs/SAFETY_AND_GOVERNANCE.md", "Candidate execution is disabled by default")


def test_security_gate_passes_minimal_hardened_fixture(tmp_path: Path) -> None:
    _minimal_repository(tmp_path)
    report = evaluate_repository(tmp_path)
    assert report["failed"] == 0, [item for item in report["checks"] if not item["passed"]]
    assert report["is_independent_ai_model_review"] is False
    assert report["candidate_code_executed"] is False


def test_security_gate_fails_closed_on_host_network_and_secret_injection(
    tmp_path: Path,
) -> None:
    _minimal_repository(tmp_path)
    sandbox_path = tmp_path / "src/aether_genesis/sandbox.py"
    sandbox_path.write_text(
        sandbox_path.read_text(encoding="utf-8") + '\n"--network=host" "GEMINI_API_KEY"\n',
        encoding="utf-8",
    )
    report = evaluate_repository(tmp_path)
    failed = {item["check_id"] for item in report["checks"] if not item["passed"]}
    assert "no-privileged-or-host-access" in failed
    assert "no-model-secrets-in-worker-adapter" in failed


def test_security_gate_rejects_privileged_workflow_triggers(tmp_path: Path) -> None:
    _minimal_repository(tmp_path)
    _write(
        tmp_path,
        ".github/workflows/untrusted.yml",
        """
on:
  pull_request_target:
permissions: write-all
""",
    )
    report = evaluate_repository(tmp_path)
    failed = {item["check_id"] for item in report["checks"] if not item["passed"]}
    assert "no-privileged-pull-request-workflow" in failed
