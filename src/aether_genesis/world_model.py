"""A small offline world model: which attempt on which task the Lab is likely to accept.

The state is what the Lab publishes about a task, the action is who attempts it and with which
strategy, the consequence is the verdict. L2-regularised logistic regression in plain Python, so
every weight can be read. It only reads records and predicts; it chooses, runs and authorizes
nothing.
"""
from __future__ import annotations

import math
import re
from collections.abc import Iterable, Mapping, Sequence
from typing import Any

JUDGED = ("accepted", "rejected", "failed")


def family(task_id: str) -> str:
    return re.sub(r"_l\d+$", "", task_id)


def task_features(task: Mapping[str, Any]) -> set[str]:
    """Features of the published task only, so they also exist for a task never attempted."""
    features = {f"kind={task.get('kind')}", f"output={task.get('output')}"}
    features |= {f"property={name}" for name in task.get("properties") or []}
    text = str(task.get("description", "")).lower()
    features |= {f"word={w}" for w in re.findall(r"[a-z]{3,}", text)}
    examples = [e for e in task.get("examples") or [] if isinstance(e.get("output"), int)]
    if examples:
        if all(0 <= e["output"] <= len(e["input"]) for e in examples):
            features.add("example=output_within_length")
        if all(e["output"] in e["input"] for e in examples):
            features.add("example=output_is_an_item")
    return features


def features(record: Mapping[str, Any], tasks: Mapping[str, Any]) -> set[str]:
    task = task_features(tasks.get(record["task"]["id"], {}))
    project = record["project"]["id"]
    actor = f"actor={project}/{(record.get('generator') or {}).get('name')}"
    return task | {actor} | {f"{project}&{name}" for name in task}


def labelled(
    records: Iterable[Mapping[str, Any]], tasks: Mapping[str, Any]
) -> list[tuple[set[str], int]]:
    """Judged attempts on published tasks, without the reference baselines."""
    rows = [r for r in records if r.get("verdict") in JUDGED and r["task"]["id"] in tasks
            and (r.get("generator") or {}).get("kind") != "reference"]
    rows.sort(key=lambda r: str(r.get("created_at", "")))
    return [(features(r, tasks), int(r["verdict"] == "accepted")) for r in rows]


class WorldModel:
    def __init__(self, *, l2: float = 3.0, rate: float = 1.0, steps: int = 400) -> None:
        self.l2, self.rate, self.steps = l2, rate, steps
        self.bias = 0.0
        self.weights: dict[str, float] = {}
        self.seen: dict[str, int] = {}

    def fit(self, rows: Sequence[tuple[set[str], int]]) -> WorldModel:
        if not rows:
            raise ValueError("no judged attempts to learn from")
        size = len(rows)
        base = min(max(sum(y for _, y in rows) / size, 1e-3), 1 - 1e-3)
        self.bias = math.log(base / (1 - base))
        self.seen = {}
        for names, _ in rows:
            for name in names:
                self.seen[name] = self.seen.get(name, 0) + 1
        self.weights = dict.fromkeys(sorted(self.seen), 0.0)
        # features are many per row, so the step is scaled by the row width
        rate = self.rate * 4 / (1 + max(len(names) for names, _ in rows))
        for _ in range(self.steps):
            gradient = dict.fromkeys(self.weights, 0.0)
            shift = 0.0
            for names, outcome in rows:
                error = self.predict(names) - outcome
                shift += error
                for name in names:
                    gradient[name] += error
            self.bias -= rate * shift / size
            for name in self.weights:
                self.weights[name] -= rate * (gradient[name] + self.l2 * self.weights[name]) / size
        return self

    def predict(self, names: set[str]) -> float:
        score = self.bias + sum(self.weights.get(name, 0.0) for name in names)
        return 1 / (1 + math.exp(-max(-30.0, min(30.0, score))))

    def familiarity(self, names: set[str]) -> float:
        """Share of the features it has met before: the model's way of saying "I do not know"."""
        return sum(name in self.seen for name in names) / len(names) if names else 0.0


def brier(predicted: Sequence[float], outcomes: Sequence[int]) -> float:
    return sum((p - y) ** 2 for p, y in zip(predicted, outcomes, strict=True)) / len(outcomes)
