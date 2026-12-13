from __future__ import annotations

import pytest

from scripts.review_gemini_proposal import _parse_review_response


def test_independent_review_requires_high_confidence_and_no_risk_flags() -> None:
    result = _parse_review_response(
        '{"decision":"approved","rationale":"Bounded and falsifiable.",'
        '"confidence":0.91,"risk_flags":[]}'
    )
    assert result["decision"] == "approved"
    assert result["model_decision"] == "approved"


def test_independent_review_fails_closed_on_low_confidence() -> None:
    result = _parse_review_response(
        '{"decision":"approved","rationale":"Insufficient evidence.",'
        '"confidence":0.79,"risk_flags":[]}'
    )
    assert result["decision"] == "rejected"
    assert result["model_decision"] == "approved"


def test_independent_review_fails_closed_when_risk_flags_exist() -> None:
    result = _parse_review_response(
        '{"decision":"approved","rationale":"Potential sandbox impact.",'
        '"confidence":0.99,"risk_flags":["sandbox boundary not proven"]}'
    )
    assert result["decision"] == "rejected"


@pytest.mark.parametrize(
    "response",
    [
        "not json",
        "[]",
        '{"decision":"maybe","rationale":"x","confidence":0.9,"risk_flags":[]}',
        '{"decision":"approved","rationale":"","confidence":0.9,"risk_flags":[]}',
        '{"decision":"approved","rationale":"x","confidence":2,"risk_flags":[]}',
        '{"decision":"approved","rationale":"x","confidence":0.9,"risk_flags":"none"}',
    ],
)
def test_independent_review_rejects_malformed_model_output(response: str) -> None:
    with pytest.raises(ValueError):
        _parse_review_response(response)
