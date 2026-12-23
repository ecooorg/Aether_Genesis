from __future__ import annotations

import hashlib
import json
from pathlib import Path

from scripts.siie.apply_tree_candidate import prepare


def test_candidate_is_materialized_without_mutating_twin(tmp_path: Path):
    twin = tmp_path / "twin_revers"
    source = twin / "aether/core/planner.py"
    source.parent.mkdir(parents=True)
    original = b"def plan(): return 1\n"
    source.write_bytes(original)
    parent = hashlib.sha256(original).hexdigest()
    parent_rows = [["aether/core/planner.py", parent]]
    tree_payload = json.dumps(parent_rows, separators=(",", ":")).encode()
    tree = hashlib.sha256(tree_payload).hexdigest()
    (twin / "MANIFEST.json").write_text(json.dumps({
        "schema": "arena-twin-manifest@1",
        "files": [{"path": "aether/core/planner.py", "bytes": len(original), "sha256": parent}],
        "repository": "ecooorg/Aether_Reverse", "source_commit": "a" * 40,
    }), encoding="utf-8")
    proposal = tmp_path / "proposal.json"
    new_content = "def plan(): return 2\\n"
    candidate_hash = hashlib.sha256(new_content.encode()).hexdigest()
    candidate_tree = hashlib.sha256(
        json.dumps([["aether/core/planner.py", candidate_hash]], separators=(",", ":")).encode()
    ).hexdigest()
    proposal.write_text(json.dumps({
        "schema": "sei-tree-candidate@1", "executor": "genesis", "target": "reverse",
        "twin": "twin_revers", "task_id": "SI-001", "package_id": "SIIE-1",
        "parent_tree_sha256": tree,
        "candidate_tree_sha256": candidate_tree,
        "changes": [{
            "operation": "update", "path": "aether/core/planner.py",
            "parent_sha256": parent, "content": "def plan(): return 2\n",
        }],
    }), encoding="utf-8")
    root = tmp_path / "artifacts/siie-candidates/SI-001"
    result = prepare(proposal, tmp_path, root, "genesis")
    assert result["status"] == "candidate_snapshot_prepared"
    assert source.read_bytes() == original
    assert (root / "aether/core/planner.py").read_text() == "def plan(): return 2\n"
    candidate_manifest = json.loads((root / "MANIFEST.json").read_text())
    assert candidate_manifest["candidate_executed"] is False
    assert candidate_manifest["parent_files"] == {"aether/core/planner.py": parent}
