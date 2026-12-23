from __future__ import annotations

import json
import subprocess
from pathlib import Path

from scripts.sync_twin_pair import copy_peer


def test_genesis_source_tree_is_snapshotted_with_exact_commit(tmp_path: Path):
    peer = tmp_path / "peer"
    source = peer / "src/aether_genesis/evolution.py"
    source.parent.mkdir(parents=True)
    source.write_text("class Engine: pass\n", encoding="utf-8")
    native = peer / "scripts/native_arena.py"
    native.parent.mkdir(parents=True)
    native.write_text("def run(): pass\n", encoding="utf-8")
    apply_script = peer / "scripts/twin_apply.py"
    apply_script.write_text("def apply(): pass\n", encoding="utf-8")
    (peer / "biome.json").write_text(
        json.dumps({"root": True, "linter": {"enabled": True}}),
        encoding="utf-8",
    )
    subprocess.run(["git", "init", "-q"], cwd=peer, check=True)
    subprocess.run(["git", "add", "-A"], cwd=peer, check=True)
    destination = tmp_path / "repo/twin_genesis"
    destination.parent.mkdir(parents=True)
    copy_peer(peer, destination, "b" * 40)
    manifest = json.loads((destination / "MANIFEST.json").read_text())
    assert manifest["source_commit"] == "b" * 40
    assert manifest["repository"] == "ecooorg/Aether_Genesis"
    assert (destination / "src/aether_genesis/evolution.py").is_file()
    assert (destination / "scripts/native_arena.py").is_file()
    assert (destination / "scripts/twin_apply.py").is_file()
    nested_biome = json.loads((destination / "biome.json").read_text())
    assert nested_biome["root"] is False
    assert json.loads((peer / "biome.json").read_text())["root"] is True
    biome_row = next(row for row in manifest["files"] if row["path"] == "biome.json")
    assert biome_row["bytes"] == (destination / "biome.json").stat().st_size
