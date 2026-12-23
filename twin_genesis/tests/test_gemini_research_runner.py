from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace
from typing import Any

from scripts import run_gemini_research


def _proposal(proposal_id: str, title: str, hypothesis: str, intervention: str) -> dict[str, str]:
    return {
        "id": proposal_id,
        "title": title,
        "problem": f"The {title.lower()} baseline has not been measured across task families",
        "hypothesis": hypothesis,
        "intervention": intervention,
        "test_plan": (
            "Run 20 independent seeds, measure accuracy, compare variance and record latency"
        ),
        "success_metric": "Accuracy improves by 5 percent and latency does not regress",
        "falsification_condition": "Reject if accuracy does not improve or latency increases",
        "risk": (
            "Additional measurements consume runtime and may overfit "
            "the public fixture distribution"
        ),
        "prerequisites": "A pinned suite, seed schedule, evaluator version and baseline report",
    }


def test_runner_persists_triage_and_deduplicates_across_cycles(
    tmp_path: Path, monkeypatch: Any
) -> None:
    repository = tmp_path / "repo"
    (repository / "docs").mkdir(parents=True)
    (repository / "AGENTS.md").write_text("Aether Genesis research system", encoding="utf-8")
    (repository / "NEXT.md").write_text("Research execution queue", encoding="utf-8")
    proposals = [
        _proposal(
            "seed",
            "Seed robustness evaluation",
            "If repeated seeds reduce noise, accuracy improves",
            "Run repeated seed sweeps and compare confidence intervals",
        ),
        _proposal(
            "archive",
            "Archive diversity measurement",
            "If lineage diversity increases, coverage improves",
            "Measure archive occupancy and compare transfer coverage",
        ),
        _proposal(
            "scheduler",
            "Budget scheduler ablation",
            "If adaptive budgets reduce waste, throughput improves",
            "Compare fixed and adaptive allocations across tasks",
        ),
    ]
    response = json.dumps({"cycle_summary": "Three bounded proposals", "proposals": proposals})

    class FakeClient:
        def generate(self, prompt: str, *, attempt_budget: int | None = None) -> Any:
            return SimpleNamespace(
                text=response,
                model="gemini-test",
                key_slot="GEMINI_API_KEY_1",
                attempts=1,
                total_tokens=42,
            )

    monkeypatch.setattr(
        run_gemini_research,
        "GeminiClient",
        SimpleNamespace(from_environment=lambda: FakeClient()),
    )
    history_file = tmp_path / "cache" / "history.json"
    first_output = tmp_path / "run-one" / "proposals.json"
    second_output = tmp_path / "run-two" / "proposals.json"

    assert run_gemini_research.run(first_output, repository, history_file) == 0
    first = json.loads(first_output.read_text(encoding="utf-8"))
    assert first["triage"]["novel_proposals"] == 3
    assert first["triage"]["duplicates"] == 0
    assert first["proposal_registry"]["summary"]["registered_count"] == 3
    assert all(item["proposal_ref"].startswith("run-one/") for item in first["proposals"])
    assert (first_output.parent / "proposal-evidence.sqlite3").is_file()

    assert run_gemini_research.run(second_output, repository, history_file) == 0
    second = json.loads(second_output.read_text(encoding="utf-8"))
    assert second["triage"]["novel_proposals"] == 0
    assert second["triage"]["duplicates"] == 3
    assert second["execution_policy"]["candidate_code_executed"] is False


def test_empty_optional_proposal_fields_are_flagged_for_human_refinement() -> None:
    proposal = _proposal(
        "incomplete",
        "Incomplete proposal",
        "If evidence improves, accuracy increases",
        "",
    )
    document = run_gemini_research._validate_proposal_document(
        {
            "cycle_summary": "A proposal with an incomplete intervention",
            "proposals": [
                proposal,
                _proposal(
                    "second",
                    "Second proposal",
                    "If tests improve, scores increase",
                    "Run a deterministic benchmark and compare scores",
                ),
                _proposal(
                    "third",
                    "Third proposal",
                    "If coverage improves, accuracy increases",
                    "Run an offline coverage evaluation",
                ),
            ],
        }
    )
    assert document["proposals"][0]["intervention"] == ("Unspecified; human refinement required")
    assert document["proposals"][0]["schema_warnings"] == ["intervention"]


def test_runner_uses_local_execution_queue_not_a_roadmap(tmp_path: Path) -> None:
    repository = tmp_path / "repo"
    (repository / "docs").mkdir(parents=True)
    (repository / "AGENTS.md").write_text("Agent instructions", encoding="utf-8")
    (repository / "NEXT.md").write_text("Local execution queue", encoding="utf-8")
    prompt = run_gemini_research._prompt("Agent instructions", "Local execution queue")
    assert "Local execution queue" in prompt
    assert "Roadmap context" not in prompt
