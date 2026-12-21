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


def run(family: str, data: Path, twin: Path) -> list[str]:
    state_path = twin / "APPLIED.json"
    if state_path.exists():
        state = json.loads(state_path.read_text(encoding="utf-8"))
    else:
        state = {"schema": "twin-applied@1", "rounds": {}}
    messages = []
    result_files = sorted((data / "arena" / "results").glob(f"round-{family}-*.json"))
    for result_path in result_files:
        stamp = result_path.stem.rsplit("-", 1)[1]
        if stamp in state["rounds"]:
            continue
        try:
            patches = json.loads(result_path.read_text(encoding="utf-8")).get("patches") or {}
        except (OSError, ValueError):
            state["rounds"][stamp] = {"outcome": "bad_result_file"}
            continue
        accepted = sorted(
            (
                name for name, result in patches.items()
                if result.get("accepted") is True
            ),
            key=lambda name: -patches[name].get("gain_round", 0.0),
        )
        entry: dict[str, Any] = {"accepted": accepted, "outcome": "none_accepted"}
        for name in accepted:
            patch_path = data / "arena" / "patches" / stamp / name
            try:
                patch = json.loads(patch_path.read_text(encoding="utf-8"))
                problem = apply_edits(twin, patch, "aether_" + family)
            except (OSError, ValueError, KeyError) as error:
                problem = f"unreadable:{error}"
            if problem is None:
                entry.update(
                    outcome="applied",
                    patch=name,
                    gain_round=patches[name].get("gain_round"),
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
    parser.add_argument("--twin", type=Path, default=Path("arena_target"))
    args = parser.parse_args(argv)
    for message in run(args.family, args.data, args.twin):
        print(message)
    return 0


if __name__ == "__main__":
    sys.exit(main())
