"""Weekly twin generations: rebase what a twin improved onto a fresh parent snapshot."""
from __future__ import annotations

import difflib
import hashlib
import json
import subprocess
import tempfile
from collections.abc import Callable
from datetime import UTC, datetime, timedelta
from pathlib import Path

PERIOD = timedelta(days=7)
# Rule files always come from the parent, so a twin never runs under stale rules.
PARENT_OWNED = {"AGENTS.md", "NEXT.md"}


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_manifest(twin: Path) -> dict | None:
    path = twin / "MANIFEST.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None


def is_due(twin: Path, now: datetime) -> bool:
    manifest = load_manifest(twin)
    if not manifest or "generation_started" not in manifest:
        return True
    return now - datetime.fromisoformat(manifest["generation_started"]) >= PERIOD


def _base_bytes(parent_repo: Path, commit: str, relative: str) -> bytes:
    git = ["git", "-C", str(parent_repo)]
    probe = [*git, "cat-file", "-e", f"{commit}^{{commit}}"]
    if subprocess.run(probe, check=False, capture_output=True).returncode:
        subprocess.run([*git, "fetch", "-q", "--depth=1", "origin", commit], check=True)
    return subprocess.check_output([*git, "show", f"{commit}:{relative}"])


def _merge(ours: bytes, base: bytes, theirs: bytes) -> bytes | None:
    """Three-way merge; None on conflict."""
    with tempfile.TemporaryDirectory() as tmp:
        paths = []
        for name, data in (("ours", ours), ("base", base), ("theirs", theirs)):
            path = Path(tmp) / name
            path.write_bytes(data)
            paths.append(str(path))
        done = subprocess.run(
            ["git", "merge-file", "-p", *paths], check=False, capture_output=True,
        )
    return done.stdout if done.returncode == 0 else None


def carry_forward(
    name: str,
    old_twin: Path,
    fresh: Path,
    manifest: dict,
    parent_repo: Path,
    transform: Callable[[str, bytes], bytes],
    records: Path,
    now: datetime,
) -> dict:
    """Turn the fresh parent snapshot in `fresh` into the next generation of `old_twin`."""
    old = load_manifest(old_twin) or {}
    number = int(old.get("generation", 0)) + 1
    rows = {row["path"]: row for row in manifest["files"]}
    for row in rows.values():
        row["base_sha256"] = row["sha256"]
    carried: list[str] = []
    superseded: list[dict] = []
    # A twin without a generation number is a plain snapshot: nothing to carry.
    for previous in old.get("files", []) if "generation" in old else []:
        relative = previous["path"]
        source = old_twin / relative
        if relative in PARENT_OWNED or not source.is_file():
            continue
        ours = source.read_bytes()
        base_sha = previous.get("base_sha256")
        if _sha(ours) == base_sha:
            continue
        target = fresh / relative
        theirs = target.read_bytes() if relative in rows else None
        if theirs == ours:
            continue
        base = None
        if base_sha is not None:
            base = transform(relative, _base_bytes(parent_repo, old["source_commit"], relative))
        if base_sha is None and theirs is None:
            result = ours  # added by the twin, unknown to the parent
        elif theirs is not None and base is not None:
            result = ours if theirs == base else _merge(ours, base, theirs)
        else:
            result = None
        if result is None:
            patch = records / name / f"gen-{number:04d}" / f"{relative.replace('/', '__')}.patch"
            patch.parent.mkdir(parents=True, exist_ok=True)
            patch.write_text("".join(difflib.unified_diff(
                (base or b"").decode("utf-8").splitlines(True),
                ours.decode("utf-8").splitlines(True),
                f"a/{relative}", f"b/{relative}",
            )), encoding="utf-8")
            superseded.append({"path": relative, "patch": patch.relative_to(records).as_posix()})
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(result)
        row = rows.setdefault(relative, {"path": relative})
        row["bytes"], row["sha256"] = len(result), _sha(result)
        carried.append(relative)
    manifest["files"] = [rows[key] for key in sorted(rows)]
    manifest["total_bytes"] = sum(row["bytes"] for row in manifest["files"])
    manifest["generation"] = number
    manifest["generation_started"] = now.astimezone(UTC).isoformat(timespec="seconds")
    record = {
        "twin": name,
        "generation": number,
        "started": manifest["generation_started"],
        "parent_commit": manifest["source_commit"],
        "previous_parent_commit": old.get("source_commit"),
        "carried": carried,
        "superseded": superseded,
    }
    path = records / name / f"gen-{number:04d}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return record
