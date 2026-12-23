from __future__ import annotations

import difflib
import hashlib
import json
from types import SimpleNamespace

from aether.core import evolution


def test_reverse_project_evolution_evaluates_isolated_whole_twin(tmp_path, monkeypatch):
    twin = tmp_path / "twin"
    twin.mkdir()
    (twin / "module.py").write_text("VALUE = 1\n", encoding="utf-8")
    (twin / "nested").mkdir()
    (twin / "nested" / "other.py").write_text("OTHER = 3\n", encoding="utf-8")
    files = []
    for item in sorted(twin.rglob("*.py")):
        data = item.read_bytes()
        files.append({
            "path": item.relative_to(twin).as_posix(),
            "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
        })
    (twin / "MANIFEST.json").write_text(
        json.dumps({"files": files, "total_bytes": sum(row["bytes"] for row in files)}),
        encoding="utf-8",
    )
    original = (twin / "module.py").read_text(encoding="utf-8")

    def fake_generate(target, hypothesis, source, generate):
        assert target == "module.py"
        return {
            "patch": (
                "--- a/module.py\n+++ b/module.py\n@@ -1 +1 @@\n"
                "-VALUE = 1\n+VALUE = 2\n"
            ),
            "attempts": 1,
            "repair_categories": [],
        }

    monkeypatch.setattr(evolution, "generate_candidate_patch", fake_generate)
    def evaluate(tree):
        value = (tree / "module.py").read_text(encoding="utf-8")
        return {"ok": True, "accepted": "VALUE = 2" in value}

    result = evolution.run_project_evolution(
        SimpleNamespace(model_dump=lambda: {"target_component": "module.py"}),
        {"approved": True, "approval_score": 1.0},
        twin,
        evaluate_tree=evaluate,
        max_files=2,
        candidate_output_dir=tmp_path / "candidate-output",
    )
    assert result["status"] == "completed"
    assert result["candidate_count"] == 2
    assert list((tmp_path / "candidate-output").glob("candidate-*"))
    assert any(row["accepted"] for row in result["results"])
    assert (twin / "module.py").read_text(encoding="utf-8") == original




def test_priority_target_is_selected_first_within_default_size_cap(tmp_path, monkeypatch):
    twin = tmp_path / "twin"
    target_path = "src/aether_genesis/parent_selection.py"
    target = twin / target_path
    target.parent.mkdir(parents=True)
    original = "VALUE = 1\n" + "# selector\n" * 20
    target.write_text(original, encoding="utf-8")
    (twin / "small.py").write_text("SMALL = 1\n", encoding="utf-8")
    large = twin / "src/aether_genesis/evolution.py"
    large.write_text("# large source\n" * 6000, encoding="utf-8")
    assert large.stat().st_size > 50_000
    files = []
    for item in sorted(twin.rglob("*.py")):
        data = item.read_bytes()
        files.append({
            "path": item.relative_to(twin).as_posix(),
            "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
        })
    (twin / "MANIFEST.json").write_text(
        json.dumps({"files": files, "total_bytes": sum(row["bytes"] for row in files)}),
        encoding="utf-8",
    )

    def fake_generate(target, hypothesis, source, generate):
        assert target == target_path
        updated = source.replace("VALUE = 1\n", "VALUE = 2\n", 1)
        patch = "".join(difflib.unified_diff(
            source.splitlines(keepends=True),
            updated.splitlines(keepends=True),
            fromfile=f"a/{target_path}",
            tofile=f"b/{target_path}",
            n=3,
        ))
        return {"patch": patch, "attempts": 1, "repair_categories": []}

    monkeypatch.setattr(evolution, "generate_candidate_patch", fake_generate)
    result = evolution.run_project_evolution(
        SimpleNamespace(model_dump=lambda: {"target_component": target_path}),
        {"approved": True, "approval_score": 1.0},
        twin,
        evaluate_tree=lambda tree: {
            "ok": True,
            "accepted": (tree / target_path).read_text(encoding="utf-8").startswith("VALUE = 2\n"),
        },
        max_files=1,
    )
    assert result["status"] == "completed"
    assert result["candidate_count"] == 1
    assert result["results"][0]["target"] == target_path
    assert result["results"][0]["accepted"] is True
    assert target.read_text(encoding="utf-8") == original

def test_reverse_project_evolution_rejects_non_twin_and_symlink(tmp_path):
    not_twin = tmp_path / "project"
    not_twin.mkdir()
    assert evolution.run_project_evolution(
        SimpleNamespace(model_dump=lambda: {}),
        {"approved": True, "approval_score": 1.0},
        not_twin, evaluate_tree=lambda _: {"ok": True},
    )["status"] == "rejected_target"

    twin = tmp_path / "twin"
    twin.mkdir()
    outside = tmp_path / "outside.py"
    outside.write_text("VALUE = 1\n", encoding="utf-8")
    (twin / "escape.py").symlink_to(outside)
    result = evolution.run_project_evolution(
        SimpleNamespace(model_dump=lambda: {}),
        {"approved": True, "approval_score": 1.0},
        twin, evaluate_tree=lambda _: {"ok": True},
    )
    assert result["status"] == "rejected_target"
    assert "symlink" in result["reason"]



def test_reverse_engine_accepts_disposable_self_copy_without_touching_live_root(tmp_path, monkeypatch):
    self_copy = tmp_path / "reverse-self-copy"
    self_copy.mkdir()
    source = self_copy / "module.py"
    source.write_text("VALUE = 1\n", encoding="utf-8")
    data = source.read_bytes()
    (self_copy / "MANIFEST.json").write_text(
        json.dumps({
            "files": [{
                "path": "module.py",
                "bytes": len(data),
                "sha256": hashlib.sha256(data).hexdigest(),
            }],
            "total_bytes": len(data),
        }),
        encoding="utf-8",
    )

    def fake_generate(target, hypothesis, source_text, generate):
        return {
            "patch": (
                "--- a/module.py\n+++ b/module.py\n@@ -1 +1 @@\n"
                "-VALUE = 1\n+VALUE = 2\n"
            ),
            "attempts": 1,
            "repair_categories": [],
        }

    monkeypatch.setattr(evolution, "generate_candidate_patch", fake_generate)
    result = evolution.run_project_evolution(
        SimpleNamespace(model_dump=lambda: {"target_component": "project-tree"}),
        {"approved": True, "approval_score": 1.0},
        self_copy,
        evaluate_tree=lambda tree: {
            "ok": True,
            "accepted": "VALUE = 2" in (tree / "module.py").read_text(encoding="utf-8"),
        },
        max_files=1,
    )
    assert result["status"] == "completed"
    assert result["results"][0]["accepted"] is True
    assert source.read_text(encoding="utf-8") == "VALUE = 1\n"
