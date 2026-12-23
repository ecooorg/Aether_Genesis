from __future__ import annotations

import pytest

from aether_genesis.capability import CapabilityGapDetector
from aether_genesis.evidence import EvidenceLedger
from aether_genesis.observation import Observation, SelfObservation


def test_observation_is_persisted_and_summarized(tmp_path) -> None:
    observer = SelfObservation(EvidenceLedger(tmp_path / "events.sqlite3"))
    observer.record(Observation("reasoning", "success", 1.0, "exp-1", {}))
    observer.record(Observation("reasoning", "failure", 0.2, "exp-2", {}))
    summary = observer.summary("reasoning")
    assert summary["observations"] == 2
    assert summary["mean_score"] == pytest.approx(0.6)


def test_observation_rejects_invalid_score() -> None:
    with pytest.raises(ValueError, match="between zero and one"):
        Observation("reasoning", "success", 1.5, "exp-1", {})


def test_gap_detector_requires_repeated_evidence(tmp_path) -> None:
    observer = SelfObservation(EvidenceLedger(tmp_path / "events.sqlite3"))
    observer.record(Observation("reasoning", "failure", 0.1, "exp-1", {}))
    observer.record(Observation("reasoning", "failure", 0.2, "exp-2", {}))
    detector = CapabilityGapDetector(observer, minimum_samples=3)
    assert detector.detect(["reasoning"]) == []
    observer.record(Observation("reasoning", "failure", 0.3, "exp-3", {}))
    gaps = detector.detect(["reasoning"])
    assert len(gaps) == 1
    assert gaps[0].failure_rate == 1.0
