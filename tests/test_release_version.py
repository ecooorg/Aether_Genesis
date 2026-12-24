from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest

from scripts.release_version import apply_cycle, bump_semver


def test_semver_bump_rules() -> None:
    assert bump_semver("1.0.0", "patch") == "1.0.1"
    assert bump_semver("1.0.9", "minor") == "1.1.0"
    assert bump_semver("1.9.9", "major") == "2.0.0"
    with pytest.raises(ValueError):
        bump_semver("1.0", "patch")


def test_release_cycle_updates_canonical_and_derived_versions_once(tmp_path: Path) -> None:
    (tmp_path / "scripts").mkdir()
    (tmp_path / "src/aether_genesis").mkdir(parents=True)
    (tmp_path / "VERSION").write_text("1.0.0\n")
    (tmp_path / "pyproject.toml").write_text('[project]\nversion = "1.0.0"\n')
    (tmp_path / "src/aether_genesis/__init__.py").write_text('__version__ = "1.0.0"\n')
    (tmp_path / "VERSION_CYCLE").write_text("cycle_id=cycle-test-001\nbump=patch\n")
    (tmp_path / "VERSION_CYCLES.json").write_text('[{"cycle_id":"baseline","version":"1.0.0"}]\n')
    subprocess.run(["git", "init"], cwd=tmp_path, check=True, capture_output=True)

    assert apply_cycle(tmp_path) == "1.0.1"
    assert (tmp_path / "VERSION").read_text() == "1.0.1\n"
    assert 'version = "1.0.1"' in (tmp_path / "pyproject.toml").read_text()
    assert '__version__ = "1.0.1"' in (tmp_path / "src/aether_genesis/__init__.py").read_text()
    cycles = json.loads((tmp_path / "VERSION_CYCLES.json").read_text())
    assert cycles[-1]["cycle_id"] == "cycle-test-001"
    assert not (tmp_path / "CHANGELOG.md").exists()
    assert apply_cycle(tmp_path) is None


def test_release_cycle_rejects_inconsistent_derived_versions(tmp_path: Path) -> None:
    (tmp_path / "src/aether_genesis").mkdir(parents=True)
    (tmp_path / "VERSION").write_text("1.0.0\n")
    (tmp_path / "pyproject.toml").write_text('[project]\nversion = "1.0.0"\n')
    (tmp_path / "src/aether_genesis/__init__.py").write_text('__version__ = "1.1.0"\n')
    (tmp_path / "VERSION_CYCLE").write_text("cycle_id=cycle-test-002\nbump=patch\n")
    (tmp_path / "VERSION_CYCLES.json").write_text('[{"cycle_id":"baseline","version":"1.0.0"}]\n')
    with pytest.raises(ValueError, match="derived versions"):
        apply_cycle(tmp_path)
