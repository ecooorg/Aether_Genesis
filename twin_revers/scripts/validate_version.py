#!/usr/bin/env python3
"""Validate root VERSION and reject duplicate product-version fields."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
raw = (ROOT / "VERSION").read_text(encoding="utf-8")
if not re.fullmatch(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\n", raw):
    raise SystemExit("VERSION must contain exactly one SemVer MAJOR.MINOR.PATCH value")
package = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
for name in ("package.json", "server.json"):
    data = json.loads((ROOT / name).read_text(encoding="utf-8"))
    if "version" in data:
        raise SystemExit(f"{name} must not define a product version; read root VERSION instead")
lock = json.loads((ROOT / "package-lock.json").read_text(encoding="utf-8"))
if "version" in lock or "version" in lock.get("packages", {}).get("", {}):
    raise SystemExit("package-lock.json must not define the root product version")
if (ROOT / "src" / "core-version.ts").exists():
    raise SystemExit("src/core-version.ts is retired; runtime code must read root VERSION")
pack_script = ROOT / "scripts" / "pack.mjs"
if not pack_script.is_file() or "VERSION" not in pack_script.read_text(encoding="utf-8"):
    raise SystemExit("npm package artifact must derive its temporary version from root VERSION")
if package.get("scripts", {}).get("pack") != "node scripts/pack.mjs":
    raise SystemExit("npm pack must use the VERSION-derived wrapper")
print(f"Aether_Reverse VERSION valid: {raw.strip()}")
