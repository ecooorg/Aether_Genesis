#!/usr/bin/env python3
"""Aether_Genesis patch author for the cross-arena (Aether_Lab docs/ARENA.md).

Genesis improves the Reverse twin: it reads the outcome predictor in Reverse ``twin/`` and asks
its Gemini provider for small string-replacement edits (schema ``arena-patch@1``). Two separate
steps keep the model keys away from any code run:

``propose``  needs the model provider; only reads text and writes ``proposals/*.json``;
             executes nothing.
``select``   has no keys; checks every proposal statically (edits apply, code compiles) and
             then on Lab's *public dev* anchor (``anchor.DEV_SEED``) in the Lab runner's
             scrubbed child process; only proposals that gain on both dev task sets leave as
             ``out/*.json``. The hidden anchor is never seen here; Lab decides acceptance.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

PROJECT = "aether_genesis"
TARGET_TWIN = "aether_reverse"
TARGET_FILE = "aether/core/outcome_predictor.py"
MAX_REGION_CHARS = 14000
MAX_EDITS = 3
MAX_EDIT_CHARS = 4000
DEV_TASKS = 160
ANGLES = (
    "how the success probability p_validated is shrunk from the (target, metric) pair to the "
    "target to the global rate",
    "how the expected fitness is estimated and how sparse histories are handled",
    "how recent attempts are weighted against old ones",
    "the prior strength and how it should depend on the amount of evidence",
)


def region(text: str) -> str:
    return text[:MAX_REGION_CHARS]


def build_prompt(code: str, angle: str, earlier: list[str]) -> str:
    seen = "\n".join(f"- {line}" for line in earlier) or "- none yet"
    return (
        "You improve an outcome predictor. Given the history of attempts (each has a status "
        "test_validated or failed, and "
        "features target, metric_id, fitness), `walk_forward` predicts the next attempt "
        "walk-forward and is scored by "
        "the Brier score of p_validated and the mean absolute error of expected_fitness against a "
        "plain running "
        "baseline; a gain over the baseline is what counts. Your edit is scored on hidden "
        "synthetic histories you never "
        "see, so prefer principled changes over tuning one constant to a guess.\n"
        f"Focus on: {angle}.\n"
        f"Earlier ideas this run (do not repeat them):\n{seen}\n"
        "Rules: at most 3 edits; each edit has `find` (text copied EXACTLY from the code below, "
        "occurring once) and "
        "`replace`; keep every public name and signature and the keys of every returned report; "
        "standard library only; "
        "no new imports; deterministic behaviour.\n"
        'Answer ONLY a JSON object: {"idea": "<one sentence>", "edits": [{"find": "...", '
        '"replace": "..."}]}\n'
        f"Code:\n{code}\n"
    )


def parse_answer(answer: str) -> tuple[str, list[dict[str, str]]] | None:
    start, end = answer.find("{"), answer.rfind("}")
    if start < 0 or end <= start:
        return None
    try:
        data = json.loads(answer[start : end + 1])
        edits = data["edits"]
        if not isinstance(edits, list) or not 0 < len(edits) <= MAX_EDITS:
            return None
        clean = []
        for edit in edits:
            find, replace = edit["find"], edit["replace"]
            if (
                not isinstance(find, str)
                or not isinstance(replace, str)
                or not find
                or find == replace
            ):
                return None
            if len(find) > MAX_EDIT_CHARS or len(replace) > MAX_EDIT_CHARS:
                return None
            clean.append({"path": TARGET_FILE, "find": find, "replace": replace})
        return str(data.get("idea", ""))[:300], clean
    except (ValueError, KeyError, TypeError):
        return None


def apply_static(text: str, edits: list[dict[str, str]]) -> tuple[str | None, str]:
    """Apply the edits in order to the file text; returns (new text, reason).

    Never executes anything but compile().
    """
    for edit in edits:
        if text.count(edit["find"]) != 1:
            return None, "find_not_unique"
        text = text.replace(edit["find"], edit["replace"])
    try:
        compile(text, TARGET_FILE, "exec")
    except SyntaxError as error:
        return None, f"syntax_error:{error.lineno}"
    return text, "ok"


def propose(
    twin: Path,
    out: Path,
    project_sha: str,
    count: int,
    generate: Callable[..., str],
    usage: Callable[[], tuple[int, int]] = lambda: (0, 0),
    now: datetime | None = None,
) -> list[dict[str, Any]]:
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
        patch = {
            "schema": "arena-patch@1",
            "twin": TARGET_TWIN,
            "edits": edits,
            "author": {
                "project": PROJECT,
                "project_sha": project_sha,
                "idea": idea,
                "angle": angle,
                "cost": {
                    "requests": calls_after - calls_before,
                    "tokens": tokens_after - tokens_before,
                },
            },
        }
        name = f"{now.strftime('%Y%m%dT%H%M%SZ')}-{index:02d}-{digest[:12]}.json"
        (out / name).write_text(json.dumps(patch, indent=2) + "\n", encoding="utf-8")
        written.append(patch)
    return written


def select(twin: Path, lab: Path, proposals: Path, out: Path) -> dict[str, Any]:
    """Dev check of every proposal in Lab's scrubbed runner on the public dev seed.

    Keeps only the proposals that gain.
    """
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(lab / "ops" / "arena"))
    import anchor  # noqa: E402
    import runner  # noqa: E402

    runner.FAMILY = "reverse"
    problem = runner.verify_manifest(twin)
    if problem:
        raise SystemExit(f"twin rejected: {problem}")
    base_round = runner.score_twin(twin, runner.make_tasks(anchor.DEV_SEED, "round", 0, DEV_TASKS))
    base_fresh = runner.score_twin(twin, runner.make_tasks(anchor.DEV_SEED, "fresh", 0, DEV_TASKS))
    out.mkdir(parents=True, exist_ok=True)
    report: dict[str, Any] = {"dev_tasks": DEV_TASKS, "patches": {}}
    for path in sorted(proposals.glob("*.json")):
        patch = json.loads(path.read_text(encoding="utf-8"))
        result = runner.evaluate_patch(
            twin, patch, anchor.DEV_SEED, 0, DEV_TASKS, base_round, base_fresh
        )
        keep = (
            result.get("status") == "measured"
            and result["failed_tasks"] == 0
            and result["gain_round"] > 0
            and result["gain_fresh"] > 0
        )
        report["patches"][path.name] = {**result, "kept": keep}
        if keep:
            patch["author"]["dev"] = {
                "gain_round": result["gain_round"],
                "gain_fresh": result["gain_fresh"],
                "tasks": DEV_TASKS,
                "seed": "public-dev",
            }
            (out / path.name).write_text(json.dumps(patch, indent=2) + "\n", encoding="utf-8")
    (out.parent / "arena-patch-report.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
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
    d.add_argument(
        "--proposals", type=Path,
        default=Path(__file__).resolve().parents[1] / "artifacts" / "sei-proposals",
    )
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
        from aether_genesis.providers.gemini import GeminiClient

        client = GeminiClient.from_environment()

        def generate(prompt: str) -> str:
            return client.generate(prompt, response_mime_type="application/json").text

        def usage() -> tuple[int, int]:
            return client.calls_this_cycle, client.tokens_this_cycle

        written = propose(
            args.twin.resolve(),
            args.out,
            args.project_sha,
            max(1, min(args.count, 8)),
            generate,
            usage,
        )
        print(f"{len(written)} proposals written")
    else:
        report = select(args.twin.resolve(), args.lab.resolve(), args.proposals, args.out)
        print(
            f"{sum(1 for r in report['patches'].values() if r['kept'])} of "
            f"{len(report['patches'])} proposals kept"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
