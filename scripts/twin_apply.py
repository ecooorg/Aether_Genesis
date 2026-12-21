"""Apply the accepted Arena patch for this repository's twin (shadow work, owner GO 2026-12-21).

Reads Lab's verdicts from the private Aether-data repository
(arena/results/round-<family>-<stamp>.json and arena/patches/<stamp>/<name>.json).
For every round not yet handled it applies only the accepted patch with the best round
gain, to twin/ only (never to the live core), refreshes twin/MANIFEST.json and records
the outcome in twin/APPLIED.json. A patch that no longer applies or does not compile is
recorded as skipped, never retried.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import py_compile
import sys
import tempfile
from pathlib import Path

MAX_EDITS, MAX_EDIT_BYTES = 8, 16 * 1024


def apply_edits(twin: Path, patch: dict, twin_name: str) -> str | None:
    if patch.get("schema") != "arena-patch@1" or patch.get("twin") != twin_name:
        return "bad_schema_or_twin"
    edits = patch.get("edits")
    if not isinstance(edits, list) or not 0 < len(edits) <= MAX_EDITS:
        return "bad_edit_count"
    manifest = json.loads((twin / "MANIFEST.json").read_text(encoding="utf-8"))
    allowed = {row["path"] for row in manifest["files"]}
    texts: dict[str, str] = {}
    for edit in edits:
        path, find, replace = edit.get("path"), edit.get("find", "\0"), edit.get("replace", "")
        if path not in allowed:
            return f"path_not_in_twin:{path}"
        if len(find) > MAX_EDIT_BYTES or len(replace) > MAX_EDIT_BYTES:
            return "edit_too_large"
        text = texts.get(path) or (twin / path).read_text(encoding="utf-8")
        if text.count(find) != 1:
            return f"find_not_unique:{path}"
        texts[path] = text.replace(find, replace)
    with tempfile.TemporaryDirectory() as tmp:
        for path, text in texts.items():
            probe = Path(tmp) / Path(path).name
            probe.write_text(text, encoding="utf-8")
            try:
                py_compile.compile(str(probe), doraise=True)
            except py_compile.PyCompileError as error:
                return f"does_not_compile:{path}:{error.msg[:80]}"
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
    (twin / "MANIFEST.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return None


def run(family: str, data: Path, twin: Path) -> list[str]:
    twin_name = "aether_" + family
    state_path = twin / "APPLIED.json"
    state = (
        json.loads(state_path.read_text(encoding="utf-8"))
        if state_path.exists()
        else {"schema": "twin-applied@1", "rounds": {}}
    )
    messages: list[str] = []
    for result_path in sorted((data / "arena" / "results").glob(f"round-{family}-*.json")):
        stamp = result_path.stem.rsplit("-", 1)[1]
        if stamp in state["rounds"]:
            continue
        try:
            patches = json.loads(result_path.read_text(encoding="utf-8")).get("patches") or {}
        except ValueError:
            state["rounds"][stamp] = {"outcome": "bad_result_file"}
            continue
        accepted = sorted(
            (name for name, res in patches.items() if res.get("accepted") is True),
            key=lambda name: -patches[name].get("gain_round", 0.0),
        )
        entry: dict = {"accepted": accepted, "outcome": "none_accepted"}
        for name in accepted:
            source = data / "arena" / "patches" / stamp / name
            try:
                problem = apply_edits(
                    twin, json.loads(source.read_text(encoding="utf-8")), twin_name
                )
            except (OSError, ValueError, KeyError) as error:
                problem = f"unreadable:{error}"
            if problem is None:
                entry.update(
                    outcome="applied", patch=name, gain_round=patches[name].get("gain_round")
                )
                messages.append(f"applied {stamp}/{name}")
                break
            entry.setdefault("skipped", {})[name] = problem
            entry["outcome"] = "skipped"
        state["rounds"][stamp] = entry
    state_path.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return messages


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--family", choices=["reverse", "genesis"], required=True)
    p.add_argument("--data", type=Path, required=True, help="checkout of ecooorg/Aether-data")
    p.add_argument("--twin", type=Path, default=Path("twin"))
    a = p.parse_args(argv)
    for line in run(a.family, a.data, a.twin):
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
