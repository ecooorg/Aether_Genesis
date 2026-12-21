# ruff: noqa: E501
"""Secret holdout benchmark and separately operated evaluator (Stage B prerequisites, 2026-12-18).

The holdout corpus is derived from the repository secret ``AETHER_HOLDOUT_SEED`` (never printed, never written).
Only evaluator jobs receive the secret. The flow in ``evaluator.yml`` uses three GitHub-hosted VMs:

* ``inputs`` (evaluator VM 1): derives the holdout inputs and publishes them WITHOUT expected outputs;
* ``candidate`` (candidate VM, no secrets): runs candidate programs in the rootless worker on those inputs;
* ``score`` (evaluator VM 2): re-derives the expected outputs from the secret and scores the candidate outputs.

Candidate and evaluator never share a host kernel (each job is a separate VM; their kernel ``boot_id`` values are
recorded and must differ). Expected outputs (the holdout labels) never leave the evaluator VMs. ``manifest``
(``holdout.yml``) publishes a commitment to the corpus (sha256 over the canonical cases) that the workflow signs
in the public Sigstore log, so the benchmark is durable (same secret, same commitment) and externally attested.
"""

from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import os
import random
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

CASES_PER_TASK = 40


def _second_largest(values: list[int]) -> int:
    distinct = sorted(set(values))
    return distinct[-2] if len(distinct) > 1 else 0


def _lis_gap2(values: list[int]) -> int:
    best: list[int] = []
    for i, value in enumerate(values):
        best.append(1 + max((best[j] for j in range(i) if value - values[j] >= 2), default=0))
    return max(best, default=0)


def _subarrays_sum_3(values: list[int]) -> int:
    return sum(
        1 for i in range(len(values)) for j in range(i, len(values)) if sum(values[i : j + 1]) == 3
    )


def _zigzag1(values: list[int]) -> int:
    up: list[int] = []
    down: list[int] = []
    for i, value in enumerate(values):
        up.append(1 + max((down[j] for j in range(i) if value - values[j] >= 1), default=0))
        down.append(1 + max((up[j] for j in range(i) if values[j] - value >= 1), default=0))
    return max(up + down, default=0)


def _balanced_mod3(values: list[int]) -> int:
    best = 0
    for i in range(len(values)):
        balance = 0
        for j in range(i, len(values)):
            balance += 1 if values[j] % 3 == 0 else -1
            if balance == 0:
                best = max(best, j - i + 1)
    return best


def _max_product_pair(values: list[int]) -> int:
    if len(values) < 2:
        return 0
    return max(values[i] * values[j] for i in range(len(values)) for j in range(i + 1, len(values)))


REFERENCE = {
    "sum_of_values": lambda v: sum(v),
    "maximum_or_zero": lambda v: max(v) if v else 0,
    "count_distinct": lambda v: len(set(v)),
    "count_positive_even": lambda v: sum(1 for x in v if x > 0 and x % 2 == 0),
    "second_largest_distinct": _second_largest,
    # 2026-12-19: harder tasks so the shadow population has room to evolve (DP, prefix sums, pairs)
    "rising_subsequence_gap2": _lis_gap2,
    "subarrays_summing_to_3": _subarrays_sum_3,
    "zigzag_subsequence": _zigzag1,
    "balanced_mod3_run": _balanced_mod3,
    "max_product_pair": _max_product_pair,
}
CANDIDATES = {
    "sum_of_values": "def solve(values):\n    total = 0\n    for x in values:\n        total = total + x\n    return total\n",
    "maximum_or_zero": "def solve(values):\n    best = None\n    for x in values:\n        if best is None or x > best:\n            best = x\n    return 0 if best is None else best\n",
    "count_distinct": "def solve(values):\n    return len(set(values))\n",
    "count_positive_even": "def solve(values):\n    return len([x for x in values if x > 0 and x % 2 == 0])\n",
    # deliberately wrong on duplicates of the maximum: the evaluator must detect it on hidden cases
    "second_largest_distinct": "def solve(values):\n    s = sorted(values)\n    return s[-2] if len(s) > 1 else 0\n",
}


def _seed() -> bytes:
    seed = os.environ.get("AETHER_HOLDOUT_SEED", "")
    if len(seed) < 32:
        raise SystemExit(
            "AETHER_HOLDOUT_SEED (>= 32 characters) is required in evaluator jobs only"
        )
    return seed.encode()


def corpus(seed: bytes) -> dict[str, list[list[int]]]:
    cases: dict[str, list[list[int]]] = {}
    for task in sorted(REFERENCE):
        rng = random.Random(hmac.new(seed, task.encode(), hashlib.sha256).digest())
        cases[task] = [
            [rng.randint(-50, 50) for _ in range(rng.randint(0, 25))] for _ in range(CASES_PER_TASK)
        ]
    return cases


def commitment(cases: dict[str, list[list[int]]], seed: bytes) -> str:
    labelled = {
        task: [[values, REFERENCE[task](values)] for values in rows] for task, rows in cases.items()
    }
    return hashlib.sha256(
        json.dumps(labelled, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def boot_id() -> str:
    return Path("/proc/sys/kernel/random/boot_id").read_text().strip()


def secret_names() -> list[str]:
    return sorted(
        k
        for k in os.environ
        if any(s in k.upper() for s in ("HOLDOUT", "SEED", "GEMINI", "SECRET"))
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("manifest", "inputs", "candidate", "score"))
    parser.add_argument("--commit", required=True)
    parser.add_argument("--inputs", type=Path)
    parser.add_argument("--outputs", type=Path)
    parser.add_argument("--image")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    if args.mode == "manifest":
        seed = _seed()
        cases = corpus(seed)
        doc: dict[str, Any] = {
            "schema_version": 1,
            "source_commit": args.commit,
            "secret_benchmark_corpus": True,
            "externally_attested": True,
            "attestation": "this manifest is signed by holdout.yml with actions/attest (public Sigstore transparency log)",
            "corpus_sha256": commitment(cases, seed),
            "tasks": sorted(cases),
            "case_count": sum(len(rows) for rows in cases.values()),
            "storage": "derived from the repository secret AETHER_HOLDOUT_SEED; available only to evaluator jobs",
        }
    elif args.mode == "inputs":
        cases = corpus(_seed())
        doc = {"source_commit": args.commit, "evaluator_boot_id": boot_id(), "inputs": cases}
    elif args.mode == "candidate":
        from aether_genesis.sandbox import DockerRootlessRunner, DockerSandboxConfig

        received = json.loads(args.inputs.read_text())
        runner = DockerRootlessRunner(DockerSandboxConfig(image=args.image, enabled=True))
        outputs = {}
        for task, rows in received["inputs"].items():
            if task not in CANDIDATES:  # the boundary demo runs the fixed reference candidates only
                continue
            run = runner.run(CANDIDATES[task].encode(), rows)
            outputs[task] = {
                "status": run.status,
                "values": [item.get("value") for item in run.results],
            }
        doc = {
            "source_commit": args.commit,
            "candidate_boot_id": boot_id(),
            "candidate_secret_env": secret_names(),
            "evaluator_boot_id_seen": received["evaluator_boot_id"],
            "outputs": outputs,
        }
    else:
        seed = _seed()
        cases = corpus(seed)
        produced = json.loads(args.outputs.read_text())
        scores = {}
        for task, rows in cases.items():
            if task not in produced["outputs"]:
                continue
            got = produced["outputs"].get(task, {})
            expected = [REFERENCE[task](values) for values in rows]
            correct = sum(
                1 for a, b in zip(got.get("values", []), expected, strict=False) if a == b
            )
            scores[task] = {"status": got.get("status"), "correct": correct, "cases": len(rows)}
        evaluator_boot = boot_id()
        boots = {produced["candidate_boot_id"], produced["evaluator_boot_id_seen"], evaluator_boot}
        separate = produced["candidate_boot_id"] not in (
            produced["evaluator_boot_id_seen"],
            evaluator_boot,
        )
        doc = {
            "schema_version": 1,
            "source_commit": args.commit,
            "boundary_type": "separately-operated-evaluator",
            "candidate_and_evaluator_share_kernel": not separate,
            "kernels": {
                "candidate_boot_id": produced["candidate_boot_id"],
                "evaluator_boot_ids": [produced["evaluator_boot_id_seen"], evaluator_boot],
                "distinct": len(boots),
            },
            "candidate_secret_env": produced["candidate_secret_env"],
            "labels_left_evaluator": False,
            "scores": scores,
            "wrong_candidate_detected": scores["second_largest_distinct"]["correct"]
            < CASES_PER_TASK,
            "corpus_sha256": commitment(cases, seed),
        }
        if produced["candidate_secret_env"] or not doc["wrong_candidate_detected"]:
            doc["candidate_and_evaluator_share_kernel"] = (
                True  # fail closed: the boundary did not hold
            )
            doc["boundary_type"] = "failed"
    args.output.write_text(json.dumps(doc, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {k: v for k, v in doc.items() if k not in ("inputs", "outputs")}, sort_keys=True
        )[:2000]
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
