"""Deterministic budget scheduler for bounded offline research proposals."""
from __future__ import annotations

import math
from collections.abc import Iterable
from dataclasses import dataclass

from .contracts import ResearchEvent
from .evidence import EvidenceLedger


@dataclass(frozen=True, slots=True)
class ScheduledExperiment:
    experiment_id: str
    priority: float
    budget_seconds: int
    estimated_cost: float = 1.0

    def __post_init__(self) -> None:
        if not self.experiment_id.strip():
            raise ValueError("experiment_id is required")
        if self.budget_seconds <= 0:
            raise ValueError("budget_seconds must be positive")
        if (
            not math.isfinite(self.priority)
            or not math.isfinite(self.estimated_cost)
            or self.priority < 0
            or self.estimated_cost <= 0
        ):
            raise ValueError(
                "priority and cost must be finite; cost positive and priority non-negative"
            )


class BudgetScheduler:
    """Selects work deterministically under a total time and count budget."""

    def __init__(self, ledger: EvidenceLedger) -> None:
        self.ledger = ledger

    def schedule(
        self,
        proposals: Iterable[ScheduledExperiment],
        *,
        total_budget_seconds: int,
        max_experiments: int,
    ) -> tuple[ScheduledExperiment, ...]:
        if total_budget_seconds <= 0 or max_experiments <= 0:
            raise ValueError("scheduler budgets must be positive")
        ranked = sorted(
            proposals,
            key=lambda item: (-item.priority / item.estimated_cost, item.experiment_id),
        )
        selected: list[ScheduledExperiment] = []
        spent = 0
        for proposal in ranked:
            if len(selected) >= max_experiments:
                break
            if spent + proposal.budget_seconds > total_budget_seconds:
                continue
            selected.append(proposal)
            spent += proposal.budget_seconds
        self.ledger.append(
            ResearchEvent(
                event_type="research.schedule.created",
                payload={
                    "total_budget_seconds": total_budget_seconds,
                    "max_experiments": max_experiments,
                    "selected": [
                        {
                            "experiment_id": item.experiment_id,
                            "priority": item.priority,
                            "budget_seconds": item.budget_seconds,
                            "estimated_cost": item.estimated_cost,
                        }
                        for item in selected
                    ],
                    "allocated_seconds": spent,
                },
            )
        )
        return tuple(selected)
