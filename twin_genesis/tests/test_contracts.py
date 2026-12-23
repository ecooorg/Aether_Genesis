from __future__ import annotations

import json

import pytest

from aether_genesis.contracts import ExperimentResult, ResearchEvent


def test_event_is_json_serializable_and_hash_stable() -> None:
    event = ResearchEvent(event_type="observation", payload={"score": 0.75})
    serialized = event.to_dict()
    assert len(event.content_sha256) == 64
    assert serialized["content_sha256"] == event.content_sha256
    json.dumps(serialized)


def test_event_rejects_empty_type() -> None:
    with pytest.raises(ValueError, match="event_type"):
        ResearchEvent(event_type=" ", payload={})


def test_event_rejects_non_json_payload() -> None:
    with pytest.raises(TypeError):
        ResearchEvent(event_type="observation", payload={"unsupported": object()})


def test_passed_experiment_requires_evaluator() -> None:
    with pytest.raises(ValueError, match="evaluator_version"):
        ExperimentResult(experiment_id="exp-1", status="passed")


def test_incomplete_experiment_is_not_passed() -> None:
    result = ExperimentResult(experiment_id="exp-2", status="inconclusive")
    assert result.status != "passed"


def test_event_rejects_non_standard_json_numbers() -> None:
    with pytest.raises(ValueError):
        ResearchEvent(event_type="observation", payload={"score": float("nan")})


def test_experiment_result_rejects_non_finite_metrics() -> None:
    with pytest.raises(ValueError, match="finite"):
        ExperimentResult(
            experiment_id="exp-nan",
            status="inconclusive",
            metrics={"score": float("inf")},
        )
