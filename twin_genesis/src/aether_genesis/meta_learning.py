"""Evidence-backed strategy comparison, retrieval and bounded meta-allocation."""
from __future__ import annotations

import math
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Any

from .contracts import ResearchEvent
from .evidence import EvidenceLedger


@dataclass(frozen=True, slots=True)
class StrategyOutcome:
    experiment_id: str
    strategy_id: str
    task_family: str
    task_suite_version: str
    seed: int
    status: str
    score: float | None
    cost_seconds: float
    evaluator_version: str

    def __post_init__(self) -> None:
        if any(not value.strip() for value in (
            self.experiment_id,
            self.strategy_id,
            self.task_family,
            self.task_suite_version,
            self.evaluator_version,
        )):
            raise ValueError("strategy outcome identity fields are required")
        if self.status not in {"passed", "failed", "inconclusive", "timed_out", "cancelled"}:
            raise ValueError("invalid strategy outcome status")
        if self.seed < 0:
            raise ValueError("strategy outcome seed must be non-negative")
        if not math.isfinite(self.cost_seconds) or self.cost_seconds <= 0:
            raise ValueError("strategy outcome cost must be finite and positive")
        if self.status in {"passed", "failed"}:
            if (
                self.score is None
                or isinstance(self.score, bool)
                or not math.isfinite(self.score)
                or not 0.0 <= self.score <= 1.0
            ):
                raise ValueError("completed strategy outcomes require a score in [0, 1]")
        elif self.score is not None:
            raise ValueError("incomplete strategy outcomes cannot contribute a score")


@dataclass(frozen=True, slots=True)
class StrategySummary:
    strategy_id: str
    task_family: str
    sample_count: int
    mean_score: float
    success_rate: float
    mean_cost_seconds: float


@dataclass(frozen=True, slots=True)
class BudgetAllocation:
    strategy_id: str
    experiments: int
    estimated_seconds: float
    final_priority: float


@dataclass(frozen=True, slots=True)
class StrategyVariant:
    strategy_id: str
    parent_strategy_id: str
    exploration_weight: float
    hypothesis: str


@dataclass(frozen=True, slots=True)
class AblationReport:
    strategy_id: str
    baseline_strategy_id: str
    task_family: str
    task_suite_version: str
    seeds: tuple[int, ...]
    sample_count: int
    mean_score: float
    baseline_mean_score: float
    mean_score_delta: float
    paired_win_rate: float


class AdaptiveBudgetAllocator:
    """Allocate bounded experiment slots with a cost-normalized UCB heuristic."""

    def allocate(
        self,
        summaries: Sequence[StrategySummary],
        *,
        total_budget_seconds: float,
        max_experiments: int,
        exploration_weight: float = 0.5,
    ) -> tuple[BudgetAllocation, ...]:
        if not summaries:
            raise ValueError("at least one strategy summary is required")
        if not math.isfinite(total_budget_seconds) or total_budget_seconds <= 0:
            raise ValueError("total time budget must be finite and positive")
        if max_experiments <= 0 or max_experiments > 1000:
            raise ValueError("experiment count must be between one and one thousand")
        if not math.isfinite(exploration_weight) or exploration_weight < 0:
            raise ValueError("exploration weight must be finite and non-negative")
        if len({item.strategy_id for item in summaries}) != len(summaries):
            raise ValueError("strategy summaries must have unique IDs")
        if any(
            not 0.0 <= item.mean_score <= 1.0
            or item.sample_count < 0
            or not math.isfinite(item.mean_cost_seconds)
            or item.mean_cost_seconds <= 0
            for item in summaries
        ):
            raise ValueError("strategy summary metrics are invalid")

        counts = {item.strategy_id: 0 for item in summaries}
        spent = 0.0
        ordered = sorted(summaries, key=lambda item: item.strategy_id)

        # Give every feasible strategy one sample before optimizing the remaining budget.
        for item in ordered:
            if len([count for count in counts.values() if count > 0]) >= max_experiments:
                break
            if spent + item.mean_cost_seconds <= total_budget_seconds:
                counts[item.strategy_id] += 1
                spent += item.mean_cost_seconds

        total_samples = sum(item.sample_count for item in summaries)
        for _ in range(max_experiments - sum(counts.values())):
            feasible = [
                item for item in ordered
                if spent + item.mean_cost_seconds <= total_budget_seconds
            ]
            if not feasible:
                break

            def priority(item: StrategySummary) -> float:
                observations = item.sample_count + counts[item.strategy_id]
                bonus = exploration_weight * math.sqrt(
                    math.log(total_samples + sum(counts.values()) + 2)
                    / (observations + 1)
                )
                return (item.mean_score + bonus) / item.mean_cost_seconds

            selected = max(feasible, key=lambda item: (priority(item), item.strategy_id))
            counts[selected.strategy_id] += 1
            spent += selected.mean_cost_seconds

        result = []
        for item in ordered:
            count = counts[item.strategy_id]
            if count:
                observations = item.sample_count + count
                bonus = exploration_weight * math.sqrt(
                    math.log(total_samples + sum(counts.values()) + 1)
                    / (observations + 1)
                )
                result.append(
                    BudgetAllocation(
                        strategy_id=item.strategy_id,
                        experiments=count,
                        estimated_seconds=count * item.mean_cost_seconds,
                        final_priority=(item.mean_score + bonus) / item.mean_cost_seconds,
                    )
                )
        return tuple(result)


class MetaLearningEngine:
    """Persist strategy outcomes and derive reproducible strategy-level decisions."""

    def __init__(
        self,
        ledger: EvidenceLedger,
        allocator: AdaptiveBudgetAllocator | None = None,
    ) -> None:
        self.ledger = ledger
        self.allocator = allocator or AdaptiveBudgetAllocator()

    def _events(self) -> list[dict[str, Any]]:
        problems = self.ledger.verify()
        if problems:
            raise ValueError(f"evidence ledger integrity check failed: {problems[0]}")
        return self.ledger.events()

    def record_outcome(self, outcome: StrategyOutcome) -> dict[str, Any]:
        return self.ledger.append(
            ResearchEvent(
                event_type="meta.strategy.outcome.recorded",
                payload={
                    "experiment_id": outcome.experiment_id,
                    "strategy_id": outcome.strategy_id,
                    "task_family": outcome.task_family,
                    "task_suite_version": outcome.task_suite_version,
                    "seed": outcome.seed,
                    "status": outcome.status,
                    "score": outcome.score,
                    "cost_seconds": outcome.cost_seconds,
                    "evaluator_version": outcome.evaluator_version,
                },
                provenance={"experiment_id": outcome.experiment_id},
            )
        )

    def retrieve_experiences(
        self,
        task_family: str,
        *,
        strategy_id: str | None = None,
        limit: int = 20,
    ) -> tuple[dict[str, Any], ...]:
        if not task_family.strip() or not 1 <= limit <= 200:
            raise ValueError("task family and a limit between one and two hundred are required")
        found = []
        for event in self._events():
            if event.get("event_type") != "meta.strategy.outcome.recorded":
                continue
            payload = event.get("payload", {})
            if payload.get("task_family") != task_family:
                continue
            if strategy_id is not None and payload.get("strategy_id") != strategy_id:
                continue
            found.append(payload)
        found.sort(key=lambda item: (str(item.get("experiment_id", "")), int(item["seed"])))
        return tuple(found[-limit:])

    def summarize_strategy(
        self, strategy_id: str, task_family: str
    ) -> StrategySummary:
        if not strategy_id.strip() or not task_family.strip():
            raise ValueError("strategy and task-family identities are required")
        all_outcomes = [
            event["payload"]
            for event in self._events()
            if event.get("event_type") == "meta.strategy.outcome.recorded"
            and event.get("payload", {}).get("strategy_id") == strategy_id
            and event.get("payload", {}).get("task_family") == task_family
        ]
        outcomes = [
            item for item in all_outcomes if item.get("status") in {"passed", "failed"}
        ]
        mean_cost = (
            sum(float(item["cost_seconds"]) for item in all_outcomes) / len(all_outcomes)
            if all_outcomes else 1.0
        )
        if not outcomes:
            return StrategySummary(strategy_id, task_family, 0, 0.5, 0.5, mean_cost)
        return StrategySummary(
            strategy_id=strategy_id,
            task_family=task_family,
            sample_count=len(outcomes),
            mean_score=sum(float(item["score"]) for item in outcomes) / len(outcomes),
            success_rate=sum(item["status"] == "passed" for item in outcomes) / len(outcomes),
            mean_cost_seconds=mean_cost,
        )

    def allocate_budget(
        self,
        summaries: Sequence[StrategySummary],
        *,
        total_budget_seconds: float,
        max_experiments: int,
        exploration_weight: float = 0.5,
    ) -> tuple[BudgetAllocation, ...]:
        allocations = self.allocator.allocate(
            summaries,
            total_budget_seconds=total_budget_seconds,
            max_experiments=max_experiments,
            exploration_weight=exploration_weight,
        )
        self.ledger.append(
            ResearchEvent(
                event_type="meta.strategy.budget_allocated",
                payload={
                    "total_budget_seconds": total_budget_seconds,
                    "max_experiments": max_experiments,
                    "exploration_weight": exploration_weight,
                    "allocations": [
                        {
                            "strategy_id": item.strategy_id,
                            "experiments": item.experiments,
                            "estimated_seconds": item.estimated_seconds,
                            "final_priority": item.final_priority,
                        }
                        for item in allocations
                    ],
                },
            )
        )
        return allocations

    def propose_strategy_variants(
        self,
        parent_strategy_id: str,
        *,
        current_exploration_weight: float,
    ) -> tuple[StrategyVariant, ...]:
        if not parent_strategy_id.strip() or not 0.0 <= current_exploration_weight <= 2.0:
            raise ValueError("strategy identity and bounded exploration weight are required")
        weights = (0.0, 0.25, 0.5, 1.0, 1.5)
        variants = tuple(
            StrategyVariant(
                strategy_id=f"{parent_strategy_id}-ucb-{weight:g}",
                parent_strategy_id=parent_strategy_id,
                exploration_weight=weight,
                hypothesis=(
                    f"Exploration weight {weight:g} changes the quality-cost balance "
                    "without changing the trusted strategy implementation"
                ),
            )
            for weight in weights
            if weight != current_exploration_weight
        )
        self.ledger.append(
            ResearchEvent(
                event_type="meta.strategy.variants_proposed",
                payload={
                    "parent_strategy_id": parent_strategy_id,
                    "current_exploration_weight": current_exploration_weight,
                    "variants": [
                        {
                            "strategy_id": item.strategy_id,
                            "exploration_weight": item.exploration_weight,
                            "hypothesis": item.hypothesis,
                        }
                        for item in variants
                    ],
                    "source_code_modified": False,
                },
            )
        )
        return variants

    def compare_matched(
        self,
        strategy_outcomes: Sequence[StrategyOutcome],
        baseline_outcomes: Sequence[StrategyOutcome],
    ) -> AblationReport:
        if not strategy_outcomes or not baseline_outcomes:
            raise ValueError("matched ablation requires outcomes for both strategies")
        recorded_ids = {
            event.get("payload", {}).get("experiment_id")
            for event in self._events()
            if event.get("event_type") == "meta.strategy.outcome.recorded"
        }
        requested_ids = {
            item.experiment_id for item in (*strategy_outcomes, *baseline_outcomes)
        }
        if not requested_ids.issubset(recorded_ids):
            raise ValueError("ablation outcomes must be recorded in the evidence ledger first")
        first = strategy_outcomes[0]
        baseline = baseline_outcomes[0]
        if first.strategy_id == baseline.strategy_id:
            raise ValueError("ablation strategies must have different IDs")
        if (
            first.task_family != baseline.task_family
            or first.task_suite_version != baseline.task_suite_version
            or first.evaluator_version != baseline.evaluator_version
        ):
            raise ValueError("ablation outcomes must use the same task family and suite version")

        def scores_by_seed(rows: Sequence[StrategyOutcome], strategy_id: str) -> dict[int, float]:
            scores: dict[int, float] = {}
            for row in rows:
                if (
                    row.strategy_id != strategy_id
                    or row.task_family != first.task_family
                    or row.task_suite_version != first.task_suite_version
                    or row.status not in {"passed", "failed"}
                    or row.score is None
                    or row.seed in scores
                ):
                    raise ValueError(
                        "ablation outcomes must be complete, unique and consistently paired"
                    )
                scores[row.seed] = row.score
            return scores

        scores = scores_by_seed(strategy_outcomes, first.strategy_id)
        baseline_scores = scores_by_seed(baseline_outcomes, baseline.strategy_id)
        if scores.keys() != baseline_scores.keys():
            raise ValueError("ablation strategies must use the same seed set")
        seeds = tuple(sorted(scores))
        deltas = [scores[seed] - baseline_scores[seed] for seed in seeds]
        report = AblationReport(
            strategy_id=first.strategy_id,
            baseline_strategy_id=baseline.strategy_id,
            task_family=first.task_family,
            task_suite_version=first.task_suite_version,
            seeds=seeds,
            sample_count=len(seeds),
            mean_score=sum(scores.values()) / len(seeds),
            baseline_mean_score=sum(baseline_scores.values()) / len(seeds),
            mean_score_delta=sum(deltas) / len(deltas),
            paired_win_rate=sum(delta > 0 for delta in deltas) / len(deltas),
        )
        self.ledger.append(
            ResearchEvent(
                event_type="meta.strategy.ablation.completed",
                payload={
                    "strategy_id": report.strategy_id,
                    "baseline_strategy_id": report.baseline_strategy_id,
                    "task_family": report.task_family,
                    "task_suite_version": report.task_suite_version,
                    "seeds": list(report.seeds),
                    "sample_count": report.sample_count,
                    "mean_score": report.mean_score,
                    "baseline_mean_score": report.baseline_mean_score,
                    "mean_score_delta": report.mean_score_delta,
                    "paired_win_rate": report.paired_win_rate,
                },
            )
        )
        return report
