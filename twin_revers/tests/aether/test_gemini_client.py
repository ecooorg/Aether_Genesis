import json
from datetime import UTC, datetime, timedelta
from types import SimpleNamespace

import pytest

from aether.llm import gemini_client
from aether.core.model_orchestration import ModelProfile, role_contracts


KEY_NAMES = (
    "GEMINI_API_KEY",
    "GEMINI_API_KEY_1",
    "GEMINI_API_KEY_2",
    "GEMINI_API_KEY_3",
    "GEMINI_API_KEY_4",
    "GEMINI_API_KEY_5",
    "GEMINI_API_KEY_6",
    "GEMINI_API_KEY_7",
    "GEMINI_API_KEY_8",
    "GEMINI_API_KEY_9",
)


@pytest.fixture(autouse=True)
def _reset_key_rotation_cursor(monkeypatch):
    monkeypatch.setattr(gemini_client, "_NEXT_KEY_INDEX", 0)


def _runtime(max_calls=98):
    return {
        "runtime": {
            "max_api_calls_per_pulse": max_calls,
            "max_tokens_per_pulse": 84000,
            "fast_model": "fast",
            "deep_model": "deep",
        }
    }


def _clear_keys(monkeypatch):
    for name in KEY_NAMES:
        monkeypatch.delenv(name, raising=False)


def test_repository_runtime_budgets_are_sevenfold():
    runtime = gemini_client.load_settings()["runtime"]
    assert runtime["max_api_calls_per_pulse"] == 98
    assert runtime["max_tokens_per_pulse"] == 84000


def test_configured_keys_are_ordered_and_deduplicated(monkeypatch):
    for index, name in enumerate(KEY_NAMES):
        monkeypatch.setenv(name, "shared-key" if index == 1 else f"key-{index}")
    assert gemini_client._configured_api_keys() == [
        "key-0", "shared-key", "key-2", "key-3", "key-4", "key-5", "key-6", "key-7", "key-8", "key-9"
    ]


def test_has_api_key_recognizes_any_numbered_carousel_secret(monkeypatch):
    _clear_keys(monkeypatch)
    monkeypatch.setenv("GEMINI_API_KEY_9", "key-nine")
    assert gemini_client.has_api_key() is True


def test_has_api_key_false_when_no_key_exists(monkeypatch):
    _clear_keys(monkeypatch)
    assert gemini_client.has_api_key() is False


def test_legacy_primary_key_remains_supported(monkeypatch):
    _clear_keys(monkeypatch)
    monkeypatch.setenv("GEMINI_API_KEY", "legacy-primary")
    assert gemini_client._configured_api_keys() == ["legacy-primary"]


def test_generate_falls_back_from_primary_to_first_secondary_key(monkeypatch):
    calls = []

    class FakeClient:
        def __init__(self, api_key):
            self.api_key = api_key
            self.models = self

        def generate_content(self, **kwargs):
            calls.append(self.api_key)
            if self.api_key == "bad-primary":
                raise RuntimeError("invalid key")
            return SimpleNamespace(
                text="ok", usage_metadata=SimpleNamespace(total_token_count=3)
            )

    _clear_keys(monkeypatch)
    monkeypatch.setenv("GEMINI_API_KEY", "bad-primary")
    monkeypatch.setenv("GEMINI_API_KEY_4", "good-four")
    monkeypatch.setattr(gemini_client, "load_settings", lambda: _runtime())
    monkeypatch.setattr("google.genai.Client", FakeClient)
    recorded = []
    monkeypatch.setattr(gemini_client, "record_api_call", lambda: recorded.append(1))
    monkeypatch.setattr(gemini_client, "record_tokens", lambda count: None)
    gemini_client.reset_pulse_budget()

    assert gemini_client.generate("hello") == "ok"
    assert calls == ["bad-primary", "good-four"]
    assert len(recorded) == 2


def test_generate_falls_back_through_all_nine_secondary_keys(monkeypatch):
    calls = []
    keys = [f"credential-{index}" for index in range(10)]
    for name, value in zip(KEY_NAMES, keys, strict=True):
        monkeypatch.setenv(name, value)
    monkeypatch.setenv("MODEL_CASCADE_LIGHT", "gemini-3.5-flash-lite,gemini-3.1-flash-lite")
    monkeypatch.setenv("AETHER_GEMINI_DIRECT_MODE", "true")

    class ServiceUnavailable(Exception):
        status_code = 503

    class FakeClient:
        def __init__(self, api_key):
            self.api_key = api_key
            self.models = self

        def generate_content(self, **kwargs):
            calls.append(self.api_key)
            if self.api_key != keys[-1]:
                raise ServiceUnavailable("provider unavailable")
            return SimpleNamespace(text="carousel-ok", usage_metadata=None)

    monkeypatch.setattr(gemini_client, "load_settings", lambda: _runtime())
    monkeypatch.setattr("google.genai.Client", FakeClient)
    recorded = []
    monkeypatch.setattr(gemini_client, "record_api_call", lambda: recorded.append(1))
    monkeypatch.setattr(gemini_client, "record_tokens", lambda count: None)
    gemini_client.reset_pulse_budget()

    assert gemini_client.generate("hello") == "carousel-ok"
    assert calls == keys
    assert len(recorded) == 10


def test_full_two_model_cascade_reaches_tenth_key_within_pulse_budget(monkeypatch):
    keys = [f"credential-{index}" for index in range(10)]
    models = ["gemini-3.5-flash-lite", "gemini-3.1-flash-lite"]
    calls = []
    for name, value in zip(KEY_NAMES, keys, strict=True):
        monkeypatch.setenv(name, value)
    monkeypatch.setenv("MODEL_CASCADE_LIGHT", ",".join(models))
    monkeypatch.setenv("AETHER_GEMINI_DIRECT_MODE", "true")

    class ServiceUnavailable(Exception):
        status_code = 503

    class FakeClient:
        def __init__(self, api_key):
            self.api_key = api_key
            self.models = self

        def generate_content(self, model, **kwargs):
            calls.append((self.api_key, model))
            if self.api_key != keys[-1]:
                raise ServiceUnavailable("provider unavailable")
            return SimpleNamespace(text="last-key-ok", usage_metadata=None)

    monkeypatch.setattr(gemini_client, "load_settings", lambda: _runtime())
    monkeypatch.setattr("google.genai.Client", FakeClient)
    monkeypatch.setattr(gemini_client, "record_api_call", lambda: None)
    monkeypatch.setattr(gemini_client, "record_tokens", lambda count: None)
    gemini_client.reset_pulse_budget()

    assert gemini_client.generate("hello") == "last-key-ok"
    assert calls == [(key, models[0]) for key in keys]
    assert gemini_client._CALLS_THIS_PULSE == 10


def test_generate_fails_clearly_when_no_key_configured(monkeypatch):
    _clear_keys(monkeypatch)
    with pytest.raises(RuntimeError, match="GEMINI_API_KEY"):
        gemini_client.generate("hello")


def test_model_cascade_is_locked_to_exactly_two_approved_models(monkeypatch):
    allowed = ["gemini-3.5-flash-lite", "gemini-3.1-flash-lite"]
    monkeypatch.delenv("MODEL_CASCADE_LIGHT", raising=False)
    monkeypatch.delenv("MODEL_CASCADE_STRONG", raising=False)
    assert gemini_client._model_cascade(False) == allowed
    assert gemini_client._model_cascade(True) == allowed
    monkeypatch.setenv("MODEL_CASCADE_LIGHT", "gemini-3.8-flash")
    with pytest.raises(gemini_client.GeminiRequestError, match="locked"):
        gemini_client._model_cascade(False)


def test_generate_falls_back_across_models_before_second_key(monkeypatch):
    calls = []

    class FakeClient:
        def __init__(self, api_key):
            self.api_key = api_key
            self.models = self

        def generate_content(self, model, **kwargs):
            calls.append((self.api_key, model))
            if model == "gemini-3.5-flash-lite":
                raise RuntimeError("model unavailable")
            return SimpleNamespace(text="cascade-ok", usage_metadata=None)

    monkeypatch.setenv("GEMINI_API_KEY", "first")
    for name in KEY_NAMES[1:]:
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("MODEL_CASCADE_LIGHT", "gemini-3.5-flash-lite,gemini-3.1-flash-lite")
    monkeypatch.setenv("AETHER_GEMINI_DIRECT_MODE", "true")
    monkeypatch.setattr(gemini_client, "load_settings", lambda: _runtime())
    monkeypatch.setattr("google.genai.Client", FakeClient)
    recorded = []
    monkeypatch.setattr(gemini_client, "record_api_call", lambda: recorded.append(1))
    monkeypatch.setattr(gemini_client, "record_tokens", lambda count: None)
    gemini_client.reset_pulse_budget()

    assert gemini_client.generate("hello") == "cascade-ok"
    assert calls == [("first", "gemini-3.5-flash-lite"), ("first", "gemini-3.1-flash-lite")]
    assert len(recorded) == 2


def test_gemini_failure_is_sanitized(monkeypatch):
    class BrokenClient:
        def __init__(self, api_key):
            self.models = self

        def generate_content(self, **kwargs):
            raise RuntimeError("secret=must-never-appear")

    monkeypatch.setenv("GEMINI_API_KEY", "private-key")
    for name in KEY_NAMES[1:]:
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("MODEL_CASCADE_LIGHT", "gemini-3.5-flash-lite,gemini-3.1-flash-lite")
    monkeypatch.setenv("AETHER_GEMINI_DIRECT_MODE", "true")
    monkeypatch.setattr(gemini_client, "load_settings", lambda: _runtime())
    monkeypatch.setattr("google.genai.Client", BrokenClient)
    monkeypatch.setattr(gemini_client, "record_api_call", lambda: None)
    gemini_client.reset_pulse_budget()

    with pytest.raises(gemini_client.GeminiRequestError) as error:
        gemini_client.generate("hello")
    assert "secret=" not in str(error.value)
    assert "private-key" not in str(error.value)
    assert "key1/gemini-3.5-flash-lite:SDK_ERROR" in str(error.value)


def test_model_fallback_attempts_consume_each_api_call_budget(monkeypatch):
    calls = []

    class FakeClient:
        def __init__(self, api_key):
            self.models = self

        def generate_content(self, model, **kwargs):
            calls.append(model)
            raise RuntimeError("unavailable")

    monkeypatch.setenv("GEMINI_API_KEY", "key")
    for name in KEY_NAMES[1:]:
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("MODEL_CASCADE_LIGHT", "gemini-3.5-flash-lite,gemini-3.1-flash-lite")
    monkeypatch.setenv("AETHER_GEMINI_DIRECT_MODE", "true")
    monkeypatch.setattr(
        gemini_client, "load_settings", lambda: _runtime(max_calls=1)
    )
    monkeypatch.setattr("google.genai.Client", FakeClient)
    monkeypatch.setattr(gemini_client, "record_api_call", lambda: None)
    gemini_client.reset_pulse_budget()

    with pytest.raises(gemini_client.GeminiRequestError, match="budget:EXHAUSTED"):
        gemini_client.generate("hello")
    assert calls == ["gemini-3.5-flash-lite"]
    assert gemini_client._CALLS_THIS_PULSE == 1



def _qualified_profile():
    now = datetime.now(UTC)
    return ModelProfile(
        provider="google-gemini",
        model="gemini-3.5-flash-lite",
        revision="2026-12-22",
        tier=2,
        task_families=("researcher", "critic"),
        capabilities=("research", "critique"),
        modalities=("text",),
        tools=(),
        data_classes=("public", "internal"),
        context_tokens=32000,
        input_limit=16000,
        output_limit=2048,
        quality=0.9,
        reliability=0.98,
        latency_ms=900,
        cost_per_1k=0.01,
        available=True,
        evaluated_at=now - timedelta(minutes=1),
        expires_at=now + timedelta(days=1),
        suite_sha256="a" * 64,
        evaluator_sha256="b" * 64,
        prompt_sha256="c" * 64,
        config_sha256="d" * 64,
        config_version="gemini-config@1",
        evidence_ids=("qualification-run-1",),
    )


def test_routed_generation_uses_only_the_measured_model(monkeypatch):
    calls = []

    class FakeClient:
        def __init__(self, api_key):
            self.api_key = api_key
            self.models = self

        def generate_content(self, model, **kwargs):
            calls.append(model)
            return SimpleNamespace(text='{"verdict":"passed"}', usage_metadata=None)

    _clear_keys(monkeypatch)
    monkeypatch.setenv("GEMINI_API_KEY", "route-key")
    monkeypatch.setenv("MODEL_CASCADE_LIGHT", "gemini-3.5-flash-lite,gemini-3.1-flash-lite")
    monkeypatch.setattr(gemini_client, "load_settings", lambda: _runtime())
    monkeypatch.setattr("google.genai.Client", FakeClient)
    monkeypatch.setattr(gemini_client, "record_api_call", lambda: None)
    monkeypatch.setattr(gemini_client, "record_tokens", lambda count: None)
    gemini_client.reset_pulse_budget()

    response = gemini_client.generate_routed("task", _qualified_profile())
    assert json.loads(response)["verdict"] == "passed"
    assert calls == ["gemini-3.5-flash-lite"]


def test_gemini_role_adapter_binds_role_and_returns_json_object(monkeypatch):
    profile = _qualified_profile()
    monkeypatch.setattr(
        gemini_client,
        "generate_routed",
        lambda prompt, selected_profile, response_schema=None: (
            '{"verdict":"passed","evidence_refs":["lab://1"]}'
        ),
    )
    contract = next(item for item in role_contracts() if item.role_id == "researcher")
    adapter = gemini_client.GeminiRoleAdapter("researcher")
    result = adapter(contract, profile, {"question": "test"})
    assert result["verdict"] == "passed"
    with pytest.raises(ValueError, match="does not match"):
        adapter(next(item for item in role_contracts() if item.role_id == "critic"), profile, {})
    assert len(gemini_client.build_gemini_role_handlers()) == 7


def test_next_generation_starts_after_last_successful_key(monkeypatch):
    _clear_keys(monkeypatch)
    monkeypatch.setenv("GEMINI_API_KEY", "slot-zero")
    monkeypatch.setenv("GEMINI_API_KEY_1", "slot-one")
    monkeypatch.setenv("AETHER_GEMINI_DIRECT_MODE", "true")
    monkeypatch.setattr(gemini_client, "load_settings", lambda: _runtime())
    used = []

    class FakeClient:
        def __init__(self, api_key):
            self.api_key = api_key
            self.models = self

        def generate_content(self, model, **kwargs):
            used.append(self.api_key)
            return SimpleNamespace(text="ok", usage_metadata=None)

    monkeypatch.setattr("google.genai.Client", FakeClient)
    monkeypatch.setattr(gemini_client, "record_api_call", lambda: None)
    monkeypatch.setattr(gemini_client, "record_tokens", lambda count: None)
    gemini_client.generate("first")
    gemini_client.generate("second")
    assert used == ["slot-zero", "slot-one"]


def test_required_ten_keys_fail_closed_when_a_slot_is_missing(monkeypatch):
    _clear_keys(monkeypatch)
    monkeypatch.setenv("GEMINI_API_KEY", "slot-zero")
    monkeypatch.setenv("GEMINI_REQUIRE_ALL_KEYS", "true")
    monkeypatch.setattr(gemini_client, "load_settings", lambda: _runtime())
    with pytest.raises(gemini_client.GeminiRequestError, match="ten distinct"):
        gemini_client.generate("hello")


def test_key_cursor_is_persisted_across_separate_calls_and_runs(tmp_path, monkeypatch):
    _clear_keys(monkeypatch)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("GEMINI_KEY_CURSOR_FILE", "state/gemini-key-cursor.json")
    monkeypatch.setenv("GEMINI_API_KEY", "persist-zero")
    monkeypatch.setenv("GEMINI_API_KEY_1", "persist-one")
    monkeypatch.setenv("AETHER_GEMINI_DIRECT_MODE", "true")
    monkeypatch.setattr(gemini_client, "load_settings", lambda: _runtime())
    used = []

    class FakeClient:
        def __init__(self, api_key):
            self.api_key = api_key
            self.models = self

        def generate_content(self, model, **kwargs):
            used.append(self.api_key)
            return SimpleNamespace(text="ok", usage_metadata=None)

    monkeypatch.setattr("google.genai.Client", FakeClient)
    monkeypatch.setattr(gemini_client, "record_api_call", lambda: None)
    monkeypatch.setattr(gemini_client, "record_tokens", lambda count: None)
    gemini_client.generate("first")
    gemini_client._NEXT_KEY_INDEX = 0
    gemini_client.generate("second")
    assert used == ["persist-zero", "persist-one"]
    cursor = json.loads((tmp_path / "state/gemini-key-cursor.json").read_text())
    assert cursor["schema"] == "gemini-key-cursor@1"
    assert cursor["next_key_index"] == 0

def test_full_prompt_byte_budget_fails_before_network_call(monkeypatch):
    _clear_keys(monkeypatch)
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    monkeypatch.setattr(gemini_client, "load_settings", lambda: _runtime())
    with pytest.raises(gemini_client.GeminiRequestError, match="bounded input payload"):
        gemini_client.generate("x" * (160 * 1024 + 1))


def test_generate_passes_structured_response_schema(monkeypatch):
    _clear_keys(monkeypatch)
    monkeypatch.setenv("GEMINI_API_KEY", "schema-key")
    monkeypatch.setenv("AETHER_GEMINI_DIRECT_MODE", "true")
    monkeypatch.setattr(gemini_client, "load_settings", lambda: _runtime())
    monkeypatch.setattr(gemini_client, "record_api_call", lambda: None)
    monkeypatch.setattr(gemini_client, "record_tokens", lambda count: None)
    schema = {
        "type": "OBJECT",
        "properties": {"rationale": {"type": "STRING"}},
        "required": ["rationale"],
    }
    captured = {}

    class FakeClient:
        def __init__(self, api_key):
            self.models = self

        def generate_content(self, model, **kwargs):
            captured.update(kwargs)
            return SimpleNamespace(text='{"rationale":"bounded"}', usage_metadata=None)

    monkeypatch.setattr("google.genai.Client", FakeClient)
    result = gemini_client.generate("bounded prompt", response_schema=schema)
    assert result == '{"rationale":"bounded"}'
    assert captured["config"]["response_mime_type"] == "application/json"
    assert captured["config"]["response_schema"] == schema
