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
}
PER_TASK = 3
MAX_SOURCE = 2000


def _extract(text: str) -> str | None:
    match = re.search(r"```(?:python)?\n(.*?)```", text, re.S)
    source = (match.group(1) if match else text).strip() + "\n"
    if "def solve(" not in source or len(source) > MAX_SOURCE:
        return None
    return source


def generate(output: Path, commit: str) -> dict[str, Any]:
    from aether_genesis.providers import GeminiClient

    client = GeminiClient.from_environment()
    candidates: dict[str, list[dict[str, Any]]] = {}
    for task, description in DESCRIPTIONS.items():
        candidates[task] = []
        for index in range(PER_TASK):
            prompt = (
                "Write one pure Python function `def solve(values):` (values is a list of integers). "
                f"Task: {description} Use no imports, no I/O, no globals. Variant {index + 1}: prefer a different "
                "approach from the obvious one. Return only the code in one ```python block."
            )
            try:
                result = client.generate(prompt, strong=False, response_mime_type="text/plain")
                source = _extract(result.text)
                candidates[task].append(
                    {"source": source, "model": result.model, "valid": source is not None}
                )
            except Exception as exc:  # noqa: BLE001 - a failed generation is recorded, not fatal
                candidates[task].append(
                    {"source": None, "model": None, "valid": False, "error": type(exc).__name__}
                )
    doc = {"source_commit": commit, "candidates": candidates}
    output.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
    return doc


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
    parser.add_argument("mode", choices=("generate", "run", "score"))
    parser.add_argument("--commit", required=True)
    parser.add_argument("--candidates", type=Path)
    parser.add_argument("--inputs", type=Path)
    parser.add_argument("--outputs", type=Path)
    parser.add_argument("--image")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    if args.mode == "generate":
        generate(args.output, args.commit)
    elif args.mode == "run":
        run(args.candidates, args.inputs, args.image, args.output, args.commit)
    else:
        doc = score(args.candidates, args.outputs, args.output, args.commit)
        if doc["candidate_secret_env"] or not doc["kernels_separate"]:
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
