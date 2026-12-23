from __future__ import annotations

import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

from scripts import propose_gemini_candidate


def test_proposal_runner_writes_inert_artifact_without_modifying_parent(
    tmp_path: Path, monkeypatch
) -> None:
    root = tmp_path
    parent = root / "src" / "aether_genesis" / "parent.py"
    parent.parent.mkdir(parents=True)
    parent.write_text("def solve(value): return value\n", encoding="utf-8")
    output = root / "artifacts" / "candidate-proposals" / "candidate.json"
    source = "def solve(value):\n    return value + 1\n"
    proposal = SimpleNamespace(
        candidate_source=source,
        candidate_sha256=hashlib.sha256(source.encode()).hexdigest(),
        rationale="Increment the input.",
        model="gemini-test",
        key_slot="GEMINI_API_KEY",
        total_tokens=18,
    )

    class FakeGenerator:
        def __init__(self, client, *, ledger) -> None:
            assert client == "configured"
            assert ledger is not None

        def generate(self, **kwargs):
            assert kwargs["objective"] == "increment values"
            return proposal

    monkeypatch.setattr(
        propose_gemini_candidate.GeminiClient,
        "from_environment",
        lambda: "configured",
    )
    monkeypatch.setattr(
        propose_gemini_candidate,
        "GeminiCodeProposalGenerator",
        FakeGenerator,
    )
    assert (
        propose_gemini_candidate.run(
            Path("src/aether_genesis/parent.py"),
            "increment values",
            Path("artifacts/candidate-proposals/candidate.json"),
            repository_root=root,
        )
        == 0
    )
    document = json.loads(output.read_text(encoding="utf-8"))
    assert document["candidate_sha256"] == proposal.candidate_sha256
    assert document["execution_performed"] is False
    assert document["trusted_tree_modified"] is False
    assert parent.read_text(encoding="utf-8") == "def solve(value): return value\n"


def test_proposal_runner_rejects_paths_outside_trusted_source_tree(tmp_path: Path) -> None:
    outside = tmp_path / "outside.py"
    outside.write_text("def solve(value): return value\n", encoding="utf-8")
    assert (
        propose_gemini_candidate.run(
            outside,
            "objective",
            tmp_path / "artifacts" / "candidate-proposals" / "candidate.json",
            repository_root=tmp_path,
        )
        == 2
    )
