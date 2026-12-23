#!/usr/bin/env python3
"""Aether_Reverse patch author for the cross-arena (Aether_Lab docs/ARENA.md).

Legacy Arena patch authoring is retired. The active strategic workflow uses both canonical twins, ``twin_genesis/`` and ``twin_revers/``, through the native Reverse evolution mechanism.
small string-replacement edits (schema ``arena-patch@1``). Two separate steps keep the model keys away from any code run:

``propose``  needs the model layer; only reads text and writes ``proposals/*.json``; executes nothing.
``select``   has no keys; checks every proposal statically (edits apply, code compiles) and then on Lab's *public dev*
             anchor (``anchor.DEV_SEED``) in the Lab runner's scrubbed child process; only proposals that gain on both dev
             task sets leave as ``out/*.json``. The hidden anchor is never seen here; Lab decides acceptance.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
import tempfile
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Callable

PROJECT = "aether_reverse"
TARGET_TWIN = "aether_genesis"
TARGET_FILE = "src/aether_genesis/evolution.py"
START_MARK = "class NoveltySearch:"
END_MARK = "@dataclass(frozen=True, slots=True)\nclass EvolutionTrial"
MAX_EDITS = 3
MAX_EDIT_CHARS = 4000
DEV_TASKS = 48
ANGLES = (
    "the selection score formula of ParentSelector.select (how quality and novelty are combined)",
    "the novelty estimate of NoveltySearch.score (neighbour count, distance, normalisation)",
    "robustness to noisy quality values (for example shrinking quality toward the population mean)",
    "how the balance between quality and novelty should depend on population size and spread",
)


def region(text: str) -> str:
    start = text.index(START_MARK)
    end = text.find(END_MARK, start)
    return text[start:end if end > start else len(text)]


def build_prompt(code: str, angle: str, earlier: list[str]) -> str:
    seen = "\n".join(f"- {line}" for line in earlier) or "- none yet"
    return (
        "You improve the parent-selection step of an evolutionary search. Candidates have an observed quality (noisy) "
        "and a behaviour descriptor (a short tuple of floats). A good parent is one whose children will do well; the "
        "true value of a candidate is its true quality plus a bonus for being different from the rest of the population. "
        "Your edit is scored on hidden populations you never see, so prefer principled changes over tuning one constant "
        "to a guess.\n"
        f"Focus on: {angle}.\n"
        f"Earlier ideas this run (do not repeat them):\n{seen}\n"
        "Rules: at most 3 edits; each edit has `find` (text copied EXACTLY from the code below, occurring once) and "
        "`replace`; keep every public name and signature; standard library only (math is already imported); the "
        "behaviour must stay deterministic; no new imports.\n"
        'Answer ONLY a JSON object: {"idea": "<one sentence>", "edits": [{"find": "...", "replace": "..."}]}\n'
        f"Code:\n{code}\n"
    )


def parse_answer(answer: str) -> tuple[str, list[dict[str, str]]] | None:
    start, end = answer.find("{"), answer.rfind("}")
    if start < 0 or end <= start:
        return None
    try:
        data = json.loads(answer[start:end + 1])
        edits = data["edits"]
        if not isinstance(edits, list) or not 0 < len(edits) <= MAX_EDITS:
            return None
        clean = []
        for edit in edits:
            find, replace = edit["find"], edit["replace"]
            if not isinstance(find, str) or not isinstance(replace, str) or not find or find == replace:
                return None
            if len(find) > MAX_EDIT_CHARS or len(replace) > MAX_EDIT_CHARS:
                return None
            clean.append({"path": TARGET_FILE, "find": find, "replace": replace})
        return str(data.get("idea", ""))[:300], clean
    except (ValueError, KeyError, TypeError):
        return None


def apply_static(text: str, edits: list[dict[str, str]]) -> tuple[str | None, str]:
    """Apply the edits in order to the file text; returns (new text, reason). Never executes anything but compile()."""
    for edit in edits:
        if text.count(edit["find"]) != 1:
            return None, "find_not_unique"
        text = text.replace(edit["find"], edit["replace"])
    try:
        compile(text, TARGET_FILE, "exec")
    except SyntaxError as error:
        return None, f"syntax_error:{error.lineno}"
    return text, "ok"


def propose(twin: Path, out: Path, project_sha: str, count: int, generate: Callable[..., str],
            usage: Callable[[], tuple[int, int]] = lambda: (0, 0), now: datetime | None = None) -> list[dict[str, Any]]:
    now = now or datetime.now(UTC)
    manifest = json.loads((twin / "MANIFEST.json").read_text(encoding="utf-8"))
    if TARGET_FILE not in {row["path"] for row in manifest["files"]}:
        raise SystemExit("target file is not in the twin manifest")
    text = (twin / TARGET_FILE).read_text(encoding="utf-8")
    code = region(text)
    out.mkdir(parents=True, exist_ok=True)
    written: list[dict[str, Any]] = []
    ideas: list[str] = []
    for index in range(count):
        angle = ANGLES[index % len(ANGLES)]
        calls_before, tokens_before = usage()
        answer = generate(build_prompt(code, angle, ideas))
        calls_after, tokens_after = usage()
        parsed = parse_answer(answer or "")
        if parsed is None:
            print(f"proposal {index}: the answer is not a valid edit list")
            continue
        idea, edits = parsed
        new_text, reason = apply_static(text, edits)
        if new_text is None:
            print(f"proposal {index}: rejected statically ({reason})")
            continue
        ideas.append(idea)
        digest = hashlib.sha256(json.dumps(edits, sort_keys=True).encode()).hexdigest()
        patch = {"schema": "arena-patch@1", "twin": TARGET_TWIN, "edits": edits,
                 "author": {"project": PROJECT, "project_sha": project_sha, "idea": idea, "angle": angle,
                            "cost": {"requests": calls_after - calls_before, "tokens": tokens_after - tokens_before}}}
        name = f"{now.strftime('%Y%m%dT%H%M%SZ')}-{index:02d}-{digest[:12]}.json"
        (out / name).write_text(json.dumps(patch, indent=2) + "\n", encoding="utf-8")
        written.append(patch)
    return written


def select(twin: Path, lab: Path, proposals: Path, out: Path) -> dict[str, Any]:
    """Dev check of every proposal in Lab's scrubbed runner on the public dev seed; keep only the ones that gain."""
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(lab / "ops" / "arena"))
    import anchor  # noqa: E402
    import runner  # noqa: E402

    runner.FAMILY = "genesis"
    problem = runner.verify_manifest(twin)
    if problem:
        raise SystemExit(f"twin rejected: {problem}")
    base_round = runner.score_twin(twin, runner.make_tasks(anchor.DEV_SEED, "round", 0, DEV_TASKS))
    base_fresh = runner.score_twin(twin, runner.make_tasks(anchor.DEV_SEED, "fresh", 0, DEV_TASKS))
    out.mkdir(parents=True, exist_ok=True)
    report: dict[str, Any] = {"dev_tasks": DEV_TASKS, "patches": {}}
    for path in sorted(proposals.glob("*.json")):
        patch = json.loads(path.read_text(encoding="utf-8"))
        result = runner.evaluate_patch(twin, patch, anchor.DEV_SEED, 0, DEV_TASKS, base_round, base_fresh)
        keep = (result.get("status") == "measured" and result["failed_tasks"] == 0
                and result["gain_round"] > 0 and result["gain_fresh"] > 0)
        report["patches"][path.name] = {**result, "kept": keep}
        if keep:
            patch["author"]["dev"] = {"gain_round": result["gain_round"], "gain_fresh": result["gain_fresh"],
                                      "tasks": DEV_TASKS, "seed": "public-dev"}
            (out / path.name).write_text(json.dumps(patch, indent=2) + "\n", encoding="utf-8")
    (out.parent / "arena-patch-report.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="step", required=True)
    a = sub.add_parser("propose")
    a.add_argument("--twin", type=Path, required=True)
    a.add_argument("--out", type=Path, required=True)
    a.add_argument("--project-sha", required=True)
    a.add_argument("--count", type=int, default=4)
    b = sub.add_parser("select")
    b.add_argument("--twin", type=Path, required=True)
    b.add_argument("--lab", type=Path, required=True)
    b.add_argument("--proposals", type=Path, required=True)
    b.add_argument("--out", type=Path, required=True)
    c = sub.add_parser("intake")
    c.add_argument("--package", type=Path, required=True)
    c.add_argument("--queue", type=Path, required=True)
    c.add_argument("--executor", choices=("reverse", "genesis"), required=True)
    d = sub.add_parser("task")
    d.add_argument("--package", type=Path, required=True)
    d.add_argument("--task-id", required=True)
    d.add_argument("--snapshot-root", type=Path, default=Path(__file__).resolve().parents[1])
    d.add_argument("--proposals", type=Path, default=Path(__file__).resolve().parents[1] / "artifacts" / "sei-proposals")
    args = parser.parse_args(argv)
    if args.step == "task":
        from native_arena import main as native_main
        return native_main(["--package", str(args.package.resolve()), "--task-id", args.task_id,
                            "--snapshot-root", str(args.snapshot_root.resolve()),
                            "--proposals", str(args.proposals.resolve())])
    if args.step == "intake":
        from strategic_injections import intake
        result = intake(args.package.resolve(), args.queue.resolve(), args.executor)
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0
    if args.step == "propose":
        from aether.llm import gemini_client

        def usage() -> tuple[int, int]:
            return int(gemini_client._CALLS_THIS_PULSE), int(gemini_client._TOKENS_THIS_PULSE)

        written = propose(args.twin.resolve(), args.out, args.project_sha, max(1, min(args.count, 8)),
                          gemini_client.generate, usage)
        print(f"{len(written)} proposals written")
    else:
        report = select(args.twin.resolve(), args.lab.resolve(), args.proposals, args.out)
        print(f"{sum(1 for r in report['patches'].values() if r['kept'])} of {len(report['patches'])} proposals kept")
    return 0


if __name__ == "__main__":
    sys.exit(main())
