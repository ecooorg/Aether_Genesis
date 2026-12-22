import hashlib
import json
from pathlib import Path

from scripts import twin_apply


def _twin(tmp: Path) -> Path:
    twin = tmp / "twin"
    (twin / "m").mkdir(parents=True)
    body = "PRIOR = 1\n"
    (twin / "m/a.py").write_text(body)
    manifest = {
        "files": [
            {
                "path": "m/a.py",
                "bytes": len(body),
                "sha256": hashlib.sha256(body.encode()).hexdigest(),
            }
        ]
    }
    (twin / "MANIFEST.json").write_text(json.dumps(manifest))
    return twin


def _data(tmp: Path, patches: dict, results: dict) -> Path:
    data = tmp / "data"
    (data / "arena/results").mkdir(parents=True)
    (data / "arena/patches/S1").mkdir(parents=True)
    for name, patch in patches.items():
        (data / "arena/patches/S1" / name).write_text(json.dumps(patch))
    result = {
        "schema": "arena-result@1",
        "family": "reverse",
        "evaluator_revision": "a" * 40,
        "evaluator_version": "0.14.11",
        "patches": results,
    }
    (data / "arena/results/round-reverse-S1.json").write_text(json.dumps(result))
    return data


def _patch(new: str) -> dict:
    edit = {"path": "m/a.py", "find": "PRIOR = 1", "replace": f"PRIOR = {new}"}
    return {"schema": "arena-patch@1", "twin": "aether_reverse", "edits": [edit]}


def test_applies_only_the_best_accepted_patch_once(tmp_path):
    twin = _twin(tmp_path)
    data = _data(
        tmp_path,
        {"a.json": _patch("2"), "b.json": _patch("3"), "c.json": _patch("9")},
        {
            "a.json": {"accepted": True, "gain_round": 0.1},
            "b.json": {"accepted": True, "gain_round": 0.2},
            "c.json": {"accepted": False, "gain_round": 0.9},
        },
    )
    assert twin_apply.run("reverse", data, twin) == ["applied S1/b.json"]
    assert (twin / "m/a.py").read_text() == "PRIOR = 3\n"
    manifest = json.loads((twin / "MANIFEST.json").read_text())
    assert manifest["files"][0]["sha256"] == hashlib.sha256(b"PRIOR = 3\n").hexdigest()
    state = json.loads((twin / "APPLIED.json").read_text())
    receipt = state["rounds"]["S1"]
    patch_bytes = (data / "arena" / "patches" / "S1" / "b.json").read_bytes()
    result_bytes = (data / "arena" / "results" / "round-reverse-S1.json").read_bytes()
    assert receipt["patch_sha256"] == hashlib.sha256(patch_bytes).hexdigest()
    assert receipt["lab_result_sha256"] == hashlib.sha256(result_bytes).hexdigest()
    assert len(receipt["baseline_tree_sha256"]) == 64
    assert len(receipt["resulting_tree_sha256"]) == 64
    assert receipt["evaluator_revision"] == "a" * 40
    assert receipt["evaluator_version"] == "0.14.11"
    assert receipt["tree_digest_schema"] == "aether-tree-sha256@1"
    assert twin_apply.run("reverse", data, twin) == []


def test_broken_patch_is_skipped_and_never_retried(tmp_path):
    twin = _twin(tmp_path)
    broken = _patch("(")
    data = _data(tmp_path, {"a.json": broken}, {"a.json": {"accepted": True, "gain_round": 0.1}})
    assert twin_apply.run("reverse", data, twin) == []
    state = json.loads((twin / "APPLIED.json").read_text())
    assert state["rounds"]["S1"]["outcome"] == "skipped"
    assert (twin / "m/a.py").read_text() == "PRIOR = 1\n"

def test_missing_lab_evaluator_provenance_fails_closed(tmp_path):
    twin = _twin(tmp_path)
    data = _data(
        tmp_path,
        {"a.json": _patch("2")},
        {"a.json": {"accepted": True, "gain_round": 0.1}},
    )
    result_path = data / "arena" / "results" / "round-reverse-S1.json"
    result = json.loads(result_path.read_text())
    result.pop("evaluator_revision", None)
    result_path.write_text(json.dumps(result))
    assert twin_apply.run("reverse", data, twin) == []
    state = json.loads((twin / "APPLIED.json").read_text())
    assert state["rounds"]["S1"]["outcome"] == "missing_evaluator_provenance"
    assert state["rounds"]["S1"]["lab_result_sha256"] == hashlib.sha256(result_path.read_bytes()).hexdigest()
    assert (twin / "m/a.py").read_text() == "PRIOR = 1\\n"


def test_workflow_binds_lab_postcheck_to_applied_receipt():
    workflow_path = Path(__file__).resolve().parents[1] / ".github" / "workflows" / "twin-apply.yml"
    workflow = workflow_path.read_text(encoding="utf-8")
    assert "Bind the Lab post-check to the APPLIED.json receiver receipt" in workflow
    assert 'lab_postcheck_sha256' in workflow
    assert 'pyproject.toml' in workflow
    assert 'polygon/__init__.py' in workflow

def test_receiver_tree_digest_excludes_its_own_applied_receipt(tmp_path):
    twin = _twin(tmp_path)
    before = twin_apply.tree_digest(twin)
    (twin / "APPLIED.json").write_text('{"rounds": {}}\\n', encoding="utf-8")
    assert twin_apply.tree_digest(twin) == before
