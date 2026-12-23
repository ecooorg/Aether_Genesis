from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_legacy_twin_sync_workflow_is_retired_and_pair_sync_is_canonical() -> None:
    workflow = (ROOT / ".github/workflows/twin-sync.yml").read_text(encoding="utf-8")
    pair_workflow = (ROOT / ".github/workflows/twin-pair-sync.yml").read_text(encoding="utf-8")
    arena_workflow = (ROOT / ".github/workflows/arena-patch.yml").read_text(encoding="utf-8")
    assert "RETIRED" in workflow
    assert "workflow_dispatch" in workflow
    assert "arena_target" in workflow
    assert "RETIRED" in arena_workflow
    assert "workflow_dispatch" in arena_workflow
    assert "sparse-checkout" not in arena_workflow
    assert "scripts/sync_twin_pair.py" in pair_workflow
    assert "python -m compileall -q twin_genesis twin_revers" in pair_workflow


def test_legacy_twin_apply_workflow_is_retired() -> None:
    workflow = (ROOT / ".github/workflows/twin-apply.yml").read_text(encoding="utf-8")
    assert "RETIRED" in workflow
    assert "workflow_dispatch" in workflow
    assert "arena_target" in workflow
    assert "rollback_tree" not in workflow
