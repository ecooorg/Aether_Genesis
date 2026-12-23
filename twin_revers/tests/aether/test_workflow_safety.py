from repo_role import production_workflow_only
import json
import re

import yaml
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


@production_workflow_only
def test_push_runs_are_non_persistent_for_sleep_and_measurement():
    sleep = (ROOT / ".github/workflows/aether_sleep.yml").read_text(encoding="utf-8")
    measure = (ROOT / ".github/workflows/aether_measure.yml").read_text(encoding="utf-8")

    assert "github.event_name != 'push'" in sleep
    assert "github.event_name != 'push'" in measure
    assert "schedule:" in sleep and "workflow_dispatch:" in sleep
    assert "schedule:" in measure and "workflow_dispatch:" in measure


@production_workflow_only
def test_six_hourly_digest_never_queries_the_private_evolution_repository():
    digest = (ROOT / ".github/workflows/aether_six_hourly_digest.yml").read_text(encoding="utf-8")
    assert "ecooorg/Evolution_Lab" not in digest
    assert 'repo = "ecooorg/Aether_Reverse"' in digest
    assert "repos = [" not in digest
    assert "NEXT.md" in digest
    assert "pull_request:" in digest
    assert "if: github.event_name != 'pull_request'" in digest


@production_workflow_only
def test_g5_activation_waits_for_full_nightly_acceptance_and_has_legacy_rollback():
    sleep = (ROOT / ".github/workflows/aether_sleep.yml").read_text(encoding="utf-8")
    assert "id: nightly-acceptance" in sleep
    assert "id: g5-finalize-final" in sleep
    assert "steps.nightly-acceptance.outcome" in sleep
    assert "pipeline_failure_runs_same_sha" in sleep
    assert "g5_iteration_report_for_run_count:" in sleep
    assert "g5_iteration_report_sha_mismatch" in sleep
    assert "if: always() && github.event_name != 'push' && steps.install-aether.outcome == 'success'" in sleep
    assert "id: g5-activation" in sleep
    assert "steps.g5-finalize-final.outcome == 'success'" in sleep
    assert "from aether.core.g5_activation import apply_g5_activation" in sleep
    assert "chore(aether): persist guarded G5 mode transition" in sleep
    assert "git add aether/state/g5_codelet_activation.json" in sleep
    assert "git add aether/config/settings.yaml" not in sleep
    activation = (ROOT / "aether/core/g5_activation.py").read_text(encoding="utf-8")
    assert "owner_authorization_ref" in activation
    assert "_OWNER_REF_RE" in activation
    assert "verify_owner_authorization_ref" in sleep
    assert "G5_OWNER_AUTHORIZATION_VERIFIED" in sleep


@production_workflow_only
def test_exact_sha_sleep_acceptance_dispatch_remains_available():
    ci = (ROOT / ".github/workflows/aether_ci.yml").read_text(encoding="utf-8")
    assert "sleep acceptance dispatch" in ci
    assert "full matrix acceptance" in ci
    assert "aether_sleep.yml/dispatches" in ci
    assert "Nightly sleep completed successfully for the exact dispatch SHA." in ci
    planner = (ROOT / "aether/core/planner.py").read_text(encoding="utf-8")
    assert "_repo_sha(ROOT)" in planner
    assert "measurement_target = Path(path).parent.as_posix()" in planner
    assert "target_must_be_directory" not in planner



@production_workflow_only
def test_preflight_is_the_aether_ci_python_and_repository_gate():
    workflow = (ROOT / ".github/workflows/aether_ci.yml").read_text(encoding="utf-8")
    script = (ROOT / "scripts/preflight.sh").read_text(encoding="utf-8")
    assert "pip install -r aether/requirements-dev.txt" in workflow
    assert "bash scripts/preflight.sh" in workflow
    for command in ("pytest -q tests/aether tests/reverse", "ruff check", "node tests/check-structure.mjs", "node tests/readiness-dashboard.mjs", "npm run format:check", "npm run size:check"):
        assert command in script



@production_workflow_only
def test_candidate_sandbox_excludes_private_state_and_host_dependencies():
    runner = (ROOT / "aether/core/evolution.py").read_text(encoding="utf-8")
    workflow = (ROOT / ".github/workflows/aether_ci.yml").read_text(encoding="utf-8")
    assert "all(name not in os.environ" in workflow
    assert "GEMINI_API_KEY_9" in workflow
    assert "node_modules" in runner
    assert "name.startswith('.env')" in runner
    assert "Path(src).as_posix() == '/input/aether'" in runner
    assert "{'memory','state'}" in runner
    assert "shutil.copytree('/input','/workspace'" in runner



@production_workflow_only
def test_g5_finalizer_binds_one_report_to_the_exact_workflow_run_and_sha():
    sleep = (ROOT / ".github/workflows/aether_sleep.yml").read_text(encoding="utf-8")
    assert "RUN_ID: ${{ github.run_id }}" in sleep
    assert 'run_id = str(os.environ["RUN_ID"])' in sleep
    assert 'os.environ["GITHUB_SHA"]' in sleep
    assert 'payload.get("run_id") == run_id' in sleep
    assert 'payload["pipeline_failure_runs_same_sha"] = failures' in sleep
    assert 'raise RuntimeError("g5_iteration_report_for_run_missing")' in sleep
    assert "if: always() && github.event_name != 'push' && steps.install-aether.outcome == 'success'" in sleep



def test_package_queue_is_authoritative_and_current():
    queue = (ROOT / "NEXT.md").read_text(encoding="utf-8")
    headings = re.findall(r"^### Package (\d+) — ", queue, flags=re.MULTILINE)
    assert headings == ["1", "2", "3", "4", "5", "6"]
    for task_id in [f"A-{i:02d}" for i in range(1, 14)]:
        assert task_id in queue
    assert "Historical execution notes moved to private" in queue
    assert "evolution_enabled: false" in queue
    assert "test_evolution_enabled: false" in queue
    assert "evolution_authority: false" in queue
    assert "qualified_72h=false" in queue
    assert "do not pull future-package tasks forward" in queue.lower()
    assert "48518198484" not in queue


def test_package_documents_share_the_authoritative_next_queue():
    queue = (ROOT / "NEXT.md").read_text(encoding="utf-8")
    for path in ["AGENTS.md", "docs/INDEX.md"]:
        content = (ROOT / path).read_text(encoding="utf-8")
        assert "NEXT.md" in content, f"{path} must point to the authoritative queue"
    for task_id in [f"A-{i:02d}" for i in range(1, 14)]:
        assert task_id in queue
    for package in [
        "Package 1 — Restore private Lab task and feedback access",
        "Package 2 — Unify the cross-evolution target and receipt contract",
        "Package 3 — Resolve Aether-data capacity and restore readiness",
        "Package 4 — Restore operational health and qualify 72 hours",
        "Package 5 — Refresh neutral evaluation and agent-level capability evidence",
        "Package 6 — Complete cross-agent transfer and provenance proof",
    ]:
        assert package in queue


def test_g5_iteration_report_carries_the_exact_source_sha():
    sleep_engine = (ROOT / "aether/core/sleep_engine.py").read_text(encoding="utf-8")
    assert '"repo_sha": os.getenv("GITHUB_SHA", "").strip().lower()' in sleep_engine



@production_workflow_only
def test_readiness_dashboard_harness_is_in_preflight_and_ci_syntax_checks():
    preflight = (ROOT / "scripts/preflight.sh").read_text(encoding="utf-8")
    workflow = (ROOT / ".github/workflows/aether_ci.yml").read_text(encoding="utf-8")
    assert "node tests/readiness-dashboard.mjs" in preflight
    assert "node --check aether-ui/readiness.js" in workflow



def test_readiness_dashboard_does_not_grant_promotion_authority():
    readiness = (ROOT / "aether-ui/readiness.html").read_text(encoding="utf-8").lower()
    assert "owner requirements and permissions are communicated only through ai chat" in readiness
    assert "diagnostic only" in readiness
    assert "does not authorize execution, promotion or configuration changes" in readiness
    assert "promotion" in readiness
    queue = (ROOT / "NEXT.md").read_text(encoding="utf-8")
    assert "G6-05" not in queue


def test_g5_g6_g7_iteration_outcomes_are_in_telemetry_allowlist():
    database = (ROOT / "aether/storage/db.py").read_text(encoding="utf-8")
    for outcome in (
        "g5_codelet_shadow_iteration_report",
        "g6_grounding_iteration_report",
        "g7_storage_iteration_report",
    ):
        assert outcome in database



def test_current_queue_uses_verified_integration_blockers_not_old_pwa_status():
    queue = (ROOT / "NEXT.md").read_text(encoding="utf-8")
    settings = yaml.safe_load((ROOT / "aether/config/settings.yaml").read_text(encoding="utf-8"))
    assert "A-01" in queue and "A-13" in queue
    assert settings["security"]["evolution_enabled"] is False
    assert settings["security"]["test_evolution_enabled"] is False
    autonomy = json.loads((ROOT / "aether/state/autonomy.json").read_text(encoding="utf-8"))
    assert autonomy["level"] == "A2"
    assert autonomy["elg6"]["evolution_authority"] is False
    assert autonomy["published"] == []
    signer = (ROOT / "aether/scripts/sign_iteration_artifact.py").read_text(encoding="utf-8")
    signing_workflow = (ROOT / ".github/workflows/aether_sign_iterations.yml").read_text(encoding="utf-8")
    assert "iteration-evidence.json" in signer
    assert "scenario_records_missing" in signing_workflow
    assert "G6-05" not in queue


def test_sleep_pipeline_propagates_python_failures_and_only_counts_dispatch_failures():
    sleep = (ROOT / ".github/workflows/aether_sleep.yml").read_text(encoding="utf-8")
    assert "set -o pipefail" in sleep
    assert sleep.count('.event == "workflow_dispatch"') == 2
    assert '.conclusion == "cancelled"' not in sleep


def test_evolution_sandbox_runs_build_and_test_suites_in_one_container():
    source = (ROOT / "aether/core/evolution.py").read_text(encoding="utf-8")
    assert "def _validate_sandbox_tree(workspace):" in source
    assert '["npm", "run", "build"]' in source
    assert '["npm", "test"]' in source
    assert '["python", "-m", "pytest", "-q", "tests/aether", "tests/reverse"]' in source
    assert "baseline_validation=_baseline_validation_with_cache(baseline_root,head,test_mode)" in source
    assert "candidate_validation=_validate_sandbox_tree(worktree)" in source


@production_workflow_only
def test_gemini_workflows_inject_primary_and_all_nine_fallback_secrets():
    smoke = (ROOT / ".github/workflows/aether_gemini_smoke.yml").read_text(encoding="utf-8")
    pulse = (ROOT / ".github/workflows/aether_pulse.yml").read_text(encoding="utf-8")
    sleep = (ROOT / ".github/workflows/aether_sleep.yml").read_text(encoding="utf-8")
    for name in (
        "GEMINI_API_KEY", "GEMINI_API_KEY_1", "GEMINI_API_KEY_2", "GEMINI_API_KEY_3",
        "GEMINI_API_KEY_4", "GEMINI_API_KEY_5", "GEMINI_API_KEY_6", "GEMINI_API_KEY_7",
        "GEMINI_API_KEY_8", "GEMINI_API_KEY_9",
    ):
        mapping = f"{name}: ${{{{ secrets.{name} }}}}"
        assert mapping in smoke
        assert mapping in pulse
        assert mapping in sleep


def test_workflows_do_not_pin_reviewed_node20_action_releases():
    """WF-02: these pinned releases declared `using: node20` and were forced onto Node 24 by the runner."""
    node20_pins = (
        "actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065",
        "actions/upload-artifact@ea165f8d65b6e75b540449e92b4886f43607fa02",
    )
    for workflow in sorted((ROOT / ".github/workflows").glob("*.yml")):
        text = workflow.read_text(encoding="utf-8")
        for pin in node20_pins:
            assert pin not in text, f"{workflow.name} still pins {pin}"
        for line in text.splitlines():
            if "uses: actions/setup-python@" in line or "uses: actions/upload-artifact@" in line:
                reference = line.split("@", 1)[1].split()[0]
                assert len(reference) == 40 and all(char in "0123456789abcdef" for char in reference), line


def test_only_the_models_available_to_the_owner_keys_are_configured():
    """Owner statement (2026-12-11): the keys can use only these two models."""
    available = {"gemini-3.5-flash-lite", "gemini-3.1-flash-lite"}
    settings = yaml.safe_load((ROOT / "aether/config/settings.yaml").read_text(encoding="utf-8"))
    assert {settings["runtime"]["fast_model"], settings["runtime"]["deep_model"]} <= available
    assert settings["security"]["evolution_enabled"] is False
    assert settings["security"]["critic_min_score"] == 0.70
    for workflow in (ROOT / ".github/workflows").glob("*.yml"):
        for line in workflow.read_text(encoding="utf-8").splitlines():
            if "MODEL_CASCADE_" not in line or ":" not in line:
                continue
            names = set(re.findall(r"gemini-[0-9][\w.\-]*", line))
            assert names <= available, (workflow.name, line.strip())


@production_workflow_only
def test_status_digest_refreshes_after_sleep_with_a_five_hour_freshness_guard():
    workflow = yaml.safe_load((ROOT / ".github/workflows/aether_six_hourly_digest.yml").read_text(encoding="utf-8"))
    assert workflow[True]["schedule"]
    assert workflow[True]["workflow_run"]["workflows"] == ["Aether sleep"]
    steps = workflow["jobs"]["digest"]["steps"]
    guard = next(step for step in steps if step.get("id") == "fresh")
    assert guard["if"] == "github.event_name == 'workflow_run'" and "-lt 18000" in guard["run"]


def test_retired_controlled_self_evolution_workflow_stays_absent_and_disabled():
    workflow = ROOT / ".github/workflows/aether_test_evolution.yml"
    settings = yaml.safe_load((ROOT / "aether/config/settings.yaml").read_text(encoding="utf-8"))
    autonomy = json.loads((ROOT / "aether/state/autonomy.json").read_text(encoding="utf-8"))
    assert not workflow.exists()
    assert settings["security"]["evolution_enabled"] is False
    assert settings["security"]["test_evolution_enabled"] is False
    assert autonomy["level"] == "A2"
    assert autonomy["elg6"]["evolution_authority"] is False
    assert autonomy["published"] == []


