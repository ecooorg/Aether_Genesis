from __future__ import annotations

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
        assert item["applies_to"] == ["genesis", "reverse"]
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
        "SELF_IMPROVEMENT_TRACEABILITY_MATRIX.md",
        "SELF_IMPROVEMENT_SYNC.md",
        "SELF_IMPROVEMENT_SYNC.json",
    )
    for name in required:
        assert name in index
        assert (DOCS / name).is_file()
