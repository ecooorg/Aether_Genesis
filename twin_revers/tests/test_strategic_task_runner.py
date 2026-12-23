"""Task-aware SEI candidate synthesis tests; no candidate code is executed."""
import hashlib
import json
from pathlib import Path

import pytest

from scripts.strategic_task_runner import (
    TaskExecutionError,
    _parse_response,
    synthesize_one,
    synthesize_tree,
)


def fixture(tmp_path: Path):
    twin_root = tmp_path / "snapshots"
    twin = twin_root / "twin_revers"
    source = twin / "aether" / "core" / "planner.py"
    source.parent.mkdir(parents=True)
    original = "def plan(value):\n    return value + 1\n"
    source.write_text(original, encoding="utf-8")
    raw = original.encode("utf-8")
    manifest = {
        "files": [{
            "path": "aether/core/planner.py",
            "bytes": len(raw),
            "sha256": hashlib.sha256(raw).hexdigest(),
        }],
        "total_bytes": len(raw),
    }
    (twin / "MANIFEST.json").write_text(json.dumps(manifest), encoding="utf-8")
    task = {
        "id": "R-001",
        "title": "Improve planner boundary handling",
        "target": "reverse",
        "theme": "planning",
        "problem_statement": "The planner does not handle the boundary.",
        "hypothesis": "An explicit boundary check improves correctness.",
        "primary_design": "Update aether/core/planner.py.",
        "implementation_steps": ["Add a boundary guard."],
        "acceptance_criteria": ["Preserve valid input behavior."],
        "risks_and_constraints": ["Do not add imports."],
        "evidence": ["Relevant implementation surface: aether/core/planner.py."],
    }
    package = tmp_path / "package.json"
    package.write_text(json.dumps({
        "manifest": {"package_id": "test-package"},
        "items": [task],
    }), encoding="utf-8")
    return twin_root, package, source, original


def test_synthesize_one_emits_inert_pinned_patch(tmp_path):
    twin_root, package, source, original = fixture(tmp_path)
    def generate(prompt):
        assert isinstance(prompt, str)
        assert "Return JSON only with this shape" in prompt
        return (
            json.dumps({
                "rationale": "Add a safe lower-bound check.",
                "edits": [{"find": "return value + 1", "replace": "return max(0, value) + 1"}],
            }),
            {"requests": 1, "tokens": 20},
        )

    result = synthesize_one(
        package_path=package,
        twin_root=twin_root,
        output_root=tmp_path / "proposals",
        task_id="R-001",
        executor="reverse",
        generate=generate,
    )
    assert result["status"] == "proposal_generated"
    assert result["candidate_executed"] is False
    assert source.read_text(encoding="utf-8") == original
    patch = json.loads(Path(result["patch"]).read_text(encoding="utf-8"))
    assert patch["parent_sha256"] == hashlib.sha256(original.encode()).hexdigest()
    assert patch["trust"]["twin_modified"] is False


def test_synthesize_one_rejects_non_unique_edit(tmp_path):
    twin_root, package, _, _ = fixture(tmp_path)
    def generate(_prompt):
        return json.dumps({
            "rationale": "Ambiguous change.",
            "edits": [{"find": "value", "replace": "item"}],
        }), {"requests": 1}
    with pytest.raises(TaskExecutionError, match="not unique"):
        synthesize_one(
            package_path=package, twin_root=twin_root,
            output_root=tmp_path / "proposals", task_id="R-001",
            executor="reverse", generate=generate,
        )


def test_synthesize_one_abstains_when_source_path_is_not_pinned(tmp_path):
    twin_root, package, _, _ = fixture(tmp_path)
    document = json.loads(package.read_text(encoding="utf-8"))
    document["items"][0]["evidence"] = ["Relevant implementation surface: missing.py."]
    package.write_text(json.dumps(document), encoding="utf-8")
    with pytest.raises(TaskExecutionError, match="no pinned Python"):
        synthesize_one(
            package_path=package, twin_root=twin_root,
            output_root=tmp_path / "proposals", task_id="R-001",
            executor="reverse", generate=lambda _prompt: ("{}", {}),
        )


def test_parse_response_accepts_fenced_json_and_surrounding_text():
    payload = json.dumps({
        "rationale": "A bounded improvement.",
        "edits": [{"find": "old", "replace": "new"}],
    })
    rationale, edits = _parse_response(f"\`\`\`json\n{payload}\n\`\`\`")
    assert rationale == "A bounded improvement."
    assert edits == [{"find": "old", "replace": "new"}]

    rationale, edits = _parse_response(f"Model response:\n{payload}\nEnd.")
    assert rationale == "A bounded improvement."


def test_synthesize_tree_proposes_multi_file_architecture_change_without_mutation(tmp_path):
    twin_root, package, source, original = fixture(tmp_path)
    parent_sha = hashlib.sha256(original.encode()).hexdigest()
    new_content = "def helper(value):\\n    return value * 2\\n"

    def generate(prompt):
        assert "broad architectural and multi-file changes" in prompt
        return json.dumps({
            "rationale": "Separate a helper and update the planner.",
            "changes": [
                {
                    "operation": "update",
                    "path": "aether/core/planner.py",
                    "parent_sha256": parent_sha,
                    "content": "def plan(value):\\n    return value + 2\\n",
                },
                {
                    "operation": "create",
                    "path": "aether/core/new_helper.py",
                    "parent_sha256": None,
                    "content": new_content,
                },
            ],
        }), {"requests": 1, "tokens": 90}

    result = synthesize_tree(
        package_path=package, twin_root=twin_root,
        output_root=tmp_path / "tree-proposals", task_id="R-001",
        executor="reverse", generate=generate,
    )
    patch = json.loads(Path(result["patch"]).read_text(encoding="utf-8"))
    assert result["status"] == "tree_proposal_generated"
    assert result["changed_files"] == 2
    assert patch["schema"] == "sei-tree-candidate@1"
    assert patch["trust"]["candidate_executed"] is False
    assert patch["trust"]["twin_modified"] is False
    assert source.read_text(encoding="utf-8") == original
    assert not (source.parent / "new_helper.py").exists()


def test_synthesize_tree_rejects_path_traversal(tmp_path):
    twin_root, package, _, original = fixture(tmp_path)
    parent_sha = hashlib.sha256(original.encode()).hexdigest()

    def generate(_prompt):
        return json.dumps({
            "rationale": "Unsafe attempt.",
            "changes": [{
                "operation": "update",
                "path": "../outside.py",
                "parent_sha256": parent_sha,
                "content": "unsafe = True\\n",
            }],
        }), {"requests": 1}

    with pytest.raises(TaskExecutionError, match="candidate_path_outside"):
        synthesize_tree(
            package_path=package, twin_root=twin_root,
            output_root=tmp_path / "tree-proposals", task_id="R-001",
            executor="reverse", generate=generate,
        )


def test_synthesize_tree_respects_small_context_budget(tmp_path, monkeypatch):
    import scripts.strategic_task_runner as runner

    twin_root, package, source, original = fixture(tmp_path)
    extra = source.parent / "extra.py"
    extra_content = "x = 1\n" * 8
    extra.write_text(extra_content, encoding="utf-8")
    manifest_path = source.parent.parent.parent / "MANIFEST.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    extra_raw = extra_content.encode("utf-8")
    manifest["files"].append({
        "path": "aether/core/extra.py",
        "bytes": len(extra_raw),
        "sha256": hashlib.sha256(extra_raw).hexdigest(),
    })
    manifest["total_bytes"] += len(extra_raw)
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    parent_sha = hashlib.sha256(original.encode()).hexdigest()
    monkeypatch.setattr(runner, "TREE_MAX_CONTEXT_BYTES", len(original.encode()) + 1)
    captured = []

    def generate(prompt):
        captured.append(prompt)
        return json.dumps({
            "rationale": "Bounded context test.",
            "changes": [{
                "operation": "update",
                "path": "aether/core/planner.py",
                "parent_sha256": parent_sha,
                "content": original.replace("value + 1", "value + 2"),
            }],
        }), {"requests": 1, "tokens": 10}

    runner.synthesize_tree(
        package_path=package,
        twin_root=twin_root,
        output_root=tmp_path / "bounded-proposals",
        task_id="R-001",
        executor="reverse",
        generate=generate,
    )
    context = captured[0].split("TREE BEGIN\n", 1)[1].split("\nTREE END", 1)[0]
    assert "FILE aether/core/planner.py" in context
    assert "FILE aether/core/extra.py" not in context
