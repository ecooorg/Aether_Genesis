#!/usr/bin/env python3
"""Validate Genesis root VERSION and its build-time single-source contract."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
raw = (ROOT / "VERSION").read_text(encoding="utf-8")
if not re.fullmatch(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\n", raw):
    raise SystemExit("VERSION must contain exactly one SemVer MAJOR.MINOR.PATCH value")
project = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
if (
    'dynamic = ["version"]' not in project
    or '[tool.hatch.version]\npath = "VERSION"' not in project
):
    raise SystemExit("Hatchling must read package version directly from root VERSION")
if "__version__" in (ROOT / "src/aether_genesis/__init__.py").read_text(encoding="utf-8"):
    raise SystemExit("Genesis source must not define a duplicate __version__")
for retired in ("VERSION_CYCLE", "VERSION_CYCLES.json", "scripts/release_version.py"):
    if (ROOT / retired).exists():
        raise SystemExit(f"retired version mechanism remains active: {retired}")
print(f"Aether_Genesis VERSION valid: {raw.strip()}")
