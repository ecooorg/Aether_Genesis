from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_legacy_arena_target_workflows_are_manual_noops():
    for name in ("twin-sync.yml", "twin-apply.yml", "aether_arena_patch.yml"):
        workflow = (ROOT / ".github/workflows" / name).read_text(encoding="utf-8")
        assert "RETIRED: arena_target workflow" in workflow
        assert "workflow_dispatch:" in workflow
        assert "schedule:" not in workflow
        assert "repository_dispatch:" not in workflow
        assert "twin-pair-sync.yml" in workflow


def test_twin_apply_requires_an_explicit_canonical_twin():
    script = (ROOT / "scripts/twin_apply.py").read_text(encoding="utf-8")
    assert 'choices=[Path("twin_genesis"), Path("twin_revers")]' in script
    assert 'default=Path("arena_target")' not in script
