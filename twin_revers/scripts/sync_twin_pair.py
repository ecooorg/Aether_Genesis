#!/usr/bin/env python3
"""Atomically refresh Reverse's own and competing source-only project twins."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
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


def publish_snapshot(
    name: str,
    repository: str,
    commit: str,
    files: list[tuple[str, Path]],
    destination: Path,
) -> None:
    temporary = Path(tempfile.mkdtemp(prefix=f".{name}-", dir=destination.parent))
    backup = destination.with_name(destination.name + ".previous")
    try:
        rows, total = [], 0
        for relative, source in files:
            rel = safe_relative(relative)
            if source.is_symlink() or not source.is_file():
                raise ValueError(f"missing_or_unsafe_source:{relative}")
            target = temporary.joinpath(*rel.parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            if rel.as_posix() == "docs/INDEX.md":
                text = source.read_text(encoding="utf-8")
                text = text.replace(
                    "](strategic-injections/",
                    "](../../docs/strategic-injections/",
                )
                target.write_text(text, encoding="utf-8")
            elif rel.name == "biome.json":
                # A project-root Biome config becomes a nested twin config.
                # Preserve its rules but mark it as nested to avoid a second root.
                config = json.loads(source.read_text(encoding="utf-8"))
                if not isinstance(config, dict):
                    raise ValueError(f"invalid_biome_config:{relative}")
                config["root"] = False
                target.write_text(
                    json.dumps(config, indent=2, sort_keys=True) + "\n",
                    encoding="utf-8",
                )
            else:
                shutil.copyfile(source, target)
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
            "schema": "arena-twin-manifest@1", "repository": repository,
            "source_commit": commit, "snapshot": name, "total_bytes": total, "files": rows,
        }
        manifest_text = json.dumps(manifest, indent=2, sort_keys=True) + "\n"
        (temporary / "MANIFEST.json").write_text(manifest_text, encoding="utf-8")
        (temporary / "README.md").write_text(
            f"# {name}\n\nPinned source-only snapshot of {repository} at {commit}. "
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


def copy_peer(peer_root: Path, destination: Path, peer_commit: str) -> None:
    files = tracked_source_files(peer_root)
    publish_snapshot(
        "twin_genesis", "ecooorg/Aether_Genesis", peer_commit,
        files, destination,
    )


def sync(root: Path, peer_root: Path) -> None:
    commit = os.environ.get("GITHUB_SHA", "")
    if len(commit) != 40:
        raise ValueError("GITHUB_SHA_missing_or_invalid")
    own_files = tracked_source_files(root)
    publish_snapshot(
        "twin_revers", "ecooorg/Aether_Reverse", commit, own_files,
        root / "twin_revers",
    )
    peer_commit = subprocess.check_output(
        ["git", "-C", str(peer_root), "rev-parse", "HEAD"], text=True,
    ).strip()
    copy_peer(peer_root, root / "twin_genesis", peer_commit)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--peer-root", type=Path, required=True)
    args = parser.parse_args()
    sync(args.root.resolve(), args.peer_root.resolve())
    print(json.dumps(
        {"status": "synced", "twins": ["twin_genesis", "twin_revers"]},
        sort_keys=True,
    ))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
