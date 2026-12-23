#!/usr/bin/env python3
"""Live memory.db in the private ecooorg/Aether-data (owner decisions 2026-12-20 and 2026-12-21), never in Aether_Reverse.

memory.db (about 27 MB, rewritten whole) was committed up to 220 times a day and grew this repository by about 23 MB a
day; since 2026-12-21 it is not in main at all (git-ignored, no snapshot, no history). Every workflow that uses it

* ``fetch``: copies ``reverse/memory.db`` from Aether-data to ``aether/memory/memory.db`` before the first Aether step
  and remembers the version it started from (``/tmp/memory-store/base.db``);
* ``stage``: after its last Aether step merges its database into the newest copy in Aether-data row by row
  (``scripts/merge_memory_db.py``, base = the version it started from, so concurrent writers lose nothing) and pushes,
  once a day also an xz slice ``reverse/memory-slices/<date>.db.xz``.

Fail-soft: without ``ECOOORG_DATA_TOKEN`` or when Aether-data cannot be reached the run works on a fresh local database
and saves nothing (the stored copy is never overwritten by a run that did not load it). The token is read from the
environment only and is never printed or written to disk outside the throw-away clone.
"""

from __future__ import annotations

import argparse
import hashlib
import lzma
import os
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(os.environ.get("MEMORY_STORE_ROOT", Path(__file__).resolve().parents[1]))
DB = Path(os.environ.get("MEMORY_STORE_DB", ROOT / "aether/memory/memory.db"))
WORK = Path(os.environ.get("MEMORY_STORE_DIR", "/tmp/memory-store"))
REMOTE = "ecooorg/Aether-data"
LIVE = "reverse/memory.db"
SLICES = "reverse/memory-slices"
ATTEMPTS = 6


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _git(*args: str, cwd: Path, check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", *args], cwd=cwd, check=check, capture_output=True, text=True)


def _clone(into: Path) -> bool:
    url = os.environ.get("MEMORY_STORE_URL", "")  # tests only: a local repository instead of Aether-data
    if not url:
        token = os.environ.get("ECOOORG_DATA_TOKEN", "")
        if not token:
            print("memory store: ECOOORG_DATA_TOKEN is not set", file=sys.stderr)
            return False
        url = f"https://x-access-token:{token}@github.com/{REMOTE}.git"
    result = subprocess.run(["git", "clone", "-q", "--depth", "1", url, str(into)], capture_output=True, text=True)
    if result.returncode:
        print("memory store: clone of Aether-data failed (output withheld: it may contain the URL)", file=sys.stderr)
        return False
    _git("config", "user.name", "github-actions[bot]", cwd=into)
    _git("config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com", cwd=into)
    return True


def fetch() -> int:
    shutil.rmtree(WORK, ignore_errors=True)
    WORK.mkdir(parents=True)
    clone = WORK / "clone"
    if _clone(clone) and (clone / LIVE).is_file():
        DB.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(clone / LIVE, DB)
        shutil.copy2(clone / LIVE, WORK / "base.db")
        (WORK / "state").write_text("on")
        print(f"memory store: live database loaded ({DB.stat().st_size} bytes)")
    else:
        (WORK / "state").write_text("off")
        print("::warning::memory store unreachable or empty; this run starts without the live database and saves nothing")
    shutil.rmtree(clone, ignore_errors=True)
    return 0


def _merge(base: Path, ours: Path, theirs: Path) -> None:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import merge_memory_db

    merge_memory_db.merge(base, ours, theirs)


def _data_repo_full() -> bool:
    """Owner decision 2026-12-21: Aether-data stops growing at its size limit (aether/config/size_limits.json)."""
    sys.path.insert(0, str(ROOT))
    try:
        from aether.core import size_limits

        token = os.environ.get("ECOOORG_DATA_TOKEN", "")
        size = size_limits.data_repo_mb(token) if token else None
        return size is not None and size >= size_limits.limits()["data_repo_mb"]
    except Exception:  # noqa: BLE001 - a failed size check never blocks a save
        return False


def _push() -> bool:
    if _data_repo_full():
        print("::warning::Aether-data reached its size limit: the memory database is not saved (waiting for the owner)")
        return False
    for attempt in range(1, ATTEMPTS + 1):
        clone = Path(tempfile.mkdtemp(prefix="push-", dir=WORK))
        try:
            if not _clone(clone):
                return False
            remote = clone / LIVE
            mine = clone / "mine.db"
            shutil.copy2(DB, mine)
            if remote.is_file() and _sha(remote) != _sha(WORK / "base.db"):
                _merge(WORK / "base.db", remote, mine)  # theirs = our changes, written into the newest remote copy
                result = remote
            else:
                result = mine
            target = clone / LIVE
            target.parent.mkdir(parents=True, exist_ok=True)
            if result != target:
                shutil.copy2(result, target)
            mine.unlink(missing_ok=True)
            day = datetime.now(UTC).strftime("%Y-%m-%d")
            slice_path = clone / SLICES / f"{day}.db.xz"
            if not slice_path.exists():
                slice_path.parent.mkdir(parents=True, exist_ok=True)
                slice_path.write_bytes(lzma.compress(target.read_bytes(), preset=6))
            _git("add", "-A", "reverse", cwd=clone)
            if _git("diff", "--cached", "--quiet", cwd=clone, check=False).returncode == 0:
                return True
            _git("commit", "-q", "-m", "reverse: memory.db [skip ci]", cwd=clone)
            if _git("push", "-q", "origin", "HEAD:main", cwd=clone, check=False).returncode == 0:
                shutil.copy2(target, WORK / "base.db")
                shutil.copy2(target, DB)  # this run continues from the merged state
                return True
            print(f"memory store: push raced (attempt {attempt}); merging again", file=sys.stderr)
        except Exception as error:  # noqa: BLE001 - fail soft: the caller falls back to committing the snapshot
            print(f"memory store: {type(error).__name__} while saving", file=sys.stderr)
            return False
        finally:
            shutil.rmtree(clone, ignore_errors=True)
        time.sleep(3 * attempt)
    return False


def stage() -> int:
    stored = (WORK / "state").read_text() == "on" if (WORK / "state").exists() else False
    saved = _push() if stored and DB.exists() else False
    if saved:
        print("memory store: saved to Aether-data")
    else:
        print("::warning::memory store not saved; the live database in Aether-data is unchanged")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["fetch", "stage"])
    args = parser.parse_args(argv)
    return fetch() if args.command == "fetch" else stage()


if __name__ == "__main__":
    sys.exit(main())
