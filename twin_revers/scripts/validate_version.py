#!/usr/bin/env python3
"""Validate Aether Reverse's canonical root VERSION against package metadata."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
version = (root / "VERSION").read_text(encoding="utf-8")
if not re.fullmatch(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)\n", version):
    raise SystemExit("VERSION must contain exactly one SemVer MAJOR.MINOR.PATCH value")
expected = version.strip()
package = json.loads((root / "package.json").read_text(encoding="utf-8"))
lock = json.loads((root / "package-lock.json").read_text(encoding="utf-8"))
server = json.loads((root / "server.json").read_text(encoding="utf-8"))
for label, value in (
    ("package.json", package.get("version")),
    ("package-lock.json", lock.get("version")),
    ("package-lock.json packages['']", lock.get("packages", {}).get("", {}).get("version")),
    ("server.json", server.get("version")),
):
    if value != expected:
        raise SystemExit(f"{label} version {value!r} does not match root VERSION {expected}")
source = (root / "src" / "core-version.ts").read_text(encoding="utf-8")
if f"VERSION = '{expected}'" not in source:
    raise SystemExit("src/core-version.ts does not match root VERSION")
print(f"Aether_Reverse version metadata valid: {expected}")
