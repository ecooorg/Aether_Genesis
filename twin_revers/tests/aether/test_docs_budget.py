"""Documentation budget: stops documents from growing without bound and from going stale.

The limits sit just above the current sizes. To add text to a document that is at its limit, first remove
or condense older text in the same document (git history is the archive), then raise nothing.
"""
import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
LIMITS = {
    "AGENTS.md": 100000,
    "NEXT.md": 40000,
    "CHANGELOG.md": 25000,
    "docs/AETHER_ARCHITECTURE.md": 9000,
    "docs/AETHER_CHAT_GUIDE.md": 2000,
    "docs/AETHER_EVOLUTION.md": 21000,
    "docs/AETHER_GROUNDING_DECISIONS.md": 11000,
    "docs/AETHER_GROUNDING_SPEC.md": 20000,
    "docs/AETHER_MOTIVATION.md": 19000,
    "docs/AETHER_TRACE_DECISIONS.md": 12000,
    "docs/AETHER_TRACE_SCORECARD.md": 3000,
    "docs/AETHER_TRACE_SPEC.md": 24000,
    "docs/AETHER_UI.md": 3000,
    "docs/ARCHITECTURE.md": 34000,
    "docs/BENCHMARKS.md": 5000,
    "docs/CAPABILITIES.md": 35000,
    "docs/GITHUB.md": 10000,
    "docs/INDEX.md": 4000,
    "docs/MCP.md": 25000,
    "docs/SECURITY.md": 13000,
    "docs/STRATEGIC_EVOLUTION_INJECTIONS.md": 14000,
    "docs/SELF_IMPROVEMENT_SYSTEM_SPECIFICATION.md": 14000,
    "docs/AI_MODEL_ORCHESTRATION.md": 10000,
    "docs/AI_AGENT_ROLES_AND_RESPONSIBILITIES.md": 10000,
    "docs/SELF_IMPROVEMENT_LIFECYCLE.md": 10000,
    "docs/CAPABILITY_EVALUATION.md": 10000,
    "docs/EVOLUTION_MEMORY_AND_KNOWLEDGE.md": 10000,
    "docs/DOCUMENTATION_COMPLIANCE.md": 8000,
    "docs/SELF_IMPROVEMENT_TRACEABILITY_MATRIX.md": 8000,
    "docs/SELF_IMPROVEMENT_SYNC.md": 6000,
    "docs/SELF_IMPROVEMENT_SYNC.json": 3000,

    "docs/TRACE.md": 15000,
}
MAX_CHANGELOG_ENTRY = 2500


def test_every_document_fits_its_size_limit():
    assert not (ROOT / "README.md").exists(), "root README duplicates AGENTS.md"
    for relative, limit in LIMITS.items():
        path = ROOT / relative
        if path.exists():
            assert path.stat().st_size <= limit, f"{relative} is {path.stat().st_size} bytes, limit {limit}; move historical text to private Aether-data before condensing"


def test_every_docs_file_is_registered_in_the_index_and_has_a_limit():
    index = (ROOT / "docs/INDEX.md").read_text(encoding="utf-8")
    for path in sorted((ROOT / "docs").glob("*.md")):
        relative = f"docs/{path.name}"
        assert path.name in index or path.name == "INDEX.md", f"{relative} is not listed in docs/INDEX.md"
        assert relative in LIMITS or path.name == "INDEX.md", f"{relative} has no size limit in test_docs_budget.py"
    # Generated Markdown renderings are redundant with machine-readable package JSON;
    # preserve the JSON intake/state/results, but keep generated prose out of the active docs tree.
    nested = {p.relative_to(ROOT).as_posix() for p in (ROOT / "docs").rglob("*.md") if p.parent != ROOT / "docs"}
    assert not nested, f"Generated Markdown payloads must be archived privately: {nested}"


def test_changelog_has_one_short_entry_per_version_and_only_4x():
    text = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    entries = re.split(r"(?m)^## ", text)[1:]
    versions = []
    for entry in entries:
        title = entry.split("\n", 1)[0]
        if title.startswith("Older releases"):
            continue
        match = re.match(r"(4\.\d+)\b", title)
        assert match, f"CHANGELOG entry is not a 4.x release: {title}"
        versions.append(match.group(1))
        assert len(entry) <= MAX_CHANGELOG_ENTRY, f"CHANGELOG entry {title!r} is {len(entry)} characters"
    assert len(versions) == len(set(versions)), "duplicate CHANGELOG version"


def test_documents_do_not_state_a_stale_product_version_as_current():
    """DOC-01/02: NEXT.md, ARCHITECTURE.md and README.md must not call an old version the current one."""
    import json
    import re
    version = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))["version"]
    short = ".".join(version.split(".")[:2])
    marker = re.compile(r"current release|semver carriers|what exists today|project status|state as of", re.IGNORECASE)
    for relative in ("NEXT.md", "docs/ARCHITECTURE.md"):
        for number, line in enumerate((ROOT / relative).read_text(encoding="utf-8").splitlines(), 1):
            hit = marker.search(line)
            if not hit:
                continue
            for found in re.findall(r"(?<![\w.])(\d+\.\d+(?:\.\d+)?)(?![\w.]*\d)", line[hit.start():hit.end() + 80]):
                assert found in (version, short), f"{relative}:{number} names version {found}, package.json has {version}"


def test_task_ids_have_one_ledger_in_next_md():
    """Protocol (docs/INDEX.md rule 2): ids cited elsewhere exist in NEXT.md; delivered ids are done there."""
    import re
    task_id = re.compile(r"\b(?:EV|CG|WF)-\d+\b")
    next_text = (ROOT / "NEXT.md").read_text(encoding="utf-8")
    status = {}
    for line in next_text.splitlines():
        if line.startswith("|"):
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            for found in task_id.findall(" ".join(cells[:2])):
                status.setdefault(found, cells[-1])
        elif line.startswith("- Done:"):
            for found in task_id.findall(line):
                status.setdefault(found, "done")
    for relative in ("docs/AETHER_EVOLUTION.md",):
        for found in sorted(set(task_id.findall((ROOT / relative).read_text(encoding="utf-8")))):
            assert found in status, f"{relative} cites {found}, which has no row or Done line in NEXT.md"

    for requirement in ("EV-02", "EV-03", "EV-06", "EV-07", "EV-08"):
        assert status[requirement] == "documented_pending_verification"



def test_package_lock_root_version_matches_package_version():
    package = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
    lock = json.loads((ROOT / "package-lock.json").read_text(encoding="utf-8"))
    assert lock["version"] == package["version"]
    assert lock["packages"][""]["version"] == package["version"]


def test_cg13_type_check_stays_pending_until_full_evidence():
    next_text = (ROOT / "NEXT.md").read_text(encoding="utf-8")
    rows = [line for line in next_text.splitlines() if line.startswith("| CG-13 |")]
    assert len(rows) == 1
    assert rows[0].endswith("| implemented_verified_pending_package_order |")
    assert "Keep the task in progress until Package 5 is reached under the required Package 1–4 execution order." in next_text

def test_review_versions_match_package_version():
    """Audit 2026-12-13: docs/INDEX.md claimed 4.18.0 for months. The review line of each map must equal package.json."""
    import json
    import re
    version = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))["version"]
    for relative in ("AGENTS.md", "docs/INDEX.md"):
        text = (ROOT / relative).read_text(encoding="utf-8")
        found = re.findall(r"Last reviewed against product version \*\*(\d+\.\d+\.\d+)\*\*", text)
        assert found == [version], f"{relative}: {found} != {version}"


def test_self_improvement_requirements_registry_is_traceable():
    import json

    docs = ROOT / "docs"
    registry = json.loads((docs / "SELF_IMPROVEMENT_REQUIREMENTS.json").read_text(encoding="utf-8"))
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


def test_self_improvement_documents_are_registered_and_present():
    index = (ROOT / "docs/INDEX.md").read_text(encoding="utf-8")
    required = (
        "SELF_IMPROVEMENT_SYSTEM_SPECIFICATION.md",
        "AI_MODEL_ORCHESTRATION.md",
        "AI_AGENT_ROLES_AND_RESPONSIBILITIES.md",
        "SELF_IMPROVEMENT_LIFECYCLE.md",
        "CAPABILITY_EVALUATION.md",
        "EVOLUTION_MEMORY_AND_KNOWLEDGE.md",
        "DOCUMENTATION_COMPLIANCE.md",
        "SELF_IMPROVEMENT_REQUIREMENTS.json",
    )
    for name in required:
        assert name in index
        assert (ROOT / "docs" / name).is_file()


def test_self_improvement_sync_matrix_covers_all_four_repositories():
    import json

    docs = ROOT / "docs"
    sync = json.loads((docs / "SELF_IMPROVEMENT_SYNC.json").read_text(encoding="utf-8"))
    assert sync["repositories"] == [
        "ecooorg/Aether_Genesis",
        "ecooorg/Aether_Reverse",
        "ecooorg/Aether_Lab",
        "ecooorg/Aether-data",
    ]
    assert sync["schema_version"] == "1.1.0"
    assert sync["canonical_source"]["repository"] == "ecooorg/Aether"
    assert sync["canonical_source"]["mirror_repositories"] == sync["repositories"]
    assert sync["shared_core"]["version"] == "v8"
    assert sync["shared_core"]["sha256"] == (
        "43eac8deb0ec3a08ed08c298a031ccadaab0402d4c450c05339c9d4861561297"
    )
    matrix = (docs / "SELF_IMPROVEMENT_TRACEABILITY_MATRIX.md").read_text(encoding="utf-8")
    for requirement in (f"SIS-{number:03d}" for number in range(1, 18)):
        assert requirement in matrix
    index = (docs / "INDEX.md").read_text(encoding="utf-8")
    assert "SELF_IMPROVEMENT_TRACEABILITY_MATRIX.md" in index
    assert "SELF_IMPROVEMENT_SYNC.md" in index


def test_archived_launch_plans_are_not_live_instructions():
    archived = (
        "docs/EVOLUTION_LAUNCH_PLAN.md",
        "docs/PRODUCT_AND_ITERATION_PLAN.md",
    )
    for relative in archived + ("docs/AETHER_COGNITIVE_DEVELOPMENT.md", "docs/ITERATION_READINESS.md"):
        assert not (ROOT / relative).exists(), relative
    for relative in (
        "AGENTS.md",
        "NEXT.md",
        "docs/INDEX.md",
    ):
        content = (ROOT / relative).read_text(encoding="utf-8")
        assert "EVOLUTION_LAUNCH_PLAN.md" not in content, relative
        assert "PRODUCT_AND_ITERATION_PLAN.md" not in content, relative


def test_historical_documents_are_not_kept_in_the_public_repository():
    assert not (ROOT / "archive").exists()
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    index = (ROOT / "docs" / "INDEX.md").read_text(encoding="utf-8")
    assert "ecooorg/Aether-data/archive/superseded-docs/Aether_Reverse/" in agents
    assert "private Aether-data" in index


def test_reverse_lab_adapter_uses_private_store_and_reports_verification_state():
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    next_doc = (ROOT / "NEXT.md").read_text(encoding="utf-8")
    assert "AETHER_LAB_LEDGER_DIR" in agents
    assert "no public raw-URL fallback exists" in agents
    assert "Exact-SHA workflow verification" in next_doc


def test_four_lane_twin_evolution_is_the_only_current_target_model():
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    assert "twin_genesis/" in agents
    assert "twin_revers/" in agents
    assert "four independent lanes" in agents
    assert "`arena_target/` is retired" in agents
    assert "canonical experimental snapshot directories are `twin_genesis/` and `twin_revers/`" in agents
    assert "real twin-apply plus Lab post-check workflow" not in agents



def test_current_evolution_authority_is_derived_from_runtime_files():
    settings = yaml.safe_load((ROOT / "aether/config/settings.yaml").read_text(encoding="utf-8"))
    autonomy = json.loads((ROOT / "aether/state/autonomy.json").read_text(encoding="utf-8"))
    assert settings["security"]["evolution_enabled"] is False
    assert settings["security"]["test_evolution_enabled"] is False
    assert autonomy["level"] == "A2"
    assert autonomy["elg6"]["evolution_authority"] is False
    assert autonomy["published"] == []
    assert not (ROOT / ".github/workflows/aether_test_evolution.yml").exists()


def test_ai_only_documentation_contract_is_authoritative():
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    assert "AI-only development and documentation contract" in agents
    assert "uses designated owner-facing artifacts" in agents
    assert "directs work through AI assistants" in agents
    assert "AGENTS.md is the first and sole authoritative entry point" in agents
    assert "README.md MAY provide concise navigation" in agents
    assert "MUST NOT duplicate normative rules" in agents


def test_retired_arena_target_metadata_is_archived():
    readme = (ROOT / "arena_target" / "README.md").read_text(encoding="utf-8")
    assert "RETIRED" in readme
    assert not (ROOT / "arena_target" / "APPLIED.json").exists()
    assert not (ROOT / "arena_target" / "MANIFEST.json").exists()
    assert "archive/superseded-docs/Aether_Reverse/arena_target/" in readme
