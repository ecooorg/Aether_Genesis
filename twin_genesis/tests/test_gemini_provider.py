from __future__ import annotations

import json
import urllib.error
from io import BytesIO
from typing import Any

import pytest

from aether_genesis.model_orchestration import ModelProfile, default_role_contracts
from aether_genesis.providers.gemini import (
    DEFAULT_MODEL_CASCADE,
    GeminiClient,
    GeminiRequestError,
    GeminiRoleAdapter,
    _api_keys,
    _model_names,
)
from scripts.run_gemini_research import _validate_proposal_document


@pytest.fixture(autouse=True)
def _reset_key_rotation_cursor(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("aether_genesis.providers.gemini._NEXT_KEY_INDEX", 0)


def _success(text: str = "ok") -> bytes:
    return json.dumps(
        {
            "candidates": [{"content": {"parts": [{"text": text}]}}],
            "usageMetadata": {"totalTokenCount": 17},
        }
    ).encode()


class _Response:
    def __init__(self, body: bytes) -> None:
        self.body = body

    def __enter__(self) -> _Response:
        return self

    def __exit__(self, *args: object) -> None:
        return None

    def read(self) -> bytes:
        return self.body


def test_ten_key_slots_are_ordered_and_duplicate_values_are_removed() -> None:
    values = {
        name: f"secret-{index}"
        for index, name in enumerate(
            ("GEMINI_API_KEY",) + tuple(f"GEMINI_API_KEY_{i}" for i in range(1, 10))
        )
    }
    values["GEMINI_API_KEY_7"] = values["GEMINI_API_KEY_2"]
    keys = _api_keys(values)
    assert len(keys) == 9
    assert keys[0].slot == "GEMINI_API_KEY"
    assert keys[-1].slot == "GEMINI_API_KEY_9"


def test_model_cascade_is_locked_to_exactly_two_approved_models() -> None:
    assert _model_names("") == DEFAULT_MODEL_CASCADE
    assert _model_names("gemini-3.5-flash-lite,gemini-3.1-flash-lite") == DEFAULT_MODEL_CASCADE
    with pytest.raises(ValueError, match="locked"):
        _model_names("gemini-3.8-flash")


def test_missing_credentials_fail_closed() -> None:
    with pytest.raises(GeminiRequestError, match="GEMINI_API_KEY"):
        GeminiClient.from_environment({})


def test_full_ten_key_two_model_cascade_uses_twenty_attempts(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    keys = {
        name: f"private-{index}"
        for index, name in enumerate(
            ("GEMINI_API_KEY",) + tuple(f"GEMINI_API_KEY_{i}" for i in range(1, 10))
        )
    }
    env = {
        **keys,
        "MODEL_CASCADE_LIGHT": "gemini-3.5-flash-lite,gemini-3.1-flash-lite",
        "MODEL_CASCADE_STRONG": "gemini-3.5-flash-lite,gemini-3.1-flash-lite",
    }
    client = GeminiClient.from_environment(env)
    seen: list[tuple[str, str]] = []

    def fake_urlopen(request: Any, timeout: float) -> _Response:
        key = request.get_header("X-goog-api-key")
        model = request.full_url.split("/models/")[1].split(":")[0]
        seen.append((str(key), model))
        if len(seen) < 20:
            raise urllib.error.HTTPError(
                request.full_url, 503, "unavailable", {}, BytesIO(b"private response")
            )
        return _Response(_success("cascade complete"))

    monkeypatch.setattr("urllib.request.urlopen", fake_urlopen)
    result = client.generate("bounded prompt")
    assert result.text == "cascade complete"
    assert result.key_slot == "GEMINI_API_KEY_9"
    assert result.attempts == 20
    assert result.total_tokens == 17
    assert len(seen) == 20
    assert seen[-2:] == [
        ("private-8", "gemini-3.1-flash-lite"),
        ("private-9", "gemini-3.1-flash-lite"),
    ]


def test_research_cycle_call_budget_persists_across_generate_calls(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    client = GeminiClient.from_environment(
        {
            "GEMINI_API_KEY": "cycle-key",
            "MODEL_CASCADE_LIGHT": "gemini-3.5-flash-lite,gemini-3.1-flash-lite",
            "GEMINI_MAX_CALLS_PER_CYCLE": "1",
            "GEMINI_MAX_TOKENS_PER_CYCLE": "100",
        }
    )
    monkeypatch.setattr(
        "urllib.request.urlopen",
        lambda request, timeout: _Response(_success("one")),
    )
    first = client.generate("first prompt")
    assert first.text == "one"
    assert client.calls_this_cycle == 1
    assert client.tokens_this_cycle == 17
    with pytest.raises(GeminiRequestError, match="cycle API call budget"):
        client.generate("second prompt")
    client.reset_cycle_budget()
    assert client.generate("third prompt").text == "one"
    assert client.calls_this_cycle == 1


def test_research_cycle_token_budget_caps_requested_output_tokens(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    client = GeminiClient.from_environment(
        {
            "GEMINI_API_KEY": "token-key",
            "MODEL_CASCADE_LIGHT": "gemini-3.5-flash-lite,gemini-3.1-flash-lite",
            "GEMINI_MAX_TOKENS_PER_CYCLE": "23",
        }
    )
    requested: list[int] = []

    def fake_urlopen(request: Any, timeout: float) -> _Response:
        requested.append(json.loads(request.data)["generationConfig"]["maxOutputTokens"])
        return _Response(_success("bounded"))

    monkeypatch.setattr("urllib.request.urlopen", fake_urlopen)
    client.generate("bounded prompt")
    assert requested == [23]
    assert client.tokens_this_cycle == 17


def test_invalid_research_cycle_budgets_fail_closed() -> None:
    with pytest.raises(ValueError, match="positive integer"):
        GeminiClient.from_environment(
            {
                "GEMINI_API_KEY": "key",
                "GEMINI_MAX_CALLS_PER_CYCLE": "0",
            }
        )


def test_auth_failure_skips_remaining_models_for_that_key(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    env = {
        "GEMINI_API_KEY": "invalid-key",
        "GEMINI_API_KEY_1": "valid-key",
        "MODEL_CASCADE_LIGHT": "gemini-3.5-flash-lite,gemini-3.1-flash-lite",
    }
    client = GeminiClient.from_environment(env)
    calls: list[str] = []

    def fake_urlopen(request: Any, timeout: float) -> _Response:
        key = request.get_header("X-goog-api-key")
        calls.append(str(key))
        if key == "invalid-key":
            raise urllib.error.HTTPError(
                request.full_url, 403, "forbidden", {}, BytesIO(b"secret response")
            )
        return _Response(_success())

    monkeypatch.setattr("urllib.request.urlopen", fake_urlopen)
    result = client.generate("prompt")
    assert result.text == "ok"
    assert calls == ["invalid-key", "valid-key"]
    assert result.key_slot == "GEMINI_API_KEY_1"


def test_error_messages_never_include_key_or_provider_body(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    client = GeminiClient.from_environment(
        {
            "GEMINI_API_KEY": "do-not-leak-this",
            "MODEL_CASCADE_LIGHT": "gemini-3.5-flash-lite,gemini-3.1-flash-lite",
        }
    )

    def fake_urlopen(request: Any, timeout: float) -> _Response:
        raise urllib.error.HTTPError(
            request.full_url, 503, "failure", {}, BytesIO(b"do-not-leak-this")
        )

    monkeypatch.setattr("urllib.request.urlopen", fake_urlopen)
    with pytest.raises(GeminiRequestError) as caught:
        client.generate("prompt")
    assert "do-not-leak-this" not in str(caught.value)
    assert "HTTP_503" in str(caught.value)


def test_strong_requests_use_strong_cascade(monkeypatch: pytest.MonkeyPatch) -> None:
    client = GeminiClient.from_environment(
        {
            "GEMINI_API_KEY": "key",
            "MODEL_CASCADE_LIGHT": "gemini-3.5-flash-lite,gemini-3.1-flash-lite",
            "MODEL_CASCADE_STRONG": "gemini-3.5-flash-lite,gemini-3.1-flash-lite",
        }
    )
    seen: list[str] = []

    def fake_urlopen(request: Any, timeout: float) -> _Response:
        seen.append(request.full_url)
        return _Response(_success())

    monkeypatch.setattr("urllib.request.urlopen", fake_urlopen)
    result = client.generate("prompt", strong=True)
    assert "gemini-3.5-flash-lite" in seen[0]
    assert result.model == "gemini-3.5-flash-lite"


def test_proposal_schema_is_bounded_and_requires_falsification() -> None:
    fields = (
        "id",
        "title",
        "problem",
        "hypothesis",
        "intervention",
        "test_plan",
        "success_metric",
        "falsification_condition",
        "risk",
        "prerequisites",
    )
    proposal = {field: field for field in fields}
    result = _validate_proposal_document(
        {
            "cycle_summary": "Three independent ideas.",
            "proposals": [proposal, {**proposal, "id": "two"}, {**proposal, "id": "three"}],
        }
    )
    assert len(result["proposals"]) == 3
    del proposal["falsification_condition"]
    repaired = _validate_proposal_document(
        {
            "cycle_summary": "Summary",
            "proposals": [
                proposal,
                {**proposal, "id": "two"},
                {**proposal, "id": "three"},
            ],
        }
    )
    assert repaired["proposals"][0]["schema_warnings"] == ["falsification_condition"]
    assert repaired["proposals"][0]["falsification_condition"] == (
        "Unspecified; human refinement required"
    )


def test_proposal_schema_normalizes_optional_empty_prerequisites() -> None:
    fields = (
        "id",
        "title",
        "problem",
        "hypothesis",
        "intervention",
        "test_plan",
        "success_metric",
        "falsification_condition",
        "risk",
    )
    proposal = {field: field for field in fields}
    result = _validate_proposal_document(
        {
            "cycle_summary": "A bounded proposal cycle.",
            "proposals": [
                {**proposal, "prerequisites": ""},
                {**proposal, "id": "two", "prerequisites": None},
                {**proposal, "id": "three"},
            ],
        }
    )
    assert [item["prerequisites"] for item in result["proposals"]] == [
        "None specified",
        "None specified",
        "None specified",
    ]


def test_model_json_repair_is_bounded_to_four_attempts() -> None:
    from aether_genesis.providers import GeminiResult
    from scripts.run_gemini_research import _generate_valid_document

    fields = (
        "id",
        "title",
        "problem",
        "hypothesis",
        "intervention",
        "test_plan",
        "success_metric",
        "falsification_condition",
        "risk",
        "prerequisites",
    )
    proposal = {field: field for field in fields}
    valid_response = json.dumps(
        {
            "cycle_summary": "Repaired response",
            "proposals": [
                proposal,
                {**proposal, "id": "two"},
                {**proposal, "id": "three"},
            ],
        }
    )

    class RepairClient:
        def __init__(self) -> None:
            self.budgets: list[int | None] = []

        def generate(self, prompt: str, *, attempt_budget: int | None = None) -> GeminiResult:
            self.budgets.append(attempt_budget)
            response = "{not valid json" if len(self.budgets) == 1 else valid_response
            return GeminiResult(response, "gemini-test", "GEMINI_API_KEY", 2, 9)

    client = RepairClient()
    document, result, attempts, repaired = _generate_valid_document(client, "prompt")
    assert document["cycle_summary"] == "Repaired response"
    assert result.model == "gemini-test"
    assert attempts == 4
    assert repaired is True
    assert client.budgets == [None, 4]


def test_proposal_schema_normalizes_and_deduplicates_model_ids() -> None:
    fields = (
        "id",
        "title",
        "problem",
        "hypothesis",
        "intervention",
        "test_plan",
        "success_metric",
        "falsification_condition",
        "risk",
        "prerequisites",
    )
    proposal = {field: field for field in fields}
    result = _validate_proposal_document(
        {
            "cycle_summary": "Model IDs are normalized.",
            "proposals": [
                {**proposal, "id": "Seed study"},
                {**proposal, "id": "Seed study"},
                {**proposal, "id": "!!!"},
            ],
        }
    )
    ids = [item["id"] for item in result["proposals"]]
    assert ids == ["Seed-study", "Seed-study-2", "proposal-3"]
    assert result["proposals"][0]["schema_warnings"] == ["id_normalized"]
    assert result["proposals"][1]["schema_warnings"] == ["id_normalized", "id_deduplicated"]



def _qualified_profile() -> ModelProfile:
    from datetime import UTC, datetime, timedelta

    now = datetime.now(UTC)
    return ModelProfile(
        provider="google-gemini",
        model_id="gemini-3.5-flash-lite",
        revision="2026-12-22",
        tier=2,
        capabilities=("research", "critique"),
        task_families=("researcher", "critic"),
        limitations=(),
        config_version="gemini-config@1",
        modalities=("text",),
        tools=(),
        context_window=32000,
        quality_score=0.9,
        reliability=0.98,
        latency_ms=900,
        cost_per_1k_tokens=0.01,
        max_input_tokens=16000,
        max_output_tokens=2048,
        available=True,
        data_classifications=("public", "internal"),
        evaluated_at=now - timedelta(minutes=1),
        expires_at=now + timedelta(days=1),
        suite_digest="a" * 64,
        evaluator_digest="b" * 64,
        prompt_digest="c" * 64,
        config_digest="d" * 64,
        run_id="qualification-run-1",
    )


def test_routed_gemini_uses_only_the_qualified_model_not_the_cascade(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    client = GeminiClient.from_environment(
        {
            "GEMINI_API_KEY": "route-key",
            "MODEL_CASCADE_LIGHT": "gemini-3.5-flash-lite,gemini-3.1-flash-lite",
        }
    )
    selected: list[str] = []

    def fake_urlopen(request: Any, timeout: float) -> _Response:
        selected.append(request.full_url.split("/models/")[1].split(":")[0])
        return _Response(_success('{"verdict":"passed"}'))

    monkeypatch.setattr("urllib.request.urlopen", fake_urlopen)
    result = client.generate_routed("task", _qualified_profile())
    assert result.model == "gemini-3.5-flash-lite"
    assert selected == ["gemini-3.5-flash-lite"]


def test_gemini_role_adapter_returns_only_json_object_and_keeps_output_untrusted() -> None:
    class FakeClient:
        def generate_routed(self, prompt: str, profile: ModelProfile) -> Any:
            assert "trust_boundary" in prompt
            assert profile.model_id == "gemini-3.5-flash-lite"
            return type("Result", (), {"text": '{"verdict":"passed"}'})()

    adapter = GeminiRoleAdapter(FakeClient())  # type: ignore[arg-type]
    contract = next(
        item for item in default_role_contracts() if item.role_id == "researcher"
    )
    output = adapter(contract, _qualified_profile(), {"question": "measure"})
    assert output == {"verdict": "passed"}


def test_next_generation_starts_after_last_successful_key(monkeypatch: pytest.MonkeyPatch) -> None:
    client = GeminiClient.from_environment({
        "GEMINI_API_KEY": "slot-zero",
        "GEMINI_API_KEY_1": "slot-one",
        "MODEL_CASCADE_LIGHT": "gemini-3.5-flash-lite,gemini-3.1-flash-lite",
    })
    used = []
    def fake_urlopen(request: Any, timeout: float) -> _Response:
        used.append(request.get_header("X-goog-api-key"))
        return _Response(_success())
    monkeypatch.setattr("urllib.request.urlopen", fake_urlopen)
    client.generate("first")
    client.generate("second")
    assert used == ["slot-zero", "slot-one"]


def test_required_ten_keys_fail_closed_when_a_slot_is_missing() -> None:
    with pytest.raises(GeminiRequestError, match="ten distinct"):
        GeminiClient.from_environment({
            "GEMINI_API_KEY": "slot-zero",
            "GEMINI_REQUIRE_ALL_KEYS": "true",
        })


def test_key_cursor_is_persisted_across_new_client_instances(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("GEMINI_KEY_CURSOR_FILE", "state/gemini-key-cursor.json")
    env = {
        "GEMINI_API_KEY": "persist-zero",
        "GEMINI_API_KEY_1": "persist-one",
        "MODEL_CASCADE_LIGHT": "gemini-3.5-flash-lite,gemini-3.1-flash-lite",
    }
    first_client = GeminiClient.from_environment(env)
    seen = []

    def fake_urlopen(request, timeout):
        seen.append(request.get_header("X-goog-api-key"))
        return _Response(_success())

    monkeypatch.setattr("urllib.request.urlopen", fake_urlopen)
    first_client.generate("first")
    second_client = GeminiClient.from_environment(env)
    second_client.generate("second")
    assert seen == ["persist-zero", "persist-one"]
    cursor = json.loads((tmp_path / "state/gemini-key-cursor.json").read_text())
    assert cursor["schema"] == "gemini-key-cursor@1"
    assert cursor["next_key_index"] == 0

def test_full_prompt_byte_budget_fails_before_network_call():
    client = GeminiClient.from_environment({"GEMINI_API_KEY": "test-key"})
    with pytest.raises(GeminiRequestError, match="bounded input payload"):
        client.generate("x" * (160 * 1024 + 1))


def test_direct_client_constructor_rejects_unapproved_models():
    with pytest.raises(ValueError, match="locked"):
        GeminiClient.from_environment({
            "GEMINI_API_KEY": "test-key",
            "MODEL_CASCADE_LIGHT": "gemini-3.8-flash",
        })


def test_generate_sends_structured_response_schema(monkeypatch: pytest.MonkeyPatch) -> None:
    schema = {
        "type": "OBJECT",
        "properties": {"rationale": {"type": "STRING"}},
        "required": ["rationale"],
    }
    client = GeminiClient.from_environment({"GEMINI_API_KEY": "test-key"})
    captured: dict[str, Any] = {}

    def fake_urlopen(request: Any, timeout: float) -> _Response:
        captured.update(json.loads(request.data.decode("utf-8")))
        return _Response(_success('{"rationale":"bounded"}'))

    monkeypatch.setattr("urllib.request.urlopen", fake_urlopen)
    result = client.generate("bounded prompt", response_schema=schema)
    assert result.text == '{"rationale":"bounded"}'
    assert captured["generationConfig"]["responseMimeType"] == "application/json"
    assert captured["generationConfig"]["responseSchema"] == schema
