"""Measurable goals and competing, falsifiable research hypotheses."""
from __future__ import annotations

import hashlib
from dataclasses import dataclass

from .capability import CapabilityGap


@dataclass(frozen=True, slots=True)
class ResearchGoal:
    goal_id: str
    capability: str
    objective: str
    target_score: float
    minimum_samples: int
    budget_seconds: int


@dataclass(frozen=True, slots=True)
class Hypothesis:
    hypothesis_id: str
    goal_id: str
    statement: str
    intervention: str
    expected_metric: str
    expected_direction: str
    falsification_condition: str


class GoalGenerator:
    def generate(self, gap: CapabilityGap, *, budget_seconds: int = 30) -> ResearchGoal:
        if budget_seconds <= 0:
            raise ValueError("budget_seconds must be positive")
        goal_id = hashlib.sha256(
            f"{gap.capability}:{gap.sample_count}:{gap.failure_rate:.6f}".encode()
        ).hexdigest()[:16]
        return ResearchGoal(
            goal_id=goal_id,
            capability=gap.capability,
            objective=f"Improve {gap.capability} while preserving existing protected capabilities",
            target_score=max(0.70, min(1.0, gap.mean_score + 0.15)),
            minimum_samples=max(3, gap.sample_count),
            budget_seconds=budget_seconds,
        )


class HypothesisGenerator:
    """Produces deliberately competing explanations, not a single asserted cause."""

    def generate(self, goal: ResearchGoal) -> tuple[Hypothesis, ...]:
        candidates = (
            ("examples", "More representative examples improve performance", "augment_examples"),
            (
                "strategy",
                "A different deterministic strategy improves performance",
                "change_strategy",
            ),
            (
                "complexity",
                "The current task representation is too coarse",
                "refine_representation",
            ),
        )
        results = []
        for label, statement, intervention in candidates:
            identity = hashlib.sha256(f"{goal.goal_id}:{label}".encode()).hexdigest()[:16]
            results.append(
                Hypothesis(
                    hypothesis_id=identity,
                    goal_id=goal.goal_id,
                    statement=statement,
                    intervention=intervention,
                    expected_metric="accuracy",
                    expected_direction="increase",
                    falsification_condition=(
                        "held-out accuracy does not improve over the paired baseline"
                    ),
                )
            )
        return tuple(results)
