#!/usr/bin/env python3
"""Materialize an inert multi-file proposal as an isolated candidate snapshot."""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
import shutil
import tempfile
import tomllib
from pathlib import Path, PurePosixPath

MAX_FILE_BYTES = 262144
MAX_TREE_BYTES = 20 * 1024 * 1024
ALLOWED_SUFFIXES = {
    ".py", ".json", ".toml", ".yaml", ".yml", ".md", ".txt",
    ".ts", ".js", ".mjs", ".sh", ".sql",
}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def tree_digest(rows: dict[str, str]) -> str:
    return digest(json.dumps(sorted(rows.items()), separators=(",", ":")).encode())


def safe_path(value: str, roots: set[str]) -> str:
    path = PurePosixPath(value)
    if (
        path.is_absolute() or not path.parts
        or any(part in {"", ".", ".."} or part.startswith(".") for part in path.parts)
        or path.parts[0] not in roots
        or path.name in {"MANIFEST.json", "RECEIPT.json", "AGENTS.md", "CODEOWNERS", "SECURITY.md"}
        or path.suffix.lower() not in ALLOWED_SUFFIXES
    ):
        raise ValueError("candidate_path_outside_allowed_twin")
    return path.as_posix()


def verify_text(path: str, content: str) -> None:
    if len(content.encode("utf-8")) > MAX_FILE_BYTES:
        raise ValueError(f"candidate_file_too_large:{path}")
    if path.endswith(".py"):
        ast.parse(content, filename=path)
    elif path.endswith(".json"):
        json.loads(content)
    elif path.endswith(".toml"):
        tomllib.loads(content)


def prepare(proposal: Path, snapshot_root: Path, candidate_root: Path, executor: str) -> dict:
    patch = json.loads(proposal.read_text(encoding="utf-8"))
    if patch.get("schema") != "sei-tree-candidate@1" or patch.get("executor") != executor:
        raise ValueError("candidate_schema_or_executor_mismatch")
    twin_name = patch.get("twin")
    expected_twin = "twin_genesis" if patch.get("target") == "genesis" else "twin_revers"
    if twin_name != expected_twin:
        raise ValueError("candidate_target_twin_mismatch")
    twin = snapshot_root / twin_name
    if twin.is_symlink() or not twin.is_dir():
        raise ValueError("twin_missing_or_unsafe")
    manifest = json.loads((twin / "MANIFEST.json").read_text(encoding="utf-8"))
    expected_repository = {
        "twin_genesis": "ecooorg/Aether_Genesis",
        "twin_revers": "ecooorg/Aether_Reverse",
    }[twin_name]
    if (
        manifest.get("schema") != "arena-twin-manifest@1"
        or manifest.get("repository") != expected_repository
    ):
        raise ValueError("twin_manifest_identity_mismatch")
    current: dict[str, bytes] = {}
    hashes: dict[str, str] = {}
    roots: set[str] = set()
    for row in manifest.get("files", []):
        relative = PurePosixPath(str(row.get("path", "")))
        if (
            relative.is_absolute()
            or not relative.parts
            or any(part in {"", ".", ".."} for part in relative.parts)
        ):
            raise ValueError("unsafe_twin_manifest_path")
        name = relative.as_posix()
        path = twin / name
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"missing_or_unsafe_twin_file:{name}")
        data = path.read_bytes()
        if len(data) != row.get("bytes") or digest(data) != row.get("sha256"):
            raise ValueError(f"twin_parent_integrity_failure:{name}")
        data.decode("utf-8")
        current[name] = data
        hashes[name] = digest(data)
        roots.add(relative.parts[0])
    if tree_digest(hashes) != patch.get("parent_tree_sha256"):
        raise ValueError("parent_tree_digest_mismatch")
    candidate = dict(current)
    changes = patch.get("changes")
    if not isinstance(changes, list) or not 1 <= len(changes) <= 32:
        raise ValueError("candidate_change_count_outside_bounds")
    seen: set[str] = set()
    for change in changes:
        name = safe_path(change.get("path"), roots)
        if name in seen:
            raise ValueError("duplicate_candidate_change_path")
        seen.add(name)
        operation = change.get("operation")
        parent = change.get("parent_sha256")
        if operation == "create":
            if name in candidate or parent is not None:
                raise ValueError(f"create_target_exists:{name}")
            content = change.get("content")
        elif operation in {"update", "delete"}:
            if name not in candidate or parent != hashes.get(name):
                raise ValueError(f"parent_sha_mismatch:{name}")
            content = change.get("content")
        else:
            raise ValueError("unsupported_candidate_operation")
        if operation == "delete":
            if content is not None:
                raise ValueError("delete_contains_content")
            candidate.pop(name)
        else:
            if not isinstance(content, str):
                raise ValueError(f"candidate_content_missing:{name}")
            verify_text(name, content)
            candidate[name] = content.encode("utf-8")
    total = sum(len(value) for value in candidate.values())
    if total > MAX_TREE_BYTES:
        raise ValueError("candidate_tree_exceeds_limit")
    candidate_hashes = {name: digest(data) for name, data in candidate.items()}
    candidate_digest = tree_digest(candidate_hashes)
    if candidate_digest != patch.get("candidate_tree_sha256"):
        raise ValueError("candidate_tree_digest_mismatch")
    base = (snapshot_root / "artifacts/siie-candidates").resolve()
    if (snapshot_root / "artifacts").is_symlink() or candidate_root.is_symlink():
        raise ValueError("candidate_artifact_path_is_symlink")
    destination = candidate_root.resolve()
    destination.relative_to(base)
    if destination.is_relative_to(twin.resolve()):
        raise ValueError("candidate_must_not_be_inside_twin")
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        prior = json.loads((destination / "MANIFEST.json").read_text(encoding="utf-8"))
        if prior.get("candidate_tree_sha256") == candidate_digest:
            return {"status": "already_prepared", "candidate_tree_sha256": candidate_digest}
        raise ValueError("candidate_destination_exists")
    temporary = Path(tempfile.mkdtemp(prefix=".siie-candidate-", dir=destination.parent))
    try:
        rows = []
        for name, data in sorted(candidate.items()):
            path = temporary / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            rows.append({"path": name, "bytes": len(data), "sha256": candidate_hashes[name]})
        candidate_manifest = {
            "schema": "siie-candidate-snapshot@1",
            "executor": executor,
            "twin": twin_name,
            "target": patch["target"],
            "package_id": patch["package_id"],
            "task_id": patch["task_id"],
            "repository": manifest.get("repository"),
            "source_commit": manifest.get("source_commit"),
            "parent_tree_sha256": patch["parent_tree_sha256"],
            "parent_files": hashes,
            "candidate_tree_sha256": candidate_digest,
            "total_bytes": total,
            "files": rows,
            "candidate_executed": False,
            "live_source_modified": False,
        }
        (temporary / "MANIFEST.json").write_text(
            json.dumps(candidate_manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8",
        )
        (temporary / "RECEIPT.json").write_text(
            json.dumps(
                {"status": "candidate_snapshot_prepared", "candidate_executed": False},
                indent=2,
            ) + "\n",
            encoding="utf-8",
        )
        os.replace(temporary, destination)
    except Exception:
        shutil.rmtree(temporary, ignore_errors=True)
        raise
    return {
        "status": "candidate_snapshot_prepared",
        "candidate_tree_sha256": candidate_digest,
        "candidate_root": str(destination),
        "candidate_executed": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--proposal", type=Path, required=True)
    parser.add_argument("--snapshot-root", type=Path, default=Path("."))
    parser.add_argument("--candidate-root", type=Path, required=True)
    parser.add_argument("--executor", choices=("genesis", "reverse"), required=True)
    args = parser.parse_args()
    try:
        result = prepare(
            args.proposal.resolve(), args.snapshot_root.resolve(),
            args.candidate_root, args.executor,
        )
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "failed_closed", "reason": str(exc)}, sort_keys=True))
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
