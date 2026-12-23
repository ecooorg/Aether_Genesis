#!/usr/bin/env python3
"""Validate and stage bidirectional Strategic Evolution Injection packages.

This module is deliberately a queue/guard layer. It never executes proposal text,
runs candidate code, edits a twin, or promotes a candidate into a live source tree.
The agent-native runner must claim one validated task and perform its own search.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

ENGINE_SCHEMA = "sei-intake@1"
ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {
    "id", "title", "target", "theme", "problem_statement", "evidence",
    "hypothesis", "primary_design", "alternatives", "implementation_steps",
    "acceptance_criteria", "tests_and_experiments", "risks_and_constraints",
    "rollback", "dependencies", "novelty_and_overlap", "scores", "provenance",
}
TARGETS = {"reverse": "twin_revers", "genesis": "twin_genesis"}
MAX_PACKAGE_BYTES = 8 * 1024 * 1024
MAX_TASKS_PER_CLAIM = 1


class PackageError(ValueError):
    pass


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _safe_relative(value: str) -> Path:
    path = Path(value)
    if path.is_absolute() or not value or any(part in {"", ".", ".."} for part in path.parts):
        raise PackageError(f"unsafe relative path: {value!r}")
    return path


def verify_snapshot(root: Path, target: str) -> dict[str, Any]:
    snapshot = root / TARGETS[target]
    manifest_path = snapshot / "MANIFEST.json"
    if not manifest_path.is_file() or manifest_path.is_symlink():
        raise PackageError(f"{TARGETS[target]}: missing or unsafe MANIFEST.json")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("schema") not in {"arena-twin-manifest@1", "aether-isolated-twin@1"}:
        raise PackageError(f"{TARGETS[target]}: unsupported manifest schema")
    rows = manifest.get("files")
    if not isinstance(rows, list) or not rows:
        raise PackageError(f"{TARGETS[target]}: empty or invalid file manifest")
    total = 0
    seen: set[str] = set()
    for row in rows:
        rel = _safe_relative(str(row.get("path", "")))
        name = rel.as_posix()
        if name in seen:
            raise PackageError(f"{TARGETS[target]}: duplicate manifest path {name}")
        seen.add(name)
        path = snapshot / rel
        if not path.is_file() or path.is_symlink():
            raise PackageError(f"{TARGETS[target]}: missing/unsafe file {name}")
        actual_size = path.stat().st_size
        if actual_size != row.get("bytes"):
            raise PackageError(f"{TARGETS[target]}: size mismatch for {name}")
        if sha256_file(path) != row.get("sha256"):
            raise PackageError(f"{TARGETS[target]}: SHA-256 mismatch for {name}")
        total += actual_size
    if total != manifest.get("total_bytes"):
        raise PackageError(f"{TARGETS[target]}: total_bytes mismatch")
    if total > 20 * 1024 * 1024:
        raise PackageError(f"{TARGETS[target]}: source snapshot exceeds 20 MiB")
    return {"path": TARGETS[target], "source_commit": manifest.get("source_commit"),
            "file_count": len(rows), "bytes": total}


def validate_package(path: Path) -> tuple[dict[str, Any], str]:
    if path.is_symlink() or not path.is_file():
        raise PackageError("package path must be a regular file")
    size = path.stat().st_size
    if size <= 0 or size > MAX_PACKAGE_BYTES:
        raise PackageError("package is empty or exceeds 8 MiB")
    raw = path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    try:
        package = json.loads(raw)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise PackageError(f"invalid JSON: {exc}") from exc
    manifest = package.get("manifest")
    items = package.get("items")
    if not isinstance(manifest, dict) or not isinstance(items, list):
        raise PackageError("package must contain manifest and items")
    if manifest.get("delivered_item_count") != len(items):
        raise PackageError("delivered_item_count does not match items")
    if not {"reverse", "genesis"}.issubset(set(manifest.get("targets", []))):
        raise PackageError("both reverse and genesis targets are required")
    ids: set[str] = set()
    for item in items:
        if not isinstance(item, dict) or not REQUIRED.issubset(item):
            raise PackageError("item is missing required protocol fields")
        item_id = item["id"]
        if not isinstance(item_id, str) or not re.fullmatch(r"[RG]-[0-9]{3}", item_id):
            raise PackageError(f"invalid item id: {item_id!r}")
        if item_id in ids:
            raise PackageError(f"duplicate item id: {item_id}")
        ids.add(item_id)
        if item["target"] not in TARGETS:
            raise PackageError(f"unsupported target on {item_id}")
        if not isinstance(item["implementation_steps"], list) or not item["implementation_steps"]:
            raise PackageError(f"{item_id}: implementation_steps must be a non-empty list")
    if len(ids) != 200:
        raise PackageError(f"expected 200 unique tasks, found {len(ids)}")
    declared = set(manifest.get("item_ids", []))
    if declared != ids:
        raise PackageError("manifest item_ids do not match package items")
    graph = manifest.get("dependency_graph", [])
    graph_ids = {row.get("id") for row in graph if isinstance(row, dict)}
    if graph_ids != ids:
        raise PackageError("dependency graph does not cover every task")
    for row in graph:
        for dependency in row.get("depends_on", []):
            if dependency not in ids or dependency == row.get("id"):
                raise PackageError(f"invalid dependency in {row.get('id')}")
    return package, digest


def build_queue(package: dict[str, Any], digest: str, executor: str,
                snapshots: dict[str, Any]) -> dict[str, Any]:
    tasks = []
    for item in package["items"]:
        target = item["target"]
        tasks.append({
            "task_id": item["id"], "executor": executor, "target": target,
            "snapshot": snapshots[target]["path"], "status": "pending",
            "attempts": 0, "source_package_sha256": digest,
        })
    return {
        "schema": "sei-execution-queue@1",
        "package_id": package["manifest"]["package_id"],
        "package_sha256": digest,
        "executor": executor,
        "policy": (
            "one task at a time; native mechanism only; disposable twin only; "
            "Lab independent gate; no live promotion"
        ),
        "snapshots": snapshots,
        "tasks": tasks,
    }


def intake(package_path: Path, queue_path: Path, executor: str) -> dict[str, Any]:
    if executor not in TARGETS:
        raise PackageError("executor must be reverse or genesis")
    package, digest = validate_package(package_path)
    snapshots = {target: verify_snapshot(ROOT, target) for target in TARGETS}
    queue = build_queue(package, digest, executor, snapshots)
    queue_path.parent.mkdir(parents=True, exist_ok=True)
    if queue_path.exists():
        old = json.loads(queue_path.read_text(encoding="utf-8"))
        if old.get("package_sha256") == digest and old.get("executor") == executor:
            return {
                "status": "already_staged",
                "tasks": len(old.get("tasks", [])),
                "package_sha256": digest,
            }
        raise PackageError(
            "queue path already contains a different package; preserve it and use a new queue file"
        )
    tmp = queue_path.with_suffix(queue_path.suffix + ".tmp")
    tmp.write_text(json.dumps(queue, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(tmp, queue_path)
    return {"status": "staged", "tasks": len(queue["tasks"]), "package_sha256": digest,
            "snapshots": snapshots}


def claim(queue_path: Path, state_path: Path, task_id: str | None = None) -> dict[str, Any]:
    queue = json.loads(queue_path.read_text(encoding="utf-8"))
    state = (
        json.loads(state_path.read_text(encoding="utf-8"))
        if state_path.exists()
        else {"completed": []}
    )
    completed = set(state.get("completed", []))
    for task in queue["tasks"]:
        if task["task_id"] in completed:
            continue
        if task_id and task["task_id"] != task_id:
            continue
        if task["status"] != "pending":
            continue
        task["status"] = "claimed"
        task["attempts"] += 1
        task["claim"] = "native-engine-required"
        queue_path.write_text(json.dumps(queue, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        return task
    raise PackageError("no pending task available")




def next_task(
    package_path: Path, state_path: Path, executor: str, task_id: str | None = None
) -> dict[str, Any]:
    package, digest = validate_package(package_path)
    if executor not in TARGETS:
        raise PackageError("executor must be reverse or genesis")
    state_path.parent.mkdir(parents=True, exist_ok=True)
    if state_path.exists():
        state = json.loads(state_path.read_text(encoding="utf-8"))
        if state.get("package_sha256") != digest or state.get("executor") != executor:
            raise PackageError("state belongs to another package or executor")
    else:
        state = {
            "schema": "sei-progress@1",
            "package_id": package["manifest"]["package_id"],
            "package_sha256": digest,
            "executor": executor,
            "completed": {},
        }
    completed = state.setdefault("completed", {})
    if not state_path.exists():
        temporary = state_path.with_suffix(state_path.suffix + ".tmp")
        temporary.write_text(json.dumps(state, indent=2, sort_keys=True), encoding="utf-8")
        os.replace(temporary, state_path)
    selected = package["items"]
    if task_id is not None:
        selected = [item for item in package["items"] if item.get("id") == task_id]
        if len(selected) != 1:
            raise PackageError("requested task ID missing or duplicated in package")
    for item in selected:
        prior = completed.get(item["id"])
        if task_id is not None:
            if prior and prior.get("status") == "candidate_snapshot_prepared":
                raise PackageError("explicit task already has a prepared candidate snapshot")
            return {"done": False, "task_id": item["id"], "state": state}
        if prior is None or (
            prior.get("status") == "failed_closed" and int(prior.get("attempts", 1)) < 3
        ):
            return {"done": False, "task_id": item["id"], "state": state}
    return {"done": True, "completed_count": len(completed), "state": state}


def record_task(state_path: Path, task_id: str, status: str, result_path: str = "",
                error: str = "") -> dict[str, Any]:
    if status not in {
        "proposal_generated", "candidate_snapshot_prepared",
        "already_generated", "failed_closed",
    }:
        raise PackageError("invalid task result status")
    state = json.loads(state_path.read_text(encoding="utf-8"))
    completed = state.setdefault("completed", {})
    previous = completed.get(task_id)
    if previous is not None:
        if previous.get("status") == "candidate_snapshot_prepared":
            if previous.get("status") == status and previous.get("result_path") == result_path:
                return {"status": "already_recorded", "task_id": task_id}
            raise PackageError("task already has a prepared candidate snapshot")
        history = list(previous.get("history", []))
        history.append({key: previous.get(key) for key in ("status", "result_path", "error")})
        attempts = int(previous.get("attempts", 1)) + 1
    else:
        history = []
        attempts = 1
    completed[task_id] = {
        "status": status,
        "result_path": result_path,
        "error": error[:500],
        "attempts": attempts,
        "history": history,
    }
    tmp = state_path.with_suffix(state_path.suffix + ".tmp")
    tmp.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(tmp, state_path)
    return {"status": "recorded", "task_id": task_id, "outcome": status}



def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    a = sub.add_parser("intake")
    a.add_argument("--package", type=Path, required=True)
    a.add_argument("--queue", type=Path, required=True)
    a.add_argument("--executor", choices=sorted(TARGETS), required=True)
    b = sub.add_parser("claim")
    b.add_argument("--queue", type=Path, required=True)
    b.add_argument("--state", type=Path, required=True)
    b.add_argument("--task-id")
    n = sub.add_parser("next")
    n.add_argument("--package", type=Path, required=True)
    n.add_argument("--state", type=Path, required=True)
    n.add_argument("--executor", choices=sorted(TARGETS), required=True)
    n.add_argument("--task-id")
    r = sub.add_parser("record")
    r.add_argument("--state", type=Path, required=True)
    r.add_argument("--task-id", required=True)
    r.add_argument(
        "--status",
        choices=(
            "proposal_generated", "candidate_snapshot_prepared",
            "already_generated", "failed_closed",
        ),
        required=True,
    )
    r.add_argument("--result-path", default="")
    r.add_argument("--error", default="")
    args = parser.parse_args(argv)
    try:
        if args.command == "intake":
            result = intake(args.package, args.queue, args.executor)
        elif args.command == "claim":
            result = claim(args.queue, args.state, args.task_id)
        elif args.command == "next":
            result = next_task(args.package, args.state, args.executor, args.task_id)
        else:
            result = record_task(
                args.state, args.task_id, args.status, args.result_path, args.error
            )
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0
    except (PackageError, OSError, KeyError, TypeError, json.JSONDecodeError) as exc:
        print(f"SEI fail-closed: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
