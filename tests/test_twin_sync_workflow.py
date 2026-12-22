import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_genesis_twin_sync_writes_the_canonical_arena_target() -> None:
    workflow = (ROOT / ".github/workflows/twin-sync.yml").read_text(encoding="utf-8")
    assert 'Path("arena_target") / source' in workflow
    assert 'Path("arena_target/src/aether_genesis")' in workflow
    assert 'Path("arena_target/MANIFEST.json")' in workflow
    assert 'shutil.rmtree("twin"' not in workflow
    assert 'os.path.join("twin", f)' not in workflow

def test_genesis_twin_apply_rolls_back_the_canonical_arena_target() -> None:
    workflow = (ROOT / ".github/workflows/twin-apply.yml").read_text(encoding="utf-8")
    assert 'rollback_tree(Path("/tmp/twin-baseline"), Path("arena_target"))' in workflow
    assert 'rollback_tree(Path("/tmp/twin-baseline"), Path("twin"))' not in workflow
