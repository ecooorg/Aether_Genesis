"""Apply one idempotent semantic-version bump for a completed change cycle."""

from __future__ import annotations

import json
import re
import subprocess
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

_VERSION = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")
_CYCLE_KEY = re.compile(r"^(cycle_id|bump)=([A-Za-z0-9._-]+)$")


def bump_semver(version: str, bump: str) -> str:
    match = _VERSION.fullmatch(version)
    if match is None or bump not in {"patch", "minor", "major"}:
        raise ValueError("invalid semantic version or bump type")
    major, minor, patch = map(int, match.groups())
    if bump == "major":
        return f"{major + 1}.0.0"
    if bump == "minor":
        return f"{major}.{minor + 1}.0"
    return f"{major}.{minor}.{patch + 1}"


def apply_cycle(root: Path) -> str | None:
    marker = root / "VERSION_CYCLE"
    values: dict[str, str] = {}
    for line in marker.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        match = _CYCLE_KEY.fullmatch(line.strip())
        if match is None:
            raise ValueError(f"invalid VERSION_CYCLE line: {line}")
        values[match.group(1)] = match.group(2)
    if set(values) != {"cycle_id", "bump"}:
        raise ValueError("VERSION_CYCLE must define cycle_id and bump")
    cycles_path = root / "VERSION_CYCLES.json"
    cycles = json.loads(cycles_path.read_text(encoding="utf-8")) if cycles_path.exists() else []
    if not isinstance(cycles, list):
        raise ValueError("VERSION_CYCLES.json must contain a JSON array")
    if any(item.get("cycle_id") == values["cycle_id"] for item in cycles):
        return None

    pyproject = root / "pyproject.toml"
    package_init = root / "src/aether_genesis/__init__.py"
    project_text = pyproject.read_text(encoding="utf-8")
    init_text = package_init.read_text(encoding="utf-8")
    current_match = re.search(r'^version = "([^"]+)"$', project_text, re.MULTILINE)
    init_match = re.search(r'^__version__ = "([^"]+)"$', init_text, re.MULTILINE)
    if current_match is None or init_match is None:
        raise ValueError("project version declarations are missing")
    if current_match.group(1) != init_match.group(1):
        raise ValueError("pyproject and package versions are inconsistent")
    version = bump_semver(current_match.group(1), values["bump"])
    if subprocess.run(
        ["git", "tag", "--list", f"v{version}"],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip():
        raise ValueError(f"release tag v{version} already exists")

    date = datetime.now(ZoneInfo("Europe/Zurich")).date().isoformat()
    pyproject.write_text(
        project_text[: current_match.start(1)] + version + project_text[current_match.end(1) :],
        encoding="utf-8",
    )
    init_text = init_text[: init_match.start(1)] + version + init_text[init_match.end(1) :]
    package_init.write_text(init_text, encoding="utf-8")
    cycles.append(
        {
            "cycle_id": values["cycle_id"],
            "version": version,
            "date": date,
            "bump": values["bump"],
        }
    )
    cycles_path.write_text(json.dumps(cycles, indent=2) + "\n", encoding="utf-8")
    changelog = root / "CHANGELOG.md"
    old_log = changelog.read_text(encoding="utf-8") if changelog.exists() else "# Changelog\n"
    entry = f"## [{version}] - {date}\n\n- Completed change cycle: `{values['cycle_id']}`.\n\n"
    changelog.write_text(
        old_log.replace("# Changelog\n", "# Changelog\n\n" + entry, 1), encoding="utf-8"
    )
    return version


if __name__ == "__main__":
    release = apply_cycle(Path(__file__).resolve().parents[1])
    print(f"Created release v{release}" if release else "Cycle already versioned; no-op.")
