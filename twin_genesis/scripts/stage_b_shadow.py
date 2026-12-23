# ruff: noqa: E501
"""Stage B shadow evolution (owner request 2026-12-18: shadow evolution with full functionality).

Runs only when the signed Stage B gate of the current main commit says GO (checked by the workflow before any
candidate is generated). Model-generated candidate programs are then generated, executed and scored exactly as
Stage B would, but nothing is ever promoted, merged or reused as a parent: the result is a signed shadow report.

* ``generate`` (Gemini secrets, no Docker, no holdout): asks the model cascade for ``solve(values)`` programs for the
  public task descriptions; never sees holdout data.
* ``run`` (candidate VM, no secrets): executes every candidate in the rootless worker on holdout inputs (no labels).
* ``score`` (evaluator VM, holdout secret): scores against labels that never leave the evaluator.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

import holdout_evaluator as H  # noqa: E402

DESCRIPTIONS = {
    "sum_of_values": "Return the sum of the integers in the list (0 for an empty list).",
    "maximum_or_zero": "Return the largest integer in the list, or 0 for an empty list.",
    "count_distinct": "Return how many distinct integers the list contains.",
    "count_positive_even": "Return how many integers in the list are positive and even.",
    "second_largest_distinct": "Return the second largest DISTINCT value in the list, or 0 if there are fewer than two distinct values.",
    "rising_subsequence_gap2": "Return the length of the longest subsequence whose consecutive chosen values each rise by at least 2; 0 for an empty list.",
    "subarrays_summing_to_3": "Return the number of non-empty contiguous subarrays whose sum equals 3.",
    "zigzag_subsequence": "Return the length of the longest subsequence whose consecutive chosen values strictly alternate between rising and falling (each step changes by at least 1); 0 for an empty list.",
    "balanced_mod3_run": "Return the length of the longest contiguous subarray with as many values divisible by 3 (Python %) as values not divisible by 3; 0 if there is none.",
    "max_product_pair": "Return the largest product values[i] * values[j] over index pairs i < j; 0 if the list has fewer than two values.",
}
PER_TASK = 3
MAX_SOURCE = 2000


def _extract(text: str) -> str | None:
    match = re.search(r"```(?:python)?\n(.*?)```", text, re.S)
    source = (match.group(1) if match else text).strip() + "\n"
    if "def solve(" not in source or len(source) > MAX_SOURCE:
        return None
    return source


def load_archive(directory: Path | None) -> dict[str, Any]:
    """The persistent population (artifact ``genesis-population``): best program per task and its score."""
    archive: dict[str, Any] = {}
    if directory is None or not (directory / "archive").is_dir():
        return archive
    for path in sorted((directory / "archive").glob("*.json")):
        archive[path.stem] = json.loads(path.read_text(encoding="utf-8"))
    return archive


LANGUAGE = (
    "The sandbox accepts only this Python subset (anything else is refused): one function "
    "`def solve(values):`; statements def/return/assignment/augmented assignment/if/for/while/break/"
    "continue/pass; expressions with names, constants, arithmetic (+ - * / // % **), comparisons, "
    "and/or/not, conditional expressions, lists, tuples, dicts, sets, indexing and slicing; calls only "
    "to abs all any bool dict enumerate float int len list max min range reversed round set sorted str "
    "sum tuple zip. NOT allowed: comprehensions, generator expressions, lambda, nested functions, "
    "method calls such as .append/.get/.add (use list concatenation, `d[k] = d[k] + 1 if k in d else 1`), "
    "imports, try, with, classes."
)


def _prompt(
    description: str,
    index: int,
    parent: dict[str, Any] | None,
    cases: int,
    rejections: list[str] | None = None,
) -> str:
    head = (
        "Write one pure Python function `def solve(values):` (values is a list of integers). "
        f"Task: {description} {LANGUAGE}"
    )
    if rejections:
        head += " Earlier programs for this task were refused or failed with: " + "; ".join(
            rejections[:3]
        )
    if parent and parent.get("source") and index > 0:
        # mutation of the archived parent: it never sees hidden cases, only its own score
        return (
            f"{head} Here is the current best program from earlier generations; it is correct on "
            f"{parent['correct']} of {cases} hidden test cases. Find its mistake or edge case and return an "
            "improved version (keep what works)."
            f"\n```python\n{parent['source']}```\nReturn only the code in one ```python block."
        )
    return f"{head} Variant {index + 1}: prefer a different approach from the obvious one. Return only the code in one ```python block."


TASKS_PER_CYCLE = 3
CALL_PAUSE_SECONDS = 4.0


def focus_tasks(archive: dict[str, Any], archive_dir: Path | None) -> list[str]:
    """2026-12-19: 30 model calls per cycle exceeded the per-minute quota (most calls failed with
    GeminiRequestError). Each cycle now works on TASKS_PER_CYCLE unsolved tasks, rotating by generation
    so every unsolved task is visited; solved tasks are left alone until all are solved."""

    def solved(task: str) -> bool:
        best = (archive.get(task) or {}).get("best") or {}
        return best.get("correct") is not None and best.get("correct") == best.get("cases")

    open_tasks = [task for task in DESCRIPTIONS if not solved(task)] or list(DESCRIPTIONS)
    history = archive_dir / "generations.jsonl" if archive_dir else None
    generation = sum(1 for _ in history.open()) if history and history.exists() else 0
    start = (generation * TASKS_PER_CYCLE) % len(open_tasks)
    ordered = open_tasks[start:] + open_tasks[:start]
    return ordered[:TASKS_PER_CYCLE]


def _generate_paced(client: Any, prompt: str) -> Any:
    """One call with a pause before it and one retry after a longer pause (rate limits)."""
    import time

    time.sleep(CALL_PAUSE_SECONDS)
    try:
        return client.generate(prompt, strong=False, response_mime_type="text/plain")
    except Exception:  # noqa: BLE001 - one retry, then the caller records the failure
        time.sleep(25)
        return client.generate(prompt, strong=False, response_mime_type="text/plain")


def generate(output: Path, commit: str, archive_dir: Path | None = None) -> dict[str, Any]:
    from aether_genesis.providers import GeminiClient

    client = GeminiClient.from_environment()
    archive = load_archive(archive_dir)
    candidates: dict[str, list[dict[str, Any]]] = {task: [] for task in DESCRIPTIONS}
    for task in focus_tasks(archive, archive_dir):
        description = DESCRIPTIONS[task]
        parent = (archive.get(task) or {}).get("best")
        for index in range(PER_TASK):
            prompt = _prompt(
                description,
                index,
                parent,
                H.CASES_PER_TASK,
                (archive.get(task) or {}).get("last_rejections"),
            )
            mutated = bool(parent and parent.get("source") and index > 0)
            try:
                result = _generate_paced(client, prompt)
                source = _extract(result.text)
                candidates[task].append(
                    {
                        "source": source,
                        "model": result.model,
                        "valid": source is not None,
                        "parent_sha256": parent.get("source_sha256")
                        if mutated and parent
                        else None,
                    }
                )
            except Exception as exc:  # noqa: BLE001 - a failed generation is recorded, not fatal
                candidates[task].append(
                    {"source": None, "model": None, "valid": False, "error": type(exc).__name__}
                )
    doc = {"source_commit": commit, "candidates": candidates}
    output.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
    summary = {
        task: {
            "valid": sum(1 for i in items if i.get("valid")),
            "errors": sorted({i["error"] for i in items if i.get("error")}),
        }
        for task, items in candidates.items()
    }
    print(json.dumps({"generated": summary}, sort_keys=True))
    return doc


def archive_generation(
    archive_dir: Path, candidates_path: Path, report_path: Path, run_id: str
) -> dict[str, Any]:
    """Fold one scored generation into the population; a task's best is replaced only by a strictly
    better hidden score (the evaluator VM's verdict). Writes archive/<task>.json, generations.jsonl,
    README.md. Returns the summary line."""
    archive = load_archive(archive_dir)
    candidates = json.loads(candidates_path.read_text())["candidates"]
    report = json.loads(report_path.read_text())
    generation = (
        1 + sum(1 for _ in (archive_dir / "generations.jsonl").open())
        if (archive_dir / "generations.jsonl").exists()
        else 1
    )
    now = datetime.now(UTC).isoformat()
    improvements = []
    (archive_dir / "archive").mkdir(parents=True, exist_ok=True)
    for task, scored in report["tasks"].items():
        entry = archive.get(task) or {
            "task": task,
            "description": DESCRIPTIONS.get(task),
            "history": [],
        }
        if (entry.get("best") or {}).get("correct") == 0:
            entry.pop("best")  # 2026-12-19: zero-score parents from before the rule are dropped
        best = entry.get("best") or {"correct": -1}
        attempted = [s for s in scored["candidates"] if s.get("status") != "not_generated"]
        if attempted:
            # feedback for the next prompt: why programs were refused or failed (no hidden data)
            entry["last_rejections"] = sorted(
                {
                    f"{s.get('status')}: {s.get('error')}"
                    if s.get("error")
                    else f"{s.get('status')}"
                    for s in attempted
                    if s.get("status") != "completed" or s.get("correct", 0) == 0
                }
            )[:3]
        for item, score in zip(candidates.get(task, []), scored["candidates"], strict=False):
            if not item.get("valid") or score["correct"] <= max(best["correct"], 0):
                continue  # 2026-12-19: a refused or wholly wrong program (0 correct) never becomes a parent
            best = {
                "source": item["source"],
                "source_sha256": score["source_sha256"],
                "correct": score["correct"],
                "cases": score["cases"],
                "model": item.get("model"),
                "parent_sha256": item.get("parent_sha256"),
                "generation": generation,
                "run_id": run_id,
                "at": now,
            }
        if best.get("generation") == generation:
            previous = (entry.get("best") or {}).get("correct")
            improvements.append(
                {
                    "task": task,
                    "from": previous,
                    "to": best["correct"],
                    "mutation": bool(best.get("parent_sha256")),
                    # 2026-12-19 (owner): the journal keeps every improvement itself, not only the current best
                    "source": best["source"],
                    "source_sha256": best["source_sha256"],
                    "parent_sha256": best.get("parent_sha256"),
                    "model": best.get("model"),
                }
            )
            entry["history"] = (entry.get("history") or []) + [
                {
                    k: best[k]
                    for k in (
                        "generation",
                        "correct",
                        "cases",
                        "source_sha256",
                        "parent_sha256",
                        "at",
                    )
                }
            ]
            entry["best"] = best
            (archive_dir / "archive" / f"{task}.json").write_text(
                json.dumps(entry, indent=2, sort_keys=True) + "\n", encoding="utf-8"
            )
            archive[task] = entry
        elif attempted:
            (archive_dir / "archive" / f"{task}.json").write_text(
                json.dumps(entry, indent=2, sort_keys=True) + "\n", encoding="utf-8"
            )
            archive[task] = entry
    population = {
        task: (archive.get(task) or {}).get("best", {}).get("correct") for task in DESCRIPTIONS
    }
    line = {
        "generation": generation,
        "at": now,
        "run_id": run_id,
        "source_commit": report.get("source_commit"),
        "improvements": improvements,
        "best_correct": population,
        "solved": sum(1 for v in population.values() if v == H.CASES_PER_TASK),
        "total_correct": sum(v or 0 for v in population.values()),
    }
    with (archive_dir / "generations.jsonl").open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(line, sort_keys=True) + "\n")
    rows = "\n".join(
        f"| {task} | {population[task] if population[task] is not None else '-'} / {H.CASES_PER_TASK} |"
        for task in DESCRIPTIONS
    )
    (archive_dir / "README.md").write_text(
        "# Genesis evolution lineage\n\nPopulation of the Stage B shadow evolution (written by stage-b-shadow.yml; "
        "never merged into main). Each task keeps its best program; a new program replaces it only with a strictly "
        "better score on the secret holdout, judged on a separate evaluator VM. Mutations start from the archived best.\n\n"
        f"Generation {generation} at {now}: {line['solved']} of {len(DESCRIPTIONS)} tasks fully solved, "
        f"{line['total_correct']} of {len(DESCRIPTIONS) * H.CASES_PER_TASK} hidden cases correct.\n\n"
        "| task | best (hidden cases) |\n|---|---|\n"
        + rows
        + "\n\nHistory: generations.jsonl; programs: archive/<task>.json.\n",
        encoding="utf-8",
    )
    print(
        json.dumps({k: line[k] for k in ("generation", "solved", "total_correct", "improvements")})
    )
    return line


def run(
    candidates_path: Path, inputs_path: Path, image: str, output: Path, commit: str
) -> dict[str, Any]:
    from aether_genesis.sandbox import DockerRootlessRunner, DockerSandboxConfig

    runner = DockerRootlessRunner(DockerSandboxConfig(image=image, enabled=True))
    candidates = json.loads(candidates_path.read_text())["candidates"]
    inputs = json.loads(inputs_path.read_text())
    results: dict[str, list[dict[str, Any]]] = {}
    for task, items in candidates.items():
        results[task] = []
        for item in items:
            if not item.get("valid"):
                results[task].append({"status": "not_generated", "values": []})
                continue
            outcome = runner.run(item["source"].encode(), inputs["inputs"][task])
            results[task].append(
                {
                    "status": outcome.status,
                    "error": outcome.error,
                    "values": [r.get("value") for r in outcome.results],
                }
            )
    doc = {
        "source_commit": commit,
        "candidate_boot_id": H.boot_id(),
        "candidate_secret_env": H.secret_names(),
        "evaluator_boot_id_seen": inputs["evaluator_boot_id"],
        "results": results,
    }
    output.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
    return doc


def score(candidates_path: Path, outputs_path: Path, output: Path, commit: str) -> dict[str, Any]:
    seed = H._seed()
    cases = H.corpus(seed)
    produced = json.loads(outputs_path.read_text())
    candidates = json.loads(candidates_path.read_text())["candidates"]
    tasks = {}
    for task, rows in cases.items():
        expected = [H.REFERENCE[task](values) for values in rows]
        scored = []
        for item, got in zip(
            candidates.get(task, []), produced["results"].get(task, []), strict=False
        ):
            correct = sum(
                1 for a, b in zip(got.get("values", []), expected, strict=False) if a == b
            )
            scored.append(
                {
                    "model": item.get("model"),
                    "status": got.get("status"),
                    "error": (got.get("error") or "")[:200] or None,
                    "correct": correct,
                    "cases": len(rows),
                    "source_sha256": H.hashlib.sha256(
                        (item.get("source") or "").encode()
                    ).hexdigest(),
                }
            )
        best = max((s["correct"] for s in scored), default=0)
        tasks[task] = {"candidates": scored, "best_correct": best, "solved": best == len(rows)}
    separate = (
        produced["candidate_boot_id"] != produced["evaluator_boot_id_seen"]
        and produced["candidate_boot_id"] != H.boot_id()
    )
    doc = {
        "schema_version": 1,
        "source_commit": commit,
        "mode": "shadow",
        "promoted": False,
        "kernels_separate": separate,
        "candidate_secret_env": produced["candidate_secret_env"],
        "tasks": tasks,
        "solved": sum(1 for t in tasks.values() if t["solved"]),
        "task_count": len(tasks),
        "corpus_sha256": H.commitment(cases, seed),
    }
    output.write_text(json.dumps(doc, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                k: doc[k]
                for k in ("solved", "task_count", "kernels_separate", "candidate_secret_env")
            }
        )
    )
    return doc


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("generate", "run", "score", "archive"))
    parser.add_argument("--archive", type=Path)
    parser.add_argument("--report", type=Path)
    parser.add_argument("--run-id", default="local")
    parser.add_argument("--commit", required=True)
    parser.add_argument("--candidates", type=Path)
    parser.add_argument("--inputs", type=Path)
    parser.add_argument("--outputs", type=Path)
    parser.add_argument("--image")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    if args.mode == "generate":
        generate(args.output, args.commit, args.archive)
    elif args.mode == "archive":
        line = archive_generation(args.archive, args.candidates, args.report, args.run_id)
        changes = ", ".join(f"{i['task']} {i['from']}->{i['to']}" for i in line["improvements"])
        line["message"] = (
            f"evo(genesis): generation {line['generation']}: {changes or 'no improvement'}"
        )
        args.output.write_text(json.dumps(line, indent=2) + "\n", encoding="utf-8")
    elif args.mode == "run":
        run(args.candidates, args.inputs, args.image, args.output, args.commit)
    else:
        doc = score(args.candidates, args.outputs, args.output, args.commit)
        if doc["candidate_secret_env"] or not doc["kernels_separate"]:
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
