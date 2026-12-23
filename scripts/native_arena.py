"""Run Genesis' native whole-project evolution against a canonical project twin, measured by Lab."""
# Native arena entry point with task-aware SEI candidate synthesis.
from __future__ import annotations

import argparse
import difflib
import hashlib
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


def _target_label(twin: Path) -> str:
    """Return the exact receiver path used by the author workflow."""
    return Path(twin).as_posix()


def _metric_target_seed(project_root: Path, seed: int, target: str, attempts: int = 2048) -> int:
    """Choose a deterministic seed that makes a Lab-measured module the first mutation target."""
    root = Path(project_root).resolve()
    ignored = {".git", "node_modules", "__pycache__", ".venv"}
    source_files = []
    for item in root.rglob("*.py"):
        relative = item.relative_to(root)
        if any(part in ignored for part in relative.parts):
            continue
        if item.is_symlink():
            raise ValueError("project tree contains symlink")
        if item.is_file():
            source_files.append(relative.as_posix())
    if target not in source_files:
        raise ValueError(f"metric_target_missing:{target}")
    for offset in range(attempts):
        candidate_seed = seed + offset
        ordered = sorted(
            source_files,
            key=lambda relative: hashlib.sha256(
                f"{candidate_seed}:{relative}".encode()
            ).digest(),
        )
        if ordered[0] == target:
            return candidate_seed
    raise RuntimeError(f"metric_target_not_prioritized:{target}")


def _single_edit(before: str, after: str) -> dict[str, str] | None:
    """Create one receiver-safe edit, expanding context until the find text is unique."""
    matcher = difflib.SequenceMatcher(a=before, b=after, autojunk=False)
    opcodes = matcher.get_opcodes()
    changed = [index for index, row in enumerate(opcodes) if row[0] != "equal"]
    if not changed:
        return None
    first, last = changed[0], changed[-1]
    _, a_start, _, b_start, _ = opcodes[first]
    _, _, a_end, _, b_end = opcodes[last]
    left = opcodes[first - 1] if first > 0 and opcodes[first - 1][0] == "equal" else None
    right = (
        opcodes[last + 1]
        if last + 1 < len(opcodes) and opcodes[last + 1][0] == "equal"
        else None
    )
    while True:
        find = before[a_start:a_end]
        replacement = after[b_start:b_end]
        find_bytes = len(find.encode("utf-8"))
        replacement_bytes = len(replacement.encode("utf-8"))
        if find and before.count(find) == 1:
            if find_bytes <= 16 * 1024 and replacement_bytes <= 16 * 1024:
                return {"find": find, "replace": replacement}
            return None
        if find_bytes > 16 * 1024 or replacement_bytes > 16 * 1024:
            return None
        expanded = False
        if left is not None:
            available = min(a_start - left[1], b_start - left[3])
            if available > 0:
                take = min(32, available)
                a_start -= take
                b_start -= take
                expanded = True
        if right is not None:
            available = min(right[2] - a_end, right[4] - b_end)
            if available > 0:
                take = min(32, available)
                a_end += take
                b_end += take
                expanded = True
        if not expanded:
            return None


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
        from strategic_task_runner import TREE_RESPONSE_SCHEMA, synthesize_tree  # noqa: I001
        try:
            client = GeminiClient.from_environment()
            def generate_task(prompt: str):
                result = client.generate(
                    prompt, strong=True, response_mime_type="application/json",
                    response_schema=TREE_RESPONSE_SCHEMA
                )
                return result.text, {"requests": result.attempts, "tokens": result.total_tokens,
                                     "model": result.model, "key_slot": result.key_slot}
            result = synthesize_tree(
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
    candidate_budget = max(1, min(16, int(args.candidates)))
    metric_targets = ("aether/core/outcome_predictor.py",)
    seed_base = args.search_seed if args.search_seed is not None else args.round_id
    candidate_results: list[dict[str, Any]] = []
    candidate_seeds: list[dict[str, Any]] = []
    baseline_sha256 = None
    baseline_quality = None
    selected_parent_sha256 = None
    batch_index = 0
    while len(candidate_results) < candidate_budget and batch_index < candidate_budget * 2:
        metric_target = metric_targets[batch_index % len(metric_targets)]
        batch_seed = _metric_target_seed(
            args.twin, seed_base + batch_index * 2048, metric_target
        )
        candidate_seeds.append({"target": metric_target, "seed": batch_seed})
        batch_limit = min(2, candidate_budget - len(candidate_results))
        batch_dir = candidate_dir / f"batch-{batch_index:02d}"
        batch_result = engine.evolve_project_tree(
            args.twin,
            evaluate_tree=evaluate_tree,
            experiment_id=f"genesis-cross-reverse-{args.round_id}-batch-{batch_index}",
            max_candidates=batch_limit,
            seed=batch_seed,
            minimum_quality_delta=2.0 * float(noise),
            candidate_output_dir=batch_dir,
        )
        if batch_result.get("status") != "completed":
            result_status = str(batch_result.get("status", "failed"))
            break
        if baseline_sha256 is None:
            baseline_sha256 = batch_result.get("baseline_sha256")
            baseline_quality = float(batch_result["baseline_quality"])
        elif (
            batch_result.get("baseline_sha256") != baseline_sha256
            or float(batch_result["baseline_quality"]) != baseline_quality
        ):
            raise RuntimeError("baseline_changed_between_metric_target_batches")
        for local_index, row in enumerate(batch_result.get("results", [])):
            global_index = len(candidate_results)
            candidate_row = dict(row)
            candidate_row["candidate_index"] = global_index
            candidate_row["metric_target"] = metric_target
            candidate_row["search_seed"] = batch_seed
            source_candidate = batch_dir / f"candidate-{local_index:03d}"
            if source_candidate.is_dir():
                shutil.copytree(
                    source_candidate, candidate_dir / f"candidate-{global_index:03d}"
                )
            candidate_results.append(candidate_row)
        selected_parent_sha256 = batch_result.get(
            "selected_parent_sha256", selected_parent_sha256
        )
        shutil.rmtree(batch_dir, ignore_errors=True)
        batch_index += 1
    else:
        result_status = "completed"
    result = {
        "status": result_status,
        "strategy": (
            "genesis.deterministic-python-mutator+population-archive:"
            "metric-targeted-batches"
        ),
        "baseline_sha256": baseline_sha256,
        "baseline_quality": baseline_quality,
        "candidate_count": len(candidate_results),
        "selected_parent_sha256": selected_parent_sha256,
        "candidate_output_dir": str(candidate_dir),
        "metric_targets": list(metric_targets),
        "candidate_seeds": candidate_seeds,
        "results": candidate_results,
    }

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
    patch_extraction_failures: list[dict[str, str]] = []
    for index, row in enumerate(result["results"]):
        if row.get("accepted") is not True:
            continue
        candidate_root = candidate_dir / f"candidate-{index:03d}"
        if not candidate_root.is_dir():
            patch_extraction_failures.append({
                "candidate_sha256": str(row.get("candidate_sha256", "")),
                "mutation": str(row.get("mutation", "")),
                "reason": "candidate_tree_missing",
            })
            continue
        edits: list[dict[str, str]] = []
        failure_reason = ""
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
                failure_reason = "no_unique_single_edit"
                break
            edits.append({"path": path, **edit})
        if failure_reason or not edits or len(edits) > 8:
            reason = failure_reason
            if not reason:
                reason = "edit_limit_exceeded" if len(edits) > 8 else "no_file_diff"
            patch_extraction_failures.append({
                "candidate_sha256": str(row.get("candidate_sha256", "")),
                "mutation": str(row.get("mutation", "")),
                "reason": reason,
            })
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
        "target": _target_label(args.twin),
        "round_id": args.round_id,
        "search_seed": seed_base,
        "candidate_seeds": candidate_seeds,
        "metric_targets": list(metric_targets),
        "noise": noise,
        "result": result,
        "patches_written": written,
        "patch_extraction_failures": patch_extraction_failures,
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
