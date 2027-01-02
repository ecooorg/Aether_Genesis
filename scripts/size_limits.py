#!/usr/bin/env python3
"""Fail when the tracked files of this repository are too large (limits: Shared Core, C2).

Published by ecooorg/Aether (mirror-assets/size_limits.py); edit it there, not in a mirror.
"""
import subprocess
import sys
from pathlib import Path

TREE, ONE = 50 * 2**20, 50 * 2**20  # bytes: all files of the repository, and a single one


def faults(root: Path, tree: int = TREE, one: int = ONE) -> list[str]:
    names = subprocess.check_output(["git", "-C", str(root), "ls-files", "-z"], text=True).split("\0")
    sizes = {name: (root / name).lstat().st_size for name in names if name and (root / name).is_file()}
    found = [f"{name}: {size} bytes, one file may have {one}" for name, size in sizes.items() if size > one]
    if not sizes:
        found.append("no tracked file was found: nothing was measured")
    if sum(sizes.values()) > tree:
        found.append(f"all files together: {sum(sizes.values())} bytes, the limit is {tree}")
    return found


def main() -> int:
    found = faults(Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve())
    print("\n".join(found) if found else "The tracked files are within the limits.")
    return 1 if found else 0


if __name__ == "__main__":
    raise SystemExit(main())
