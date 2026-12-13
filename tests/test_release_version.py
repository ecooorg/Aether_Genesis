from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest

from scripts.release_version import apply_cycle, bump_semver


def test_semver_bump_rules() -> None:
    assert bump_semver("0.1.0", "patch") == "0.1.1"
    assert bump_semver("0.1.9", "minor") == "0.2.0"
    assert bump_semver("0.9.9", "major") == "1.0.0"
    with pytest.raises(ValueError):
        bump_semver("0.1", "patch")


def test_release_cycle_updates_all_version_sources_once(tmp_path: Path) -> None:
    (tmp_path / "scripts").mkdir()
    (tmp_path / "src/aether_genesis").mkdir(parents=True)
    (tmp_path / "pyproject.toml").write_text('[project]\nversion = "0.1.0"\n')
    (tmp_path / "src/aether_genesis/__init__.py").write_text('__version__ = "0.1.0"\n')
    (tmp_path / "VERSION_CYCLE").write_text(
        "cycle_id=cycle-test-001\nbump=patch\n"
    )
    (tmp_path / "VERSION_CYCLES.json").write_text("[]\n")
    (tmp_path / "CHANGELOG.md").write_text("# Changelog\n")
    subprocess.run(["git", "init"], cwd=tmp_path, check=True, capture_output=True)
    subprocess.run(["git", "config", "user.email", "ci@example.invalid"], cwd=tmp_path, check=True)
    subprocess.run(["git", "config", "user.name", "CI"], cwd=tmp_path, check=True)

    assert apply_cycle(tmp_path) == "0.1.1"
    assert 'version = "0.1.1"' in (tmp_path / "pyproject.toml").read_text()
    assert '__version__ = "0.1.1"' in (
        tmp_path / "src/aether_genesis/__init__.py"
    ).read_text()
    cycles = json.loads((tmp_path / "VERSION_CYCLES.json").read_text())
    assert cycles[0]["cycle_id"] == "cycle-test-001"
    assert apply_cycle(tmp_path) is None


def test_release_cycle_rejects_inconsistent_versions(tmp_path: Path) -> None:
    (tmp_path / "src/aether_genesis").mkdir(parents=True)
    (tmp_path / "pyproject.toml").write_text('[project]\nversion = "0.1.0"\n')
    (tmp_path / "src/aether_genesis/__init__.py").write_text('__version__ = "0.2.0"\n')
    (tmp_path / "VERSION_CYCLE").write_text(
        "cycle_id=cycle-test-002\nbump=patch\n"
    )
    (tmp_path / "VERSION_CYCLES.json").write_text("[]\n")
    subprocess.run(["git", "init"], cwd=tmp_path, check=True, capture_output=True)
    with pytest.raises(ValueError, match="inconsistent"):
        apply_cycle(tmp_path)
