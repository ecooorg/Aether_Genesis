"""Run Genesis' native whole-project evolution against the Reverse twin, measured by Lab."""
# Native arena entry point with task-aware SEI candidate synthesis.
from __future__ import annotations

import argparse
import difflib
import importlib
import json
import os
import shutil
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from aether_genesis.artifacts import ArtifactStore  # noqa: E402
from aether_genesis.evidence import EvidenceLedger  # noqa: E402
from aether_genesis.evolution import (  # noqa: E402
    CandidateRunner,
    EvolutionEngine,
    PopulationArchive,
)


def _single_edit(before: str, after: str) -> dict[str, str] | None:
    matcher = difflib.SequenceMatcher(a=before, b=after, autojunk=False)
    changes = [row for row in matcher.get_opcodes() if row[0] != "equal"]
    if not changes:
        return None
    _, a_start, _, b_start, _ = changes[0]
    _, _, a_end, _, b_end = changes[-1]
    find = before[a_start:a_end]
    replacement = after[b_start:b_end]
    if not find:
        if a_start < len(before):
            find = before[a_start:a_start + 1]
            replacement = after[b_start:b_end + 1]
        elif a_start > 0:
            find = before[a_start - 1:a_start]
            replacement = after[b_start - 1:b_end]
    if not find or before.count(find) != 1:
        return None
    if len(find.encode("utf-8")) > 16 * 1024:
        return None
    if len(replacement.encode("utf-8")) > 16 * 1024:
        return None
    return {"find": find, "replace": replacement}



def _evaluator_evidence(runner: Any) -> dict[str, str]:
    """Bind candidate-evaluation evidence to the exact source and Lab evaluator revisions."""
    source_commit = os.environ.get("GITHUB_SHA", "")
    if len(source_commit) != 40 or any(char not in "0123456789abcdef" for char in source_commit):
        raise RuntimeError("author_workflow_source_commit_missing_or_invalid")
    provenance = runner.evaluator_provenance()
    if not isinstance(provenance, dict):
        raise RuntimeError("lab_evaluator_provenance_missing")
    revision = provenance.get("evaluator_revision")
    version = provenance.get("evaluator_version")
    if (
        not isinstance(revision, str)
        or len(revision) != 40
        or any(char not in "0123456789abcdef" for char in revision)
        or not isinstance(version, str)
        or not version
    ):
        raise RuntimeError("lab_evaluator_provenance_invalid")
    return {
        "source_commit": source_commit,
        "evaluator_revision": revision,
        "evaluator_version": version,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--twin", type=Path)
    parser.add_argument("--lab", type=Path)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--round-id", type=int)
    parser.add_argument("--package", type=Path)
    parser.add_argument("--task-id")
    parser.add_argument(
        "--snapshot-root", type=Path, default=Path(__file__).resolve().parents[1]
    )
    parser.add_argument(
        "--proposals", type=Path,
        default=Path(__file__).resolve().parents[1] / "artifacts" / "sei-proposals",
    )
    parser.add_argument("--count", type=int, default=12)
    parser.add_argument("--candidates", type=int, default=4)
    parser.add_argument("--search-seed", type=int)
    args = parser.parse_args(argv)

    if args.task_id:
        if args.package is None:
            parser.error("--package is required with --task-id")
        from aether_genesis.providers import GeminiClient  # noqa: I001
        from strategic_task_runner import synthesize_one  # noqa: I001
        try:
            client = GeminiClient.from_environment()
            def generate_task(prompt: str):
                result = client.generate(
                    prompt, strong=True, response_mime_type="application/json"
                )
                return result.text, {"requests": result.attempts, "tokens": result.total_tokens,
                                     "model": result.model, "key_slot": result.key_slot}
            result = synthesize_one(
                package_path=args.package.resolve(), twin_root=args.snapshot_root.resolve(),
                output_root=args.proposals.resolve(), task_id=args.task_id,
                executor="genesis", generate=generate_task,
            )
        except (OSError, ValueError, KeyError, TypeError, RuntimeError) as exc:
            print(f"SEI task failed closed: {type(exc).__name__}: {exc}", file=sys.stderr)
            return 5
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0
    if args.twin is None or args.lab is None or args.out is None or args.round_id is None:
        parser.error("legacy arena mode requires --twin, --lab, --out and --round-id")
    token = os.environ.get("ECOOORG_DATA_TOKEN", "")
    if not token:
        print("ECOOORG_DATA_TOKEN is required for Lab's private anchor", file=sys.stderr)
        return 2
    sys.path.insert(0, str((args.lab / "ops" / "arena").resolve()))
    runner = importlib.import_module("runner")

    runner.FAMILY = "reverse"
    config = json.loads((args.lab / "config" / "arena.json").read_text(encoding="utf-8"))
    noise = config.get("acceptance", {}).get("aa_noise")
    if not isinstance(noise, (int, float)) or noise < 0:
        print("Lab A/A noise calibration missing; failing closed", file=sys.stderr)
        return 3
    seed = runner.anchor.derive_seed(token)
    stream_scores = ("round", "fresh")
    baseline_digest = runner._tree_digest(args.twin)
    baseline_scores = {}
    for stream in stream_scores:
        measured = runner.score_project_tree(
            args.twin, seed, args.round_id, args.count, stream=stream
        )
        if measured.get("status") != "scored":
            print("Lab rejected baseline twin: " + str(measured.get("reason")), file=sys.stderr)
            return 4
        baseline_scores[stream] = float(measured["score"])

    def evaluate_tree(tree: Path) -> float:
        if runner._tree_digest(tree) == baseline_digest:
            return 0.0
        gains = []
        for stream in stream_scores:
            measured = runner.score_project_tree(
                tree, seed, args.round_id, args.count, stream=stream
            )
            if measured.get("status") != "scored":
                raise RuntimeError(
                    "Lab rejected project snapshot: " + str(measured.get("reason"))
                )
            if measured.get("failed", 0) != 0:
                return min(baseline_scores.values()) - 1.0
            gains.append(float(measured["score"]) - baseline_scores[stream])
        return min(gains)

    args.out.mkdir(parents=True, exist_ok=True)
    candidate_dir = args.out / "candidates"
    if candidate_dir.exists():
        shutil.rmtree(candidate_dir)
    ledger = EvidenceLedger(args.out / "evidence.sqlite3")
    archive = PopulationArchive(ledger, ArtifactStore(args.out / "artifacts"))
    engine = EvolutionEngine(ledger, archive, CandidateRunner())
    result = engine.evolve_project_tree(
        args.twin,
        evaluate_tree=evaluate_tree,
        experiment_id=f"genesis-cross-reverse-{args.round_id}",
        max_candidates=args.candidates,
        seed=args.search_seed if args.search_seed is not None else args.round_id,
        minimum_quality_delta=2.0 * float(noise),
        candidate_output_dir=candidate_dir,
    )

    patches_dir = args.out / "patches"
    patches_dir.mkdir(exist_ok=True)
    baseline_files = {
        item.relative_to(args.twin).as_posix(): item
        for item in args.twin.rglob("*")
        if item.is_file()
        and item.suffix in {".py", ".ts", ".tsx", ".js", ".mjs"}
        and item.name != "MANIFEST.json"
    }
    written = 0
    for index, row in enumerate(result["results"]):
        if row.get("accepted") is not True:
            continue
        candidate_root = candidate_dir / f"candidate-{index:03d}"
        edits: list[dict[str, str]] = []
        for path, original in sorted(baseline_files.items()):
            candidate = candidate_root / path
            if not candidate.is_file():
                continue
            before = original.read_text(encoding="utf-8")
            after = candidate.read_text(encoding="utf-8")
            if before == after:
                continue
            edit = _single_edit(before, after)
            if edit is None:
                edits = []
                break
            edits.append({"path": path, **edit})
        if not edits or len(edits) > 8:
            continue
        patch = {"schema": "arena-patch@1", "twin": "aether_reverse", "edits": edits}
        name = f"genesis-{index:03d}.json"
        (patches_dir / name).write_text(
            json.dumps(patch, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        written += 1
    report: dict[str, Any] = {
        "schema": "native-arena-report@1",
        "family": "genesis",
        "target": "reverse/twin",
        "round_id": args.round_id,
        "search_seed": args.search_seed if args.search_seed is not None else args.round_id,
        "noise": noise,
        "result": result,
        "patches_written": written,
        **_evaluator_evidence(runner),
    }
    (args.out / "arena-patch-report.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({"status": result["status"], "candidates": result["candidate_count"],
                      "patches_written": written}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
