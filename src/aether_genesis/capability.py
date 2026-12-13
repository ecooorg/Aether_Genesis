"""Conservative capability-gap detection over repeated evidence-backed observations."""
from __future__ import annotations

from dataclasses import dataclass

from .observation import SelfObservation


@dataclass(frozen=True, slots=True)
class CapabilityGap:
    capability: str
    sample_count: int
    failure_rate: float
    mean_score: float
    reason: str


class CapabilityGapDetector:
    def __init__(
        self,
        observations: SelfObservation,
        *,
        minimum_samples: int = 3,
        failure_rate_threshold: float = 0.34,
        score_threshold: float = 0.70,
    ) -> None:
        if minimum_samples < 1:
            raise ValueError("minimum_samples must be positive")
        if not 0 <= failure_rate_threshold <= 1 or not 0 <= score_threshold <= 1:
            raise ValueError("thresholds must be between zero and one")
        self.observations = observations
        self.minimum_samples = minimum_samples
        self.failure_rate_threshold = failure_rate_threshold
        self.score_threshold = score_threshold

    def detect(self, capabilities: list[str]) -> list[CapabilityGap]:
        gaps: list[CapabilityGap] = []
        for capability in sorted(set(capabilities)):
            summary = self.observations.summary(capability)
            count = int(summary["observations"])
            if count < self.minimum_samples:
                continue
            failures = int(summary["failures"])
            failure_rate = failures / count
            score = float(summary["mean_score"])
            if failure_rate >= self.failure_rate_threshold or (
                int(summary["scored_observations"]) >= self.minimum_samples
                and score < self.score_threshold
            ):
                reasons = []
                if failure_rate >= self.failure_rate_threshold:
                    reasons.append(f"failure rate {failure_rate:.2f}")
                enough_scores = int(summary["scored_observations"]) >= self.minimum_samples
                if enough_scores and score < self.score_threshold:
                    reasons.append(f"mean score {score:.2f}")
                gaps.append(
                    CapabilityGap(
                        capability,
                        count,
                        failure_rate,
                        score,
                        "; ".join(reasons),
                    )
                )
        return gaps
