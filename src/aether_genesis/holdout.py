"""Ephemeral differential holdouts generated from a frozen parent.

The holdout inputs and parent outputs live only in the trusted coordinator's
content-addressed artifact store. Candidate workers receive one input at a time;
they never receive expected outputs or the remaining holdout cases.
"""
from __future__ import annotations

import ast
import hashlib
import json
import random
import secrets
import string
from dataclasses import dataclass
from typing import Any

from .artifacts import ArtifactStore
from .benchmark import TaskCase, TaskSuite
from .sandbox import DockerRootlessRunner


@dataclass(frozen=True, slots=True)
class EphemeralHoldout:
    suite: TaskSuite
    parent_sha256: str
    public_suite_digest: str
    artifact_sha256: str
    seed_commitment: str

    def __post_init__(self) -> None:
        for name, digest in (
            ("parent_sha256", self.parent_sha256),
            ("public_suite_digest", self.public_suite_digest),
            ("artifact_sha256", self.artifact_sha256),
            ("seed_commitment", self.seed_commitment),
        ):
            if len(digest) != 64 or any(c not in "0123456789abcdef" for c in digest):
                raise ValueError(f"{name} must be a lowercase SHA-256 digest")


def _randomize(template: Any, rng: random.Random, depth: int = 0) -> Any:
    if depth > 4:
        return None
    if isinstance(template, bool):
        return bool(rng.getrandbits(1))
    if isinstance(template, int):
        return rng.choice((
            -1_000_000, -65_536, -1, 0, 1, 65_536, 1_000_000,
            rng.randint(-1_000_000, 1_000_000),
        ))
    if isinstance(template, float):
        return round(rng.uniform(-1_000_000.0, 1_000_000.0), 6)
    if isinstance(template, str):
        alphabet = string.ascii_letters + string.digits + " _-"
        return "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 48)))
    if isinstance(template, (list, tuple)):
        if template:
            return [_randomize(item, rng, depth + 1) for item in template]
        return [rng.randint(-1000, 1000) for _ in range(rng.randint(0, 8))]
    if isinstance(template, dict):
        return {
            str(key): _randomize(value, rng, depth + 1)
            for key, value in template.items()
        }
    if template is None:
        return None
    raise TypeError(f"unsupported public holdout input type: {type(template).__name__}")



def _parent_numeric_constants(parent_source: bytes) -> tuple[int | float, ...]:
    """Extract bounded numeric literals without importing or executing the parent."""
    try:
        tree = ast.parse(parent_source.decode("utf-8"))
    except (UnicodeDecodeError, SyntaxError):
        return ()
    values: list[int | float] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Constant) or isinstance(node.value, bool):
            continue
        if isinstance(node.value, (int, float)) and abs(node.value) <= 1_000_000_000:
            values.append(node.value)
    return tuple(dict.fromkeys(values))


def _boundary_candidates(
    template: Any, numeric_constants: tuple[int | float, ...]
) -> tuple[Any, ...]:
    """Build deterministic edge cases around public input types and parent literals."""
    if isinstance(template, bool):
        return (False, True)
    if isinstance(template, int):
        values: list[int] = [-2, -1, 0, 1, 2, -65_536, 65_535, 65_536]
        for constant in numeric_constants:
            if isinstance(constant, int) and not isinstance(constant, bool):
                values.extend((constant - 1, constant, constant + 1))
        return tuple(dict.fromkeys(values))[:128]
    if isinstance(template, float):
        values_f: list[float] = [-1.0, -0.0, 0.0, 1.0]
        for constant in numeric_constants:
            value = float(constant)
            values_f.extend((value - 1e-6, value, value + 1e-6))
        return tuple(dict.fromkeys(values_f))[:128]
    if isinstance(template, str):
        return ("", " ", "0", "a", "A" * 48, "0" * 49)
    if isinstance(template, (list, tuple)):
        return ([], list(template), list(template) + [None])
    if isinstance(template, dict):
        return ({}, dict(template), {str(key): None for key in template})
    if template is None:
        return (None, False, 0, "", [])
    return ()


def _canonical(value: Any) -> str:
    return json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False
    )


class EphemeralHoldoutStore:
    """Create and reload bounded, per-run differential holdout suites."""

    def __init__(
        self, artifacts: ArtifactStore, parent_runner: DockerRootlessRunner
    ) -> None:
        if not isinstance(parent_runner, DockerRootlessRunner):
            raise TypeError("differential holdouts require a DockerRootlessRunner")
        if not parent_runner.config.enabled:
            raise ValueError("differential holdout parent runner must be enabled")
        self.artifacts = artifacts
        self.parent_runner = parent_runner

    def create(
        self,
        parent_source: bytes,
        public_suite: TaskSuite,
        *,
        sample_count: int = 16,
        seed: int | None = None,
    ) -> EphemeralHoldout:
        if isinstance(sample_count, bool) or not 1 <= sample_count <= 256:
            raise ValueError("sample_count must be between one and 256")
        parent_digest = hashlib.sha256(parent_source).hexdigest()
        actual_seed = secrets.randbits(128) if seed is None else seed
        if isinstance(actual_seed, bool) or not isinstance(actual_seed, int) or actual_seed < 0:
            raise ValueError("holdout seed must be a non-negative integer")
        rng = random.Random(actual_seed)
        templates = [case.input_value for case in public_suite.cases]
        seen = {_canonical(value) for value in templates}
        generated: list[Any] = []
        numeric_constants = _parent_numeric_constants(parent_source)
        boundary_budget = min(128, sample_count * 4)
        for template in templates:
            for value in _boundary_candidates(template, numeric_constants):
                encoded = _canonical(value)
                if encoded not in seen:
                    seen.add(encoded)
                    generated.append(value)
                if len(generated) >= boundary_budget:
                    break
            if len(generated) >= boundary_budget:
                break
        target_count = max(64, sample_count * 8)
        max_generation_attempts = target_count * 32
        for _ in range(max_generation_attempts):
            if len(generated) >= target_count:
                break
            value = _randomize(templates[rng.randrange(len(templates))], rng)
            encoded = _canonical(value)
            if encoded not in seen:
                seen.add(encoded)
                generated.append(value)
        if len(generated) < target_count:
            raise ValueError(
                "public holdout input domain is too small to generate "
                f"{target_count} unique values (generated {len(generated)})"
            )
        parent_run = self.parent_runner.run(
            parent_source, generated, seed=actual_seed % (2**32)
        )
        if parent_run.status != "completed" or len(parent_run.results) != len(generated):
            raise RuntimeError(
                f"frozen parent could not establish holdout outputs: {parent_run.status}"
            )
        cases: list[TaskCase] = []
        for value, result in zip(generated, parent_run.results, strict=True):
            if not isinstance(result, dict) or result.get("ok") is not True:
                continue
            expected = result.get("value")
            try:
                _canonical(expected)
            except (TypeError, ValueError):
                continue
            cases.append(TaskCase(f"hidden-{len(cases):04d}", value, expected))
            if len(cases) == sample_count:
                break
        if len(cases) != sample_count:
            raise RuntimeError(
                "frozen parent did not produce enough valid outputs for the holdout"
            )

        seed_commitment = hashlib.sha256(str(actual_seed).encode("ascii")).hexdigest()
        suite = TaskSuite(
            suite_id=f"{public_suite.suite_id}.ephemeral-holdout",
            version=f"{public_suite.version}.ephemeral-{seed_commitment[:12]}",
            cases=tuple(cases),
            protected=True,
        )
        document = {
            "schema_version": 1,
            "suite_id": suite.suite_id,
            "version": suite.version,
            "cases": [
                {
                    "task_id": case.task_id,
                    "input": case.input_value,
                    "expected": case.expected_value,
                }
                for case in suite.cases
            ],
            "suite_digest": suite.digest,
            "parent_sha256": parent_digest,
            "public_suite_digest": public_suite.digest,
            "seed_commitment": seed_commitment,
        }
        artifact = self.artifacts.put(_canonical(document).encode("utf-8"))
        return EphemeralHoldout(
            suite=suite,
            parent_sha256=parent_digest,
            public_suite_digest=public_suite.digest,
            artifact_sha256=artifact.sha256,
            seed_commitment=seed_commitment,
        )

    def load(self, artifact_sha256: str) -> EphemeralHoldout:
        raw = self.artifacts.get(artifact_sha256)
        try:
            document = json.loads(raw)
            if not isinstance(document, dict) or document.get("schema_version") != 1:
                raise ValueError("unsupported holdout artifact schema")
            cases = tuple(
                TaskCase(str(item["task_id"]), item["input"], item["expected"])
                for item in document["cases"]
            )
            suite = TaskSuite(
                str(document["suite_id"]), str(document["version"]), cases, protected=True
            )
            if suite.digest != document.get("suite_digest"):
                raise ValueError("holdout suite digest mismatch")
            return EphemeralHoldout(
                suite=suite,
                parent_sha256=str(document["parent_sha256"]),
                public_suite_digest=str(document["public_suite_digest"]),
                artifact_sha256=artifact_sha256,
                seed_commitment=str(document["seed_commitment"]),
            )
        except (KeyError, TypeError, IndexError, json.JSONDecodeError) as exc:
            raise ValueError("holdout artifact is malformed") from exc
