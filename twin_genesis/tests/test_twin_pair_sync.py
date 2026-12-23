from __future__ import annotations

import json
import subprocess
from pathlib import Path

from scripts.sync_twin_pair import copy_peer


def test_peer_source_tree_is_snapshotted_with_exact_commit(tmp_path: Path):
    peer = tmp_path / "peer"
    source = peer / "aether/core/planner.py"
    source.parent.mkdir(parents=True)
    source.write_text("def plan(): return 1\n", encoding="utf-8")
    apply_script = peer / "scripts/twin_apply.py"
    apply_script.parent.mkdir(parents=True)
    apply_script.write_text("from aether import core\n", encoding="utf-8")
    subprocess.run(["git", "-C", str(peer), "init", "-q"], check=True)
    subprocess.run(["git", "-C", str(peer), "add", "-A"], check=True)
    subprocess.run(
        [
            "git", "-C", str(peer), "-c", "user.name=Test", "-c",
            "user.email=test@example.com", "commit", "-m", "fixture",
        ],
        check=True,
        capture_output=True,
    )
    destination = tmp_path / "repo" / "twin_revers"
    copy_peer(
        peer, "twin_revers", destination, "ecooorg/Aether_Reverse", "a" * 40,
    )
    manifest = json.loads((destination / "MANIFEST.json").read_text())
    assert manifest["source_commit"] == "a" * 40
    assert manifest["repository"] == "ecooorg/Aether_Reverse"
    assert (destination / "aether/core/planner.py").read_text() == source.read_text()
    assert (destination / "scripts/twin_apply.py").is_file()

