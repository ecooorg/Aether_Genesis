from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / ".github/workflows"


def test_legacy_workflows_are_archived_and_pair_sync_is_canonical() -> None:
    for name in ("twin-sync", "twin-apply", "arena-patch"):
        assert not (WORKFLOWS / f"{name}.yml").exists(), name
    pair_workflow = (WORKFLOWS / "twin-pair-sync.yml").read_text(encoding="utf-8")
    assert "scripts/sync_twin_pair.py" in pair_workflow
    assert "python -m compileall -q twin_genesis twin_revers" in pair_workflow
