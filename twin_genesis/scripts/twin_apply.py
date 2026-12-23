"""Apply accepted patches to twin with a hard source-size ceiling and rollback."""
from __future__ import annotations

import argparse
import hashlib
import json
import py_compile
import sys
import tempfile
from pathlib import Path
from typing import Any

from source_size_guard import check

MAX_EDITS = 8
MAX_EDIT_BYTES = 16 * 1024


def apply_edits(twin: Path, patch: dict[str, Any], twin_name: str) -> str | None:
    if patch.get("schema") != "arena-patch@1" or patch.get("twin") != twin_name:
        return "bad_schema_or_twin"
    edits = patch.get("edits")
    if not isinstance(edits, list) or not 0 < len(edits) <= MAX_EDITS:
        return "bad_edit_count"

    manifest = json.loads((twin / "MANIFEST.json").read_text(encoding="utf-8"))
    allowed = {row["path"] for row in manifest["files"]}
    texts: dict[str, str] = {}
    for edit in edits:
        path = edit.get("path")
        find = edit.get("find", "\\0")
        replacement = edit.get("replace", "")
        if path not in allowed:
            return f"path_not_in_twin:{path}"
        if (
            len(find.encode("utf-8")) > MAX_EDIT_BYTES
            or len(replacement.encode("utf-8")) > MAX_EDIT_BYTES
        ):
            return "edit_too_large"
        current = texts.get(path) or (twin / path).read_text(encoding="utf-8")
        if current.count(find) != 1:
            return f"find_not_unique:{path}"
        texts[path] = current.replace(find, replacement)

    with tempfile.TemporaryDirectory() as tmp:
        for path, text in texts.items():
            probe = Path(tmp) / Path(path).name
            probe.write_text(text, encoding="utf-8")
            try:
                py_compile.compile(str(probe), doraise=True)
            except py_compile.PyCompileError as error:
                return f"does_not_compile:{path}:{error.msg[:80]}"

    originals = {path: (twin / path).read_bytes() for path in texts}
    manifest_path = twin / "MANIFEST.json"
    manifest_original = manifest_path.read_bytes()
    try:
        for path, text in texts.items():
            (twin / path).write_text(text, encoding="utf-8")
        manifest["files"] = [
            {
                **row,
                "bytes": len((twin / row["path"]).read_bytes()),
                "sha256": hashlib.sha256((twin / row["path"]).read_bytes()).hexdigest(),
            }
            for row in manifest["files"]
        ]
        manifest["total_bytes"] = sum(row["bytes"] for row in manifest["files"])
        manifest_path.write_text(
            json.dumps(manifest, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        after = check(require_data=False)
        if not after["ok"]:
            raise RuntimeError(
                "source size ceiling exceeded: " + "; ".join(after["reasons"])
            )
    except Exception as error:
        for path, content in originals.items():
            (twin / path).write_bytes(content)
        manifest_path.write_bytes(manifest_original)
        return f"size_guard_rollback:{error}"
    return None



def tree_digest(root: Path) -> str:
    """Canonical target-tree digest shared with the independent Lab post-check."""
    # Keep this algorithm aligned with Aether_Lab.ops.arena.runner._tree_digest.
    digest = hashlib.sha256()
    for item in sorted(root.rglob("*")):
        relative = item.relative_to(root).as_posix()
        if any(part in {".git", "__pycache__"} for part in item.relative_to(root).parts):
            continue
        if relative == "APPLIED.json":
            continue
        if item.is_symlink():
            raise ValueError("symlink_in_candidate_tree:" + relative)
        if item.is_file():
            digest.update(relative.encode("utf-8") + b"\\0")
            digest.update(item.read_bytes())
            digest.update(b"\\0")
    return digest.hexdigest()


def run(family: str, data: Path, twin: Path) -> list[str]:
    state_path = twin / "APPLIED.json"
    state = (
        json.loads(state_path.read_text(encoding="utf-8"))
        if state_path.exists()
        else {"schema": "twin-applied@1", "rounds": {}}
    )
    messages = []
    result_files = sorted((data / "arena" / "results").glob(f"round-{family}-*.json"))
    for result_path in result_files:
        stamp = result_path.stem.rsplit("-", 1)[1]
        if stamp in state["rounds"]:
            continue
        try:
            result_bytes = result_path.read_bytes()
            result = json.loads(result_bytes)
            if result.get("schema") != "arena-result@1" or result.get("family") != family:
                state["rounds"][stamp] = {"outcome": "wrong_result_identity"}
                continue
            patches = result.get("patches")
            if not isinstance(patches, dict):
                state["rounds"][stamp] = {"outcome": "invalid_patch_map"}
                continue
            baseline_digest = tree_digest(twin)
        except (OSError, ValueError, TypeError) as error:
            state["rounds"][stamp] = {"outcome": f"bad_result_or_tree:{type(error).__name__}"}
            continue

        result_digest = hashlib.sha256(result_bytes).hexdigest()
        evaluator_revision = result.get("evaluator_revision")
        evaluator_version = result.get("evaluator_version")
        accepted = sorted(
            (
                name for name, verdict in patches.items()
                if (
                    isinstance(name, str)
                    and isinstance(verdict, dict)
                    and verdict.get("accepted") is True
                )
            ),
            key=lambda name: -float(patches[name].get("gain_round") or 0.0),
        )
        entry = {
            "round_stamp": stamp,
            "accepted": accepted,
            "outcome": "none_accepted",
            "lab_result_sha256": result_digest,
            "baseline_tree_sha256": baseline_digest,
            "resulting_tree_sha256": baseline_digest,
            "tree_digest_schema": "aether-tree-sha256@1",
            "evaluator_revision": evaluator_revision,
            "evaluator_version": evaluator_version,
        }
        if (
            not isinstance(evaluator_revision, str)
            or len(evaluator_revision) != 40
            or not evaluator_version
        ):
            entry["outcome"] = "missing_evaluator_provenance"
            state["rounds"][stamp] = entry
            continue

        for name in accepted:
            if Path(name).name != name or name in {".", ".."}:
                entry.setdefault("skipped", {})[name] = "unsafe_patch_name"
                entry["outcome"] = "skipped"
                continue
            patch_path = data / "arena" / "patches" / stamp / name
            try:
                patch_bytes = patch_path.read_bytes()
                patch = json.loads(patch_bytes)
                problem = apply_edits(twin, patch, "aether_" + family)
            except (OSError, ValueError, KeyError, TypeError) as error:
                problem = f"unreadable:{type(error).__name__}:{error}"
                patch_bytes = b""
            if problem is None:
                try:
                    resulting_digest = tree_digest(twin)
                except (OSError, ValueError) as error:
                    problem = f"result_tree_unverifiable:{error}"
                else:
                    entry.update(
                        outcome="applied",
                        patch=name,
                        gain_round=patches[name].get("gain_round"),
                        patch_sha256=hashlib.sha256(patch_bytes).hexdigest(),
                        resulting_tree_sha256=resulting_digest,
                    )
                    messages.append(f"applied {stamp}/{name}")
                    break
            entry.setdefault("skipped", {})[name] = problem
            entry["outcome"] = "skipped"
        state["rounds"][stamp] = entry
    state_path.write_text(
        json.dumps(state, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return messages


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--family", choices=["reverse", "genesis"], required=True)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument(
        "--twin",
        type=Path,
        choices=[Path("twin_genesis"), Path("twin_revers")],
        required=True,
    )
    args = parser.parse_args(argv)
    for message in run(args.family, args.data, args.twin):
        print(message)
    return 0


if __name__ == "__main__":
    sys.exit(main())
