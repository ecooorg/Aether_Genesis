"""Deterministic quality/novelty parent selection for Genesis populations.

Kept in a focused module so the selector can be independently inspected and
bounded candidate search can target it without widening per-file limits.
"""
from __future__ import annotations

import math
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .evolution import CandidateRecord


class NoveltySearch:
    """Deterministic k-nearest-neighbor novelty score over behavior descriptors."""

    def __init__(self, neighbors: int = 5) -> None:
        if neighbors <= 0:
            raise ValueError("neighbors must be positive")
        self.neighbors = neighbors

    def score(
        self,
        descriptor: tuple[float, ...],
        population: list[CandidateRecord],
    ) -> float:
        distances = []
        for record in population:
            if len(record.descriptor) != len(descriptor):
                continue
            distances.append(
                math.sqrt(
                    sum(
                        (left - right) ** 2
                        for left, right in zip(descriptor, record.descriptor, strict=True)
                    )
                )
            )
        if not distances:
            return 1.0
        nearest = sorted(distances)[: self.neighbors]
        return sum(nearest) / len(nearest)


class ParentSelector:
    """Deterministic quality/novelty selector; selection never bypasses evaluation."""

    def __init__(self, novelty_weight: float = 0.25, neighbors: int = 5) -> None:
        if not math.isfinite(novelty_weight) or novelty_weight < 0:
            raise ValueError("novelty_weight must be finite and non-negative")
        self.novelty_weight = novelty_weight
        self.novelty = NoveltySearch(neighbors)

    def select(self, population: list[CandidateRecord]) -> CandidateRecord:
        if not population:
            raise ValueError("cannot select a parent from an empty population")
        ranked = [
            (
                record.quality + self.novelty_weight * self.novelty.score(
                    record.descriptor,
                    [
                        other for other in population
                        if other.candidate_sha256 != record.candidate_sha256
                    ],
                ),
                record.candidate_sha256,
                record,
            )
            for record in population
        ]
        return max(ranked, key=lambda item: (item[0], item[1]))[2]
