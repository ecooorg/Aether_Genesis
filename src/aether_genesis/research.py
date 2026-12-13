"""Bounded offline research cycle connecting observation, gaps, goals and experiments."""
from __future__ import annotations

import hashlib
from dataclasses import dataclass
from typing import Any

from .capability import CapabilityGapDetector
from .contracts import ResearchEvent
from .evaluation import EvaluationReport
from .evidence import EvidenceLedger
from .goals import GoalGenerator, HypothesisGenerator
from .observation import Observation, SelfObservation
from .scheduler import BudgetScheduler, ScheduledExperiment


@dataclass(frozen=True, slots=True)
class ResearchCycleResult:
    gaps_detected: int
    goals_created: int
    hypotheses_created: int
    experiments_proposed: int
    experiments_scheduled: int
    event_sequences: tuple[int, ...]


class ResearchOrchestrator:
    """Autonomous proposal loop. Execution is delegated to explicitly registered offline workers."""

    def __init__(
        self,
        ledger: EvidenceLedger,
        *,
        detector: CapabilityGapDetector | None = None,
    ) -> None:
        self.ledger = ledger
        self.observations = SelfObservation(ledger)
        self.detector = detector or CapabilityGapDetector(self.observations)
        self.goal_generator = GoalGenerator()
        self.hypothesis_generator = HypothesisGenerator()
        self.scheduler = BudgetScheduler(ledger)

    def ingest_evaluation(
        self,
        capability: str,
        experiment_id: str,
        report: EvaluationReport,
    ) -> dict[str, Any]:
        """Feed an independent evaluation report into the next observation cycle."""
        if report.status == "passed" and "accuracy" not in report.metrics:
            raise ValueError("a passing evaluation must include an accuracy metric")
        outcome = {
            "passed": "success",
            "failed": "failure",
            "inconclusive": "inconclusive",
            "timed_out": "inconclusive",
        }[report.status]
        return self.observations.record(
            Observation(
                capability=capability,
                outcome=outcome,
                score=report.metrics.get("accuracy"),
                source_experiment_id=experiment_id,
                context={
                    "measurement": "independent_evaluation",
                    "evaluator_id": report.evaluator_id,
                    "evaluator_version": report.evaluator_version,
                    "candidate_sha256": report.request.candidate_sha256,
                    "task_set_id": report.request.task_set_id,
                    "task_set_version": report.request.task_set_version,
                    "protected_suite_version": report.request.protected_suite_version,
                    "seed": report.request.seed,
                },
            )
        )

    def run_cycle(
        self,
        capabilities: list[str],
        *,
        budget_seconds: int = 30,
        max_hypotheses_per_gap: int = 3,
    ) -> ResearchCycleResult:
        if budget_seconds <= 0 or max_hypotheses_per_gap <= 0:
            raise ValueError("cycle budget and hypothesis limit must be positive")
        gaps = self.detector.detect(capabilities)
        sequences: list[int] = []
        goals_count = hypotheses_count = experiments_count = 0
        proposals: list[ScheduledExperiment] = []
        existing_goal_ids = {
            event.get("payload", {}).get("goal_id")
            for event in self.ledger.events()
            if event.get("event_type") == "research.goal.proposed"
        }
        for gap in gaps:
            goal = self.goal_generator.generate(gap, budget_seconds=budget_seconds)
            if goal.goal_id in existing_goal_ids:
                continue
            goal_event = self.ledger.append(
                ResearchEvent(
                    event_type="research.goal.proposed",
                    payload={
                        "goal_id": goal.goal_id,
                        "capability": goal.capability,
                        "objective": goal.objective,
                        "target_score": goal.target_score,
                        "minimum_samples": goal.minimum_samples,
                        "budget_seconds": goal.budget_seconds,
                        "evidence_sample_count": gap.sample_count,
                        "evidence_failure_rate": gap.failure_rate,
                    },
                )
            )
            sequences.append(goal_event["seq"])
            goals_count += 1
            for hypothesis in self.hypothesis_generator.generate(goal)[:max_hypotheses_per_gap]:
                hypothesis_event = self.ledger.append(
                    ResearchEvent(
                        event_type="research.hypothesis.proposed",
                        payload={
                            "hypothesis_id": hypothesis.hypothesis_id,
                            "goal_id": hypothesis.goal_id,
                            "statement": hypothesis.statement,
                            "intervention": hypothesis.intervention,
                            "expected_metric": hypothesis.expected_metric,
                            "expected_direction": hypothesis.expected_direction,
                            "falsification_condition": hypothesis.falsification_condition,
                        },
                    )
                )
                sequences.append(hypothesis_event["seq"])
                hypotheses_count += 1
                experiment_id = hashlib.sha256(
                    f"{hypothesis.hypothesis_id}:baseline".encode()
                ).hexdigest()[:20]
                experiment_event = self.ledger.append(
                    ResearchEvent(
                        event_type="research.experiment.proposed",
                        payload={
                            "experiment_id": experiment_id,
                            "goal_id": goal.goal_id,
                            "hypothesis_id": hypothesis.hypothesis_id,
                            "budget_seconds": max(1, budget_seconds // max_hypotheses_per_gap),
                            "execution_mode": "offline_only",
                            "requires_candidate_execution": False,
                        },
                    )
                )
                sequences.append(experiment_event["seq"])
                proposals.append(
                    ScheduledExperiment(
                        experiment_id=experiment_id,
                        priority=1.0 / (1.0 + gap.failure_rate),
                        budget_seconds=max(1, budget_seconds // max_hypotheses_per_gap),
                    )
                )
                experiments_count += 1
        scheduled = self.scheduler.schedule(
            proposals,
            total_budget_seconds=budget_seconds,
            max_experiments=max_hypotheses_per_gap,
        )
        self.ledger.append(
            ResearchEvent(
                event_type="research.cycle.completed",
                payload={
                    "gaps_detected": len(gaps),
                    "goals_created": goals_count,
                    "hypotheses_created": hypotheses_count,
                    "experiments_proposed": experiments_count,
                    "experiments_scheduled": len(scheduled),
                    "allocated_seconds": sum(item.budget_seconds for item in scheduled),
                },
            )
        )
        return ResearchCycleResult(
            len(gaps),
            goals_count,
            hypotheses_count,
            experiments_count,
            len(scheduled),
            tuple(sequences),
        )


def record_evaluation_observation(
    observations: SelfObservation,
    *,
    capability: str,
    experiment_id: str,
    accuracy: float,
) -> dict[str, Any]:
    outcome = "success" if accuracy >= 1.0 else "failure"
    return observations.record(
        Observation(
            capability=capability,
            outcome=outcome,
            score=accuracy,
            source_experiment_id=experiment_id,
            context={"measurement": "deterministic_benchmark"},
        )
    )
