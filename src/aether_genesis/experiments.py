"""Event-sourced experiment registry built on the append-only evidence ledger."""
from __future__ import annotations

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

    Registry state is derived, never updated in place. This makes lifecycle
    transitions auditable and lets the registry be rebuilt from the evidence log.
    """

    def __init__(self, ledger: EvidenceLedger) -> None:
        self.ledger = ledger

    def _history(self, experiment_id: str) -> list[dict[str, Any]]:
        return [
            event
            for event in self.ledger.events()
            if event.get("payload", {}).get("experiment_id") == experiment_id
            and str(event.get("event_type", "")).startswith("experiment.")
        ]

    def status(self, experiment_id: str) -> str | None:
        history = self._history(experiment_id)
        if not history:
            return None
        last_type = history[-1]["event_type"]
        return {
            "experiment.proposed": "proposed",
            "experiment.started": "running",
            "experiment.finished": history[-1]["payload"]["status"],
        }.get(last_type)

    def create(self, spec: ExperimentSpec) -> dict[str, Any]:
        if self.status(spec.experiment_id) is not None:
            raise ValueError(f"experiment {spec.experiment_id} already exists")
        event = ResearchEvent(
            event_type="experiment.proposed",
            payload={"experiment_id": spec.experiment_id, "spec": asdict(spec)},
        )
        return self.ledger.append(event)

    def start(self, experiment_id: str) -> dict[str, Any]:
        if self.status(experiment_id) != "proposed":
            raise ValueError("only a proposed experiment can be started")
        return self.ledger.append(
            ResearchEvent(
                event_type="experiment.started",
                payload={"experiment_id": experiment_id},
            )
        )

    def finish(
        self,
        experiment_id: str,
        *,
        status: str,
        evaluator_version: str | None,
        metrics: dict[str, float],
        artifact_sha256: str | None = None,
    ) -> dict[str, Any]:
        if self.status(experiment_id) != "running":
            raise ValueError("only a running experiment can be finished")
        if status not in _TERMINAL:
            raise ValueError(f"status must be one of {sorted(_TERMINAL)}")
        if status == "passed" and not evaluator_version:
            raise ValueError("a passed experiment requires an evaluator version")
        if artifact_sha256 is not None and not _SHA256.fullmatch(artifact_sha256):
            raise ValueError("artifact_sha256 must be a lowercase SHA-256 digest")
        return self.ledger.append(
            ResearchEvent(
                event_type="experiment.finished",
                payload={
                    "experiment_id": experiment_id,
                    "status": status,
                    "evaluator_version": evaluator_version,
                    "metrics": metrics,
                    "artifact_sha256": artifact_sha256,
                },
            )
        )
