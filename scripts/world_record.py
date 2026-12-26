#!/usr/bin/env python3
"""Records one verified session of the united agent in this repository's half.

    python scripts/world_record.py --half genesis --sealed <folder> [--root .]

Takes only this half's memory and journal row. Refuses a changed seal, a session out of order, and
a session that ran with another version of ``champion/``. Recording the same session twice changes
nothing, so an interrupted record can be repeated. Loads no agent code.
Published from ecooorg/Aether, ``mirror-assets/``.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

HALVES = ("genesis", "reverse")


class Refused(ValueError):
    pass


def demand(fact: bool, reason: str) -> None:
    if not fact:
        raise Refused(reason)


def rows(root: Path) -> list[dict]:
    path = root / "journal" / "sessions.jsonl"
    if not path.is_file():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def same_version(root: Path, commit: str) -> bool:
    """Whether champion/ apart from its memory is what the session ran with."""
    git = ["git", "-C", str(root), "diff", "--quiet", commit]
    done = subprocess.run([*git, "--", "champion", ":!champion/memory"], check=False)
    return done.returncode == 0


def record(half: str, sealed: Path, root: Path) -> str:
    seal = json.loads((sealed / "seal.json").read_text(encoding="utf-8"))
    found = {
        path.relative_to(sealed).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in sealed.rglob("*")
        if path.is_file() and path.name != "seal.json"
    }
    demand(found == seal["files"], "the sealed files were changed")
    row = json.loads((sealed / half / "row.json").read_text(encoding="utf-8"))
    belongs = row["half"] == half and row["session"] == seal["session"]
    demand(belongs, "row and seal do not belong together")
    known = rows(root)
    last = known[-1]["session"] if known else 0
    if last == row["session"]:
        demand(known[-1] == row, f"session {last} is recorded with other results")
        return "already recorded"
    demand(row["session"] == last + 1, f"session {row['session']} cannot follow session {last}")
    unchanged = same_version(root, row["commits"][half])
    demand(unchanged, "champion/ changed since the session started")
    memory = root / "champion" / "memory"
    if memory.exists():
        shutil.rmtree(memory)
    shutil.copytree(sealed / half / "memory", memory)
    journal = root / "journal" / "sessions.jsonl"
    journal.parent.mkdir(exist_ok=True)
    with journal.open("a", encoding="utf-8") as file:
        file.write(json.dumps(row, sort_keys=True) + "\n")
    return "recorded"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--half", choices=HALVES, required=True)
    parser.add_argument("--sealed", type=Path, required=True)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    args = parser.parse_args()
    try:
        print(record(args.half, args.sealed, args.root))
    except (Refused, KeyError, OSError, ValueError) as error:
        print(f"refused: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
