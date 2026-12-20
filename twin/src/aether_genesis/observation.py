"""Evidence-backed self-observation from completed task and experiment events."""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any

from .contracts import ResearchEvent
from .evidence import EvidenceLedger


@dataclass(frozen=True, slots=True)
class Observation:
    capability: str
    outcome: str
    score: float | None
    source_experiment_id: str
    context: dict[str, Any]

    def __post_init__(self) -> None:
        if not self.capability.strip() or not self.source_experiment_id.strip():
            raise ValueError("capability and source_experiment_id are required")
        if self.outcome not in {"success", "failure", "inconclusive"}:
            raise ValueError("invalid observation outcome")
        if self.score is not None and (
            isinstance(self.score, bool)
            or not isinstance(self.score, (int, float))
            or not math.isfinite(self.score)
            or not 0 <= self.score <= 1
        ):
            raise ValueError("score must be finite and between zero and one")


class SelfObservation:
    """Record observations and derive summaries without inventing capability claims."""

    def __init__(self, ledger: EvidenceLedger) -> None:
        self.ledger = ledger

    def record(self, observation: Observation) -> dict[str, Any]:
        return self.ledger.append(
            ResearchEvent(
                event_type="self_observation.recorded",
                payload={
                    "capability": observation.capability,
                    "outcome": observation.outcome,
                    "score": observation.score,
                    "source_experiment_id": observation.source_experiment_id,
                    "context": observation.context,
                },
            )
        )

    def observations(self, capability: str | None = None) -> list[dict[str, Any]]:
        events = self.ledger.events()
        found = []
        for event in events:
            if event.get("event_type") != "self_observation.recorded":
                continue
            payload = event.get("payload", {})
            if capability is None or payload.get("capability") == capability:
                found.append(payload)
        return found

    def summary(self, capability: str) -> dict[str, float | int]:
        rows = self.observations(capability)
        measured = [
            row["score"]
            for row in rows
            if row["outcome"] != "inconclusive" and row.get("score") is not None
        ]
        completed = [row for row in rows if row["outcome"] != "inconclusive"]
        return {
            "observations": len(completed),
            "successes": sum(row["outcome"] == "success" for row in completed),
            "failures": sum(row["outcome"] == "failure" for row in completed),
            "inconclusive": sum(row["outcome"] == "inconclusive" for row in rows),
            "mean_score": sum(measured) / len(measured) if measured else 0.0,
            "scored_observations": len(measured),
        }
