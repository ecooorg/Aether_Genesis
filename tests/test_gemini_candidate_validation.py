from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

from scripts import validate_gemini_candidate


def _write_fixture(root: Path, source: str = "def solve(value):\n    return value + 1\n") -> Path:
    parent = root / "src" / "aether_genesis" / "parent.py"
    parent.parent.mkdir(parents=True)
    parent.write_text("def solve(value):\n    return value\n", encoding="utf-8")
    proposal_dir = root / "artifacts" / "candidate-proposals"
    proposal_dir.mkdir(parents=True)
    document = {
        "schema_version": 1,
        "status": "untrusted_proposal",
        "candidate_source": source,
        "candidate_sha256": hashlib.sha256(source.encode()).hexdigest(),
        "rationale": "A bounded candidate for human review.",
        "provenance": {
            "provider": "google-gemini",
            "model": "gemini-test",
            "key_slot": "GEMINI_API_KEY",
            "total_tokens": 42,
            "parent_path": "src/aether_genesis/parent.py",
            "parent_sha256": hashlib.sha256(parent.read_text().encode()).hexdigest(),
        },
        "execution_performed": False,
        "trusted_tree_modified": False,
        "promotion_performed": False,
    }
    path = proposal_dir / "proposal.json"
    path.write_text(json.dumps(document), encoding="utf-8")
    return path


def test_candidate_artifact_passes_static_review_without_execution(tmp_path: Path) -> None:
    path = _write_fixture(tmp_path)
    report = validate_gemini_candidate.validate(path, repository_root=tmp_path)
    assert report["status"] == "ready_for_independent_ai_review"
    assert report["checks"]["candidate_digest_matches"]
    assert report["checks"]["parent_digest_matches_current_source"]
    assert report["checks"]["source_code_executed"] is False


def test_candidate_artifact_detects_parent_drift_and_forbidden_constructs(
    tmp_path: Path,
) -> None:
    path = _write_fixture(
        tmp_path,
        "def solve(value):\n    return eval(value)\n",
    )
    parent = tmp_path / "src" / "aether_genesis" / "parent.py"
    parent.write_text("def solve(value):\n    return value + 10\n", encoding="utf-8")
    report = validate_gemini_candidate.validate(path, repository_root=tmp_path)
    assert report["status"] == "rejected_static_review"
    assert not report["checks"]["parent_digest_matches_current_source"]
    assert report["static_failures"] == ["only_allowlisted_builtin_calls"]


def test_candidate_artifact_rejects_digest_tampering(tmp_path: Path) -> None:
    path = _write_fixture(tmp_path)
    document = json.loads(path.read_text(encoding="utf-8"))
    document["candidate_source"] = "def solve(value): return value - 1"
    path.write_text(json.dumps(document), encoding="utf-8")
    try:
        validate_gemini_candidate.validate(path, repository_root=tmp_path)
    except ValueError as exc:
        assert "digest" in str(exc)
    else:
        raise AssertionError("candidate digest tampering was not rejected")


def test_candidate_artifact_rejects_paths_outside_the_proposal_namespace(
    tmp_path: Path,
) -> None:
    with pytest.raises(ValueError, match="under artifacts/candidate-proposals"):
        validate_gemini_candidate.validate(
            Path("README.md"), repository_root=tmp_path
        )


@pytest.mark.parametrize(
    "source",
    [
        "def solve(value):\\n    return (x for x in [1])\\n",
        "def solve(value):\\n    return value.gi_frame.f_builtins['__import__']\\n",
        "def solve(value):\\n    return getattr(value, 'x')\\n",
        "import os\\ndef solve(value):\\n    return value\\n",
        "def solve(value):\\n    return (lambda: value)()\\n",
    ],
)
def test_candidate_static_policy_rejects_non_allowlisted_ast(
    tmp_path: Path, source: str
) -> None:
    path = _write_fixture(tmp_path, source)
    report = validate_gemini_candidate.validate(path, repository_root=tmp_path)
    assert report["status"] == "rejected_static_review"
    assert report["static_failures"]
