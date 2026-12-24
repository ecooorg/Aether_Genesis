from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def test_self_improvement_requirements_registry_is_traceable() -> None:
    registry = json.loads((DOCS / "SELF_IMPROVEMENT_REQUIREMENTS.json").read_text(encoding="utf-8"))
    assert registry["schema_version"] == "1.0.0"
    requirements = registry["requirements"]
    ids = [item["id"] for item in requirements]
    assert len(ids) == len(set(ids))
    assert len(requirements) >= 10
    for item in requirements:
        assert item["status"] == "normative"
        assert item["rule"].strip()
        assert item["verification"].strip()
        expected_scope = (
            ["genesis", "reverse"]
            if item["id"] != "SIS-017"
            else ["genesis", "reverse", "lab", "aether-data"]
        )
        assert item["applies_to"] == expected_scope
        assert (ROOT / item["source"]).is_file()


def test_self_improvement_documentation_map_lists_all_specifications() -> None:
    index = (DOCS / "INDEX.md").read_text(encoding="utf-8")
    required = (
        "SELF_IMPROVEMENT_SYSTEM_SPECIFICATION.md",
        "AI_MODEL_ORCHESTRATION.md",
        "AI_AGENT_ROLES_AND_RESPONSIBILITIES.md",
        "SELF_IMPROVEMENT_LIFECYCLE.md",
        "CAPABILITY_EVALUATION.md",
        "EVOLUTION_MEMORY_AND_KNOWLEDGE.md",
        "DOCUMENTATION_COMPLIANCE.md",
        "SELF_IMPROVEMENT_REQUIREMENTS.json",
        "SELF_IMPROVEMENT_TRACEABILITY_MATRIX.md",
        "SELF_IMPROVEMENT_SYNC.md",
        "SELF_IMPROVEMENT_SYNC.json",
    )
    for name in required:
        assert name in index
        assert (DOCS / name).is_file()


def test_four_repository_sync_manifest_and_matrix() -> None:
    manifest = json.loads((DOCS / "SELF_IMPROVEMENT_SYNC.json").read_text(encoding="utf-8"))
    assert manifest["repositories"] == [
        "ecooorg/Aether_Genesis",
        "ecooorg/Aether_Reverse",
        "ecooorg/Aether_Lab",
        "ecooorg/Aether-data",
    ]
    assert manifest["schema_version"] == "1.2.0"
    assert manifest["canonical_source"]["repository"] == "ecooorg/Aether"
    assert manifest["canonical_source"]["mirror_repositories"] == manifest["repositories"]
    lock = json.loads((ROOT / "AETHER_SYNC_LOCK.json").read_text(encoding="utf-8"))
    assert manifest["shared_core"] == lock["shared_core"]
    assert manifest["ai_only_contract"] == lock["ai_only_contract"]
    for relative, digest in lock["files"].items():
        assert hashlib.sha256((ROOT / relative).read_bytes()).hexdigest() == digest, relative
    matrix = (DOCS / "SELF_IMPROVEMENT_TRACEABILITY_MATRIX.md").read_text(encoding="utf-8")
    assert all(f"SIS-{number:03d}" in matrix for number in range(1, 18))
    assert "Aether-data" in matrix and "| Lab |" in matrix


def test_aether_data_source_ceiling_matches_owner_authorization() -> None:
    config = json.loads((ROOT / "config" / "size_limits.json").read_text(encoding="utf-8"))
    from scripts.source_size_guard import DATA_CAP, MB

    assert config["data_repo_mb"] == 500
    assert DATA_CAP == 500 * MB


def test_historical_docs_are_not_kept_in_the_public_repository() -> None:
    assert not (ROOT / "archive").exists()
    index = (DOCS / "INDEX.md").read_text(encoding="utf-8")
    assert "private `ecooorg/Aether-data/archive/superseded-docs/Aether_Genesis/`" in index


def test_stage_b_shadow_policy_is_fail_closed_and_not_blanket_authorized() -> None:
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    assert "GO for every shadow task" not in agents
    assert "shadow execution is disabled" in agents
    assert "current gate state is NO-GO" in agents


def test_cross_evolution_target_path_matches_current_workflow() -> None:
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    assert "`twin_genesis/`" in agents
    assert "`twin_revers/`" in agents
    assert "`arena_target/` is retired" in agents
    assert "never modify live source trees" in agents


def test_evolution_stays_inside_the_twins_and_behind_the_exam() -> None:
    """The Owner decision of 2026-12-23 superseded "only Reverse may change twin_genesis/"."""
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    assert "four independent lanes" in agents
    assert "All accepted changes stay inside those isolated copies" in agents
    assert "only when the behavior run says `IMPROVED` and the static verdict matches" in agents
    assert "Stage B stays NO-GO" in agents
    assert "the Owner alone permits self-evolution" in agents


def test_ai_only_documentation_entrypoint():
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    assert not (ROOT / "README.md").exists()
    assert "AI-only development and documentation contract" in agents
    assert "uses designated owner-facing artifacts" in agents
    assert "directs work through AI assistants" in agents
    assert "AGENTS.md is the first and sole authoritative entry point" in agents


def test_local_execution_queue_is_the_only_genesis_plan_and_no_local_roadmap_exists() -> None:
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    index = (DOCS / "INDEX.md").read_text(encoding="utf-8")
    next_doc = (ROOT / "NEXT.md").read_text(encoding="utf-8")
    audit_task = (DOCS / "INDEPENDENT_AI_SECURITY_AUDIT_TASK.md").read_text(encoding="utf-8")
    assert not (DOCS / "ROADMAP.md").exists()
    assert "sole local execution queue" in agents
    assert "[NEXT.md](../NEXT.md)" in index
    assert "docs/ROADMAP.md" not in next_doc
    assert "capability/status ledger" not in next_doc
    assert "signed checkpoints anchored in independently controlled storage" in next_doc
    assert "separately operated evaluator service" in next_doc
    assert "confidential benchmark corpus" in next_doc
    assert "adversarial container-escape tests" in next_doc
    assert "physical host power-loss and daemon-loss drills" in next_doc
    assert "independent AI security audit" in next_doc
    assert "NEXT.md" in audit_task


def test_generated_injection_markdown_renderings_are_archived() -> None:
    assert not list((DOCS / "strategic-injections").rglob("*.md"))


def test_retired_arena_target_metadata_is_archived() -> None:
    readme = (ROOT / "arena_target" / "README.md").read_text(encoding="utf-8")
    assert "RETIRED" in readme
    assert not (ROOT / "arena_target" / "APPLIED.json").exists()
    assert not (ROOT / "arena_target" / "MANIFEST.json").exists()
    assert "archive/superseded-docs/Aether_Genesis/arena_target/" in readme

def test_release_notes_are_not_active_documents() -> None:
    assert not (ROOT / "CHANGELOG.md").exists()

def test_version_workflow_is_read_only_and_uses_root_version() -> None:
    workflow = (ROOT / ".github" / "workflows" / "versioning.yml").read_text(encoding="utf-8")
    project = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    version = (ROOT / "VERSION").read_text(encoding="utf-8")
    assert version == version.strip() + "\n"
    assert len(version.strip().split(".")) == 3
    genesis_init = (ROOT / "src/aether_genesis/__init__.py").read_text(encoding="utf-8")
    assert "__version__" not in genesis_init
    assert "python scripts/validate_version.py" in workflow
    assert "contents: read" in workflow
    assert 'dynamic = ["version"]' in project
    assert "[tool.hatch.version]" in project
    assert 'path = "VERSION"' in project
    forbidden = (
        "contents: write",
        "git push",
        "git tag",
        "gh release",
        "release_version.py",
        "VERSION_CYCLE",
    )
    for item in forbidden:
        assert item not in workflow
    retired = ("VERSION_CYCLE", "VERSION_CYCLES.json", "scripts/release_version.py")
    for item in retired:
        assert not (ROOT / item).exists()
