"""Event-sourced experiment registry built on the append-only evidence ledger."""
from __future__ import annotations

import math
import re
from dataclasses import asdict, dataclass
from typing import Any

from .contracts import ResearchEvent
from .evidence import EvidenceLedger

_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_TERMINAL = {"passed", "failed", "inconclusive", "timed_out", "cancelled"}


@dataclass(frozen=True, slots=True)
class ExperimentSpec:
    experiment_id: str
    objective: str
    config_sha256: str
    seed: int
    budget_seconds: int
    parent_candidate_sha256: str | None = None

    def __post_init__(self) -> None:
        if not self.experiment_id.strip() or not self.objective.strip():
            raise ValueError("experiment_id and objective are required")
        if not _SHA256.fullmatch(self.config_sha256):
            raise ValueError("config_sha256 must be a lowercase SHA-256 digest")
        if self.parent_candidate_sha256 is not None and not _SHA256.fullmatch(
            self.parent_candidate_sha256
        ):
            raise ValueError("parent_candidate_sha256 must be a lowercase SHA-256 digest")
        if self.budget_seconds <= 0:
            raise ValueError("budget_seconds must be positive")


class ExperimentRegistry:
    """Reconstruct experiment state from immutable ledger events.

    Registry state is derived, never updated in place. Optimistic ledger-head
    checks prevent concurrent callers from applying stale lifecycle transitions.
    """

    def __init__(self, ledger: EvidenceLedger) -> None:
        self.ledger = ledger

    def _snapshot(self, experiment_id: str) -> tuple[list[dict[str, Any]], int]:
        events, head_seq = self.ledger.snapshot()
        history = [
            event
            for event in events
            if event.get("payload", {}).get("experiment_id") == experiment_id
            and str(event.get("event_type", "")).startswith("experiment.")
        ]
        return history, head_seq

    @staticmethod
    def _status(history: list[dict[str, Any]]) -> str | None:
        if not history:
            return None
        last = history[-1]
        event_type = last["event_type"]
        if event_type == "experiment.proposed":
            return "proposed"
        if event_type == "experiment.started":
            return "running"
        if event_type == "experiment.finished":
            return str(last["payload"]["status"])
        return "invalid"

    def status(self, experiment_id: str) -> str | None:
        history, _ = self._snapshot(experiment_id)
        return self._status(history)

    def create(self, spec: ExperimentSpec) -> dict[str, Any]:
        history, head_seq = self._snapshot(spec.experiment_id)
        if self._status(history) is not None:
            raise ValueError(f"experiment {spec.experiment_id} already exists")
        event = ResearchEvent(
            event_type="experiment.proposed",
            payload={"experiment_id": spec.experiment_id, "spec": asdict(spec)},
        )
        return self.ledger.append(event, expected_head_seq=head_seq)

    def start(self, experiment_id: str) -> dict[str, Any]:
        history, head_seq = self._snapshot(experiment_id)
        if self._status(history) != "proposed":
            raise ValueError("only a proposed experiment can be started")
        event = ResearchEvent(
            event_type="experiment.started",
            payload={"experiment_id": experiment_id},
        )
        return self.ledger.append(event, expected_head_seq=head_seq)

    def finish(
        self,
        experiment_id: str,
        *,
        status: str,
        evaluator_version: str | None,
        metrics: dict[str, float],
        artifact_sha256: str | None = None,
    ) -> dict[str, Any]:
        history, head_seq = self._snapshot(experiment_id)
        if self._status(history) != "running":
            raise ValueError("only a running experiment can be finished")
        if status not in _TERMINAL:
            raise ValueError(f"status must be one of {sorted(_TERMINAL)}")
        if status == "passed" and not evaluator_version:
            raise ValueError("a passed experiment requires an evaluator version")
        if artifact_sha256 is not None and not _SHA256.fullmatch(artifact_sha256):
            raise ValueError("artifact_sha256 must be a lowercase SHA-256 digest")
        if any(
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not math.isfinite(value)
            for value in metrics.values()
        ):
            raise ValueError("experiment metrics must be finite numbers")
        event = ResearchEvent(
            event_type="experiment.finished",
            payload={
                "experiment_id": experiment_id,
                "status": status,
                "evaluator_version": evaluator_version,
                "metrics": metrics,
                "artifact_sha256": artifact_sha256,
            },
        )
        return self.ledger.append(event, expected_head_seq=head_seq)
