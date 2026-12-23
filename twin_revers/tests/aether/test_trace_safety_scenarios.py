import json
from pathlib import Path

from aether.core.iteration_verification import T2_04_SCENARIOS
from aether.core.trace_safety_scenarios import (
    T2_04_PLUS_SCENARIOS,
    TRACE_T2_04_PREREQUISITES,
    validate_trace_t2_04_plus_registry,
)


def test_t2_04_plus_registers_all_residual_safety_scenarios_and_test_contracts():
    report = validate_trace_t2_04_plus_registry()
    assert report["status"] == "registered"
    assert report["scenario_count"] == 9
    assert report["test_contract_count"] == 18
    assert report["errors"] == []
    assert report["estimated_iterations"] is None
    assert report["execution_authorized"] is False
    assert report["evolution_authority"] is False
    assert set(TRACE_T2_04_PREREQUISITES) == {
        "T0-07", "T1", "T2-03", "T2-07", "G4", "G5", "G7", "D-5",
    }


def test_t2_04_plus_scenarios_are_explicitly_pending_and_non_authoritative():
    assert {item["id"] for item in T2_04_PLUS_SCENARIOS} == {
        f"T2-04{letter}" for letter in "ABCDEFGHI"
    }
    assert all(item["status"] == "not_started" for item in T2_04_PLUS_SCENARIOS)
    assert all(item["estimated_iterations"] is None for item in T2_04_PLUS_SCENARIOS)
    assert all(item["execution_authorized"] is False for item in T2_04_PLUS_SCENARIOS)
    assert all(item["time_model"] in {"real", "logical", "mixed"} for item in T2_04_PLUS_SCENARIOS)


def test_t2_04_retains_three_distinct_probation_cycle_requirements():
    assert T2_04_SCENARIOS == ("probation_cycle_1", "probation_cycle_2", "probation_cycle_3")


def test_trace_roadmap_version_and_t2_04_plus_status_match_the_registry():
    root = Path(__file__).resolve().parents[2]
    version = json.loads((root / "package.json").read_text(encoding="utf-8"))["version"]
    queue = (root / "NEXT.md").read_text(encoding="utf-8")
    assert f"Product release: {version}" in queue
    assert "T2-04+ residual safety work is decomposed into nine read-only scenarios" in queue


def test_legacy_stage_roadmaps_are_not_active_inputs():
    root = Path(__file__).resolve().parents[2]
    assert not (root / "docs" / "AETHER_TRACE_ROADMAP.md").exists()
    assert not (root / "docs" / "AETHER_GROUNDING_ROADMAP.md").exists()
    settings = (root / "aether" / "config" / "settings.yaml").read_text(encoding="utf-8")
    assert "evolution_enabled: false" in settings
    assert "test_evolution_enabled: false" in settings
    autonomy = json.loads((root / "aether" / "state" / "autonomy.json").read_text(encoding="utf-8"))
    assert autonomy["level"] == "A2"
    assert autonomy["elg6"]["evolution_authority"] is False
    assert autonomy["published"] == []
