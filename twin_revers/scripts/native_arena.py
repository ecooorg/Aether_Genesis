"""Run Reverse's native evolution mechanism against either canonical project twin."""
# Native arena entry point with task-aware SEI candidate synthesis.
from __future__ import annotations

import argparse
import copy
import difflib
import json
import os
import shutil
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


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



def _cross_evolution_intervention() -> str:
    """Keep per-file candidate prompts causally aligned with the measured objective."""
    return (
        "Improve Genesis parent-selection performance with a bounded, behaviorally relevant "
        "change to the selected source file only when that file directly influences parent "
        "selection. Do not change unrelated files merely to produce a candidate. Preserve "
        "compatibility, security, lifecycle, provenance and rollback invariants."
    )


PARENT_SELECTION_TARGET = "src/aether_genesis/parent_selection.py"


def _target_label(twin: Path) -> str:
    """Return the exact receiver path used by the author workflow."""
    return Path(twin).as_posix()


def _targeted_candidate_plan(seed: int, count: int) -> list[dict[str, Any]]:
    """Create independent candidate attempts against the module measured by Lab."""
    if not 1 <= count <= 8 or seed < 0:
        raise ValueError("invalid_targeted_candidate_plan")
    return [
        {
            "candidate_index": index,
            "search_seed": seed + index,
            "target": PARENT_SELECTION_TARGET,
            "max_files": 1,
        }
        for index in range(count)
    ]


def _cross_evolution_objective(noise: float, seed: int) -> tuple[str, list[str]]:
    """Make the independent two-stream acceptance rule explicit in each author prompt."""
    threshold = 2 * noise
    expected_effect = (
        f"Search seed {seed}. Improve both Lab hidden-anchor and fresh-set parent-selection "
        f"scores by more than {threshold:.6f} on each stream. Never trade a gain on one stream "
        "for a regression on the other; introduce no new failures."
    )
    risk_factors = [
        "behavioral regression",
        "compatibility",
        "security",
        f"per-stream minimum gain threshold: {threshold:.6f}",
    ]
    return expected_effect, risk_factors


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
    parser.add_argument("--snapshot-root", type=Path, default=ROOT)
    parser.add_argument("--proposals", type=Path, default=ROOT / "artifacts" / "sei-proposals")
    parser.add_argument("--count", type=int, default=12)
    parser.add_argument(
        "--max-files",
        type=int,
        default=4,
        help="total candidate budget (1-8); each independent attempt targets measured ParentSelector",
    )
    parser.add_argument("--search-seed", type=int)
    args = parser.parse_args(argv)

    if args.task_id:
        if args.package is None:
            parser.error("--package is required with --task-id")
        from aether.llm import gemini_client
        from strategic_task_runner import TREE_RESPONSE_SCHEMA, synthesize_tree
        before = (gemini_client._CALLS_THIS_PULSE, gemini_client._TOKENS_THIS_PULSE)
        def generate_task(prompt: str):
            answer = gemini_client.generate(prompt, deep=True, response_schema=TREE_RESPONSE_SCHEMA)
            after = (gemini_client._CALLS_THIS_PULSE, gemini_client._TOKENS_THIS_PULSE)
            return answer, {"requests": after[0] - before[0], "tokens": after[1] - before[1]}
        try:
            result = synthesize_tree(
                package_path=args.package.resolve(), twin_root=args.snapshot_root.resolve(),
                output_root=args.proposals.resolve(), task_id=args.task_id,
                executor="reverse", generate=generate_task,
            )
        except (OSError, ValueError, KeyError, TypeError) as exc:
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
    import runner  # noqa: E402

    from aether.config_loader import load_settings  # noqa: E402
    from aether.core.critic import mental_simulation  # noqa: E402
    from aether.core.evolution import run_project_evolution  # noqa: E402
    from aether.llm.gemini_client import generate  # noqa: E402
    from aether.storage.schemas import ConsciousHypothesis  # noqa: E402

    runner.FAMILY = "genesis"
    config = json.loads((args.lab / "config" / "arena.json").read_text(encoding="utf-8"))
    noise = config.get("acceptance", {}).get("aa_noise_genesis")
    if not isinstance(noise, (int, float)) or noise < 0:
        print("Lab Genesis A/A noise calibration missing; failing closed", file=sys.stderr)
        return 3
    seed = runner.anchor.derive_seed(token)

    search_seed = args.search_seed if args.search_seed is not None else args.round_id
    candidate_plan = _targeted_candidate_plan(
        search_seed, max(1, min(8, int(args.max_files)))
    )
    critic_settings = copy.deepcopy(load_settings())
    critic_settings["security"]["allowed_evolution_paths"] = ["**"]

    def evaluate_tree(tree: Path) -> dict[str, Any]:
        if tree.resolve() == args.twin.resolve():
            return {"ok": True, "accepted": True, "baseline": True}
        measured = runner.postcheck_project(
            args.twin, tree, seed, args.round_id, args.count, float(noise)
        )
        return {
            **measured,
            "ok": measured.get("status") in {"verified", "rejected"},
            "accepted": measured.get("accepted") is True,
        }

    args.out.mkdir(parents=True, exist_ok=True)
    candidate_dir = args.out / "candidates"
    if candidate_dir.exists():
        shutil.rmtree(candidate_dir)
    candidate_results: list[dict[str, Any]] = []
    critic_batches: list[dict[str, Any]] = []
    baseline = None
    selected_parent_sha256 = None
    result_status = "completed"
    for plan in candidate_plan:
        expected_effect, risk_factors = _cross_evolution_objective(
            float(noise), plan["search_seed"]
        )
        hypothesis = ConsciousHypothesis(
            target_component=plan["target"],
            intervention=_cross_evolution_intervention(),
            expected_effect=expected_effect,
            risk_factors=risk_factors,
            stop_rule="reject any candidate that fails Lab post-check or source integrity",
        )
        critic_result = mental_simulation(hypothesis, critic_settings)
        critic_batches.append({
            "candidate_index": plan["candidate_index"],
            "search_seed": plan["search_seed"],
            "result": critic_result,
        })
        if critic_result.get("approved") is not True:
            candidate_results.append({
                "candidate_index": plan["candidate_index"],
                "target": plan["target"],
                "search_seed": plan["search_seed"],
                "status": "critic_rejected",
                "accepted": False,
            })
            continue
        batch_dir = candidate_dir / f"batch-{plan['candidate_index']:02d}"
        batch_result = run_project_evolution(
            hypothesis,
            critic_result,
            args.twin,
            evaluate_tree=evaluate_tree,
            max_files=plan["max_files"],
            candidate_output_dir=batch_dir,
            seed=plan["search_seed"],
        )
        if batch_result.get("status") != "completed":
            result_status = str(batch_result.get("status", "failed"))
            shutil.rmtree(batch_dir, ignore_errors=True)
            break
        if baseline is None:
            baseline = batch_result.get("baseline")
        elif batch_result.get("baseline") != baseline:
            raise RuntimeError("baseline_changed_between_metric_target_batches")
        for local_index, row in enumerate(batch_result.get("results", [])):
            candidate_index = plan["candidate_index"]
            candidate_row = dict(row)
            candidate_row["candidate_index"] = candidate_index
            candidate_row["search_seed"] = plan["search_seed"]
            candidate_row["metric_target"] = plan["target"]
            source_candidate = batch_dir / f"candidate-{local_index:03d}"
            if source_candidate.is_dir():
                shutil.copytree(
                    source_candidate, candidate_dir / f"candidate-{candidate_index:03d}"
                )
            candidate_results.append(candidate_row)
        selected_parent_sha256 = batch_result.get(
            "selected_parent_sha256", selected_parent_sha256
        )
        shutil.rmtree(batch_dir, ignore_errors=True)
    result = {
        "status": result_status,
        "strategy": "reverse.generate_candidate_patch+critic-gated:metric-targeted-batches",
        "baseline": baseline,
        "candidate_count": sum(
            1 for row in candidate_results if row.get("status") != "critic_rejected"
        ),
        "attempt_count": len(candidate_plan),
        "selected_parent_sha256": selected_parent_sha256,
        "candidate_output_dir": str(candidate_dir),
        "metric_target": PARENT_SELECTION_TARGET,
        "candidate_seeds": [plan["search_seed"] for plan in candidate_plan],
        "results": candidate_results,
    }
    if not any(batch["result"].get("approved") is True for batch in critic_batches):
        print(json.dumps({"status": "critic_rejected", "critic_batches": critic_batches}))
        return 4
    critic_result = critic_batches[0]["result"]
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
    for row in result["results"]:
        if row.get("accepted") is not True:
            continue
        candidate_root = candidate_dir / f"candidate-{row['candidate_index']:03d}"
        if not candidate_root.is_dir():
            patch_extraction_failures.append({
                "candidate_sha256": str(row.get("candidate_sha256", "")),
                "candidate_index": str(row.get("candidate_index", "")),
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
                "candidate_index": str(row.get("candidate_index", "")),
                "reason": reason,
            })
            continue
        patch = {"schema": "arena-patch@1", "twin": "aether_genesis", "edits": edits}
        name = f"reverse-{row['candidate_index']:03d}.json"
        (patches_dir / name).write_text(
            json.dumps(patch, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
        written += 1
    report: dict[str, Any] = {
        "schema": "native-arena-report@1",
        "family": "reverse",
        "target": _target_label(args.twin),
        "round_id": args.round_id,
        "search_seed": args.search_seed if args.search_seed is not None else args.round_id,
        "critic": critic_result,
        "critic_batches": critic_batches,
        "candidate_seeds": [plan["search_seed"] for plan in candidate_plan],
        "metric_target": PARENT_SELECTION_TARGET,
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
    print(json.dumps({
        "status": result["status"],
        "candidates": result["candidate_count"],
        "patches_written": written,
    }))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
