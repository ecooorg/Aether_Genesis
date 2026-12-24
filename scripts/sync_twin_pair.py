#!/usr/bin/env python3
"""Atomically refresh this agent's two pinned source-only project twins."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from collections.abc import Iterable
from datetime import UTC, datetime
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import twin_receipts  # noqa: E402
from twin_generation import carry_forward, is_due  # noqa: E402

TWIN_FILES = {
    "twin_genesis": ("scripts/native_arena.py", "scripts/twin_apply.py"),
}
MAX_TWIN_BYTES = 20 * 1024 * 1024

TEXT_SUFFIXES = {
    ".py", ".ts", ".tsx", ".js", ".mjs", ".cjs", ".json", ".toml",
    ".yaml", ".yml", ".md", ".txt", ".sh", ".sql", ".html", ".css",
    ".xml", ".ini", ".cfg", ".go", ".rs", ".java", ".kt", ".swift",
    ".ps1", ".bat", ".lock",
}
NO_SUFFIX_TEXT = {"LICENSE", "Makefile", "Dockerfile", "Procfile"}
EXCLUDED_PARTS = {
    ".git", ".github", "node_modules", "dist", "build", ".venv", ".tox",
    ".pytest_cache", "__pycache__", "coverage", "artifacts", "state",
    "data", "logs", "strategic-injections", "arena_target", "twin_genesis", "twin_revers",
    "twin_generations",
}


def tracked_source_files(root: Path) -> list[tuple[str, Path]]:
    output = subprocess.check_output(
        ["git", "-C", str(root), "ls-files", "-z"], text=False,
    )
    files = []
    for raw in output.split(b"\0"):
        if not raw:
            continue
        relative = raw.decode("utf-8")
        path = PurePosixPath(relative)
        if any(part in EXCLUDED_PARTS for part in path.parts):
            continue
        if path.name.startswith(".env") or path.name in {
            "CODEOWNERS", "credentials.json", "secrets.json",
        }:
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES and path.name not in NO_SUFFIX_TEXT:
            continue
        if path.suffix.lower() in {
            ".db", ".sqlite", ".sqlite3", ".pem", ".key", ".p12",
            ".pfx", ".zip", ".gz", ".pdf", ".png", ".jpg", ".jpeg",
            ".gif", ".webp", ".ico", ".woff", ".woff2", ".ttf",
        }:
            continue
        source = root.joinpath(*path.parts)
        if source.is_symlink():
            raise ValueError(f"symlink_in_source_tree:{relative}")
        if source.is_file():
            try:
                source.read_bytes().decode("utf-8")
            except UnicodeDecodeError:
                continue
            files.append((path.as_posix(), source))
    if not files:
        raise ValueError("source_tree_has_no_text_files")
    return files


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def safe_relative(value: str) -> PurePosixPath:
    path = PurePosixPath(value)
    if path.is_absolute() or not path.parts or any(part in {"", ".", ".."} for part in path.parts):
        raise ValueError("unsafe_snapshot_path")
    return path


def transform(relative: str, data: bytes) -> bytes:
    """Path adjustments a parent file needs to live inside a twin."""
    if relative == "docs/INDEX.md":
        return data.replace(b"](strategic-injections/", b"](../../docs/strategic-injections/")
    return data


def publish_snapshot(
    name: str,
    source_repository: str,
    source_commit: str,
    files: Iterable[tuple[str, Path]],
    destination: Path,
    parent_repo: Path | None = None,
) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = Path(tempfile.mkdtemp(prefix=f".{name}-", dir=destination.parent))
    backup = destination.with_name(destination.name + ".previous")
    try:
        rows = []
        total = 0
        for relative, source in files:
            rel = safe_relative(relative)
            if source.is_symlink() or not source.is_file():
                raise ValueError(f"missing_or_unsafe_source:{relative}")
            target = temporary.joinpath(*rel.parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(transform(rel.as_posix(), source.read_bytes()))
            data = target.read_bytes()
            total += len(data)
            rows.append({
                "path": rel.as_posix(),
                "bytes": len(data),
                "sha256": hashlib.sha256(data).hexdigest(),
            })
        if not rows or total > MAX_TWIN_BYTES:
            raise ValueError("empty_or_oversized_twin")
        manifest = {
            "schema": "arena-twin-manifest@1",
            "repository": source_repository,
            "source_commit": source_commit,
            "snapshot": name,
            "total_bytes": total,
            "files": rows,
        }
        if parent_repo is not None:
            carry_forward(
                name, destination, temporary, manifest, parent_repo, transform,
                destination.parent / "twin_generations", datetime.now(UTC),
            )
        manifest_text = json.dumps(manifest, indent=2, sort_keys=True) + "\n"
        (temporary / "MANIFEST.json").write_text(manifest_text, encoding="utf-8")
        (temporary / "README.md").write_text(
            f"# {name}\n\nPinned source-only snapshot of {source_repository} at {source_commit}. "
            "No Git history, CI, credentials, or private data. "
            "Candidate execution must use disposable sandboxes.\n",
            encoding="utf-8",
        )
        if backup.exists():
            shutil.rmtree(backup)
        if destination.exists():
            os.replace(destination, backup)
        os.replace(temporary, destination)
        if backup.exists():
            shutil.rmtree(backup)
    except Exception:
        shutil.rmtree(temporary, ignore_errors=True)
        if backup.exists() and not destination.exists():
            os.replace(backup, destination)
        raise


def copy_peer(
    peer_root: Path,
    peer_twin: str,
    destination: Path,
    expected_repository: str,
    peer_commit: str,
    parent_repo: Path | None = None,
) -> None:
    if expected_repository != "ecooorg/Aether_Reverse" or peer_twin != "twin_revers":
        raise ValueError("unsupported_peer_snapshot_identity")
    files = tracked_source_files(peer_root)
    publish_snapshot(
        peer_twin, expected_repository, peer_commit, files, destination, parent_repo,
    )


def _head(repo: Path) -> str:
    return subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()


def renewable(root: Path, twin: str, now: datetime, force: bool) -> bool:
    """A twin whose last promotion still waits for Lab's post-check stays as it is."""
    if twin_receipts.pending(root, twin):
        return False
    return force or is_due(root / twin, now)


def sync(
    root: Path, peer_root: Path, own_root: Path | None = None, force: bool = False,
) -> list[str]:
    """Start a new generation of every twin whose current one is a week old."""
    now = datetime.now(UTC)
    own_root = own_root or root
    commit = _head(own_root) if own_root != root else os.environ.get("GITHUB_SHA", "")
    if len(commit) != 40:
        raise ValueError("GITHUB_SHA_missing_or_invalid")
    renewed = []
    if renewable(root, "twin_genesis", now, force):
        publish_snapshot(
            "twin_genesis", "ecooorg/Aether_Genesis", commit, tracked_source_files(own_root),
            root / "twin_genesis", own_root,
        )
        renewed.append("twin_genesis")
    if renewable(root, "twin_revers", now, force):
        copy_peer(
            peer_root, "twin_revers", root / "twin_revers",
            "ecooorg/Aether_Reverse", _head(peer_root), peer_root,
        )
        renewed.append("twin_revers")
    return renewed


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--peer-root", type=Path, required=True)
    parser.add_argument("--own-root", type=Path, help="parent checkout of this repository")
    parser.add_argument("--force", action="store_true", help="renew before the week ends")
    args = parser.parse_args()
    renewed = sync(
        args.root.resolve(), args.peer_root.resolve(),
        args.own_root.resolve() if args.own_root else None, args.force,
    )
    print(json.dumps(
        {"status": "ok", "new_generations": renewed},
        sort_keys=True,
    ))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
