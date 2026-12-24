"""Apply one owner-defined version cycle using root VERSION as the sole source."""

from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

_VERSION = re.compile(r"^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$")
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

    version_path = root / "VERSION"
    current = version_path.read_text(encoding="utf-8").strip()
    if not _VERSION.fullmatch(current):
        raise ValueError("root VERSION is missing or invalid")
    cycles_path = root / "VERSION_CYCLES.json"
    cycles = json.loads(cycles_path.read_text(encoding="utf-8")) if cycles_path.exists() else []
    if not isinstance(cycles, list):
        raise ValueError("VERSION_CYCLES.json must contain a JSON array")
    if any(item.get("cycle_id") == values["cycle_id"] for item in cycles):
        return None
    if not cycles or cycles[-1].get("version") != current:
        raise ValueError("root VERSION must match the last VERSION_CYCLES.json record")

    pyproject = root / "pyproject.toml"
    package_init = root / "src/aether_genesis/__init__.py"
    project_text = pyproject.read_text(encoding="utf-8")
    init_text = package_init.read_text(encoding="utf-8")
    current_match = re.search(r'^version = "([^"]+)"$', project_text, re.MULTILINE)
    init_match = re.search(r'^__version__ = "([^"]+)"$', init_text, re.MULTILINE)
    if current_match is None or init_match is None:
        raise ValueError("derived project version declarations are missing")
    if current_match.group(1) != current or init_match.group(1) != current:
        raise ValueError("derived versions do not match root VERSION")

    version = bump_semver(current, values["bump"])
    date = datetime.now(ZoneInfo("Europe/Zurich")).date().isoformat()
    version_path.write_text(version + "\n", encoding="utf-8")
    pyproject.write_text(
        project_text[: current_match.start(1)] + version + project_text[current_match.end(1) :],
        encoding="utf-8",
    )
    init_text = init_text[: init_match.start(1)] + version + init_text[init_match.end(1) :]
    package_init.write_text(init_text, encoding="utf-8")
    cycles.append(
        {"cycle_id": values["cycle_id"], "version": version, "date": date, "bump": values["bump"]}
    )
    cycles_path.write_text(json.dumps(cycles, indent=2) + "\n", encoding="utf-8")
    return version


if __name__ == "__main__":
    release = apply_cycle(Path(__file__).resolve().parents[1])
    print(f"Version updated to {release}" if release else "Cycle already versioned; no-op.")
