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


def test_arena_target_manifest_and_isolated_selector_import() -> None:
    manifest = json.loads((ROOT / "arena_target/MANIFEST.json").read_text(encoding="utf-8"))
    total = 0
    for row in manifest["files"]:
        data = (ROOT / "arena_target" / row["path"]).read_bytes()
        assert len(data) == row["bytes"]
        assert hashlib.sha256(data).hexdigest() == row["sha256"]
        total += len(data)
    assert total == manifest["total_bytes"]
    assert len(manifest["source_commit"]) == 40

    result = subprocess.run(
        [
            sys.executable,
            "-I",
            "-B",
            "-c",
            "import sys; sys.path.insert(0, 'arena_target/src'); "
            "from aether_genesis import evolution; "
            "assert evolution.ParentSelector().novelty_weight == 0.25",
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
