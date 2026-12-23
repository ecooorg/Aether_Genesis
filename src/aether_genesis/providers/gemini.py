"""Google Gemini REST adapter with bounded ten-key and model-cascade failover.

This adapter only produces untrusted research text. It never executes or applies model output.
"""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from collections.abc import Mapping, Sequence
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

KEY_ENV_NAMES = ("GEMINI_API_KEY",) + tuple(
    f"GEMINI_API_KEY_{index}" for index in range(1, 10)
)
DEFAULT_MODEL_CASCADE = ("gemini-3.5-flash-lite", "gemini-3.1-flash-lite")
ALLOWED_MODELS = frozenset(DEFAULT_MODEL_CASCADE)
MAX_PROMPT_BYTES = 160 * 1024
_NEXT_KEY_INDEX = 0
GEMINI_API_ROOT = "https://generativelanguage.googleapis.com/v1beta/models"


class GeminiRequestError(RuntimeError):
    """Sanitized provider error; never includes credential values or response bodies."""


@dataclass(frozen=True, slots=True)
class GeminiResult:
    text: str
    model: str
    key_slot: str
    attempts: int
    total_tokens: int


@dataclass(frozen=True, slots=True)
class _ApiKey:
    slot: str
    value: str


def _model_names(value: str | None) -> tuple[str, ...]:
    """Enforce the project-wide, immutable two-model Gemini allowlist."""
    if not value or not value.strip():
        return DEFAULT_MODEL_CASCADE
    names = tuple(dict.fromkeys(item.strip() for item in value.split(",") if item.strip()))
    if names != DEFAULT_MODEL_CASCADE:
        raise ValueError(
            "Gemini model policy is locked to gemini-3.5-flash-lite,"
            "gemini-3.1-flash-lite in that order"
        )
    return DEFAULT_MODEL_CASCADE


def _require_ten_distinct_keys(environ: Mapping[str, str], keys: Sequence[_ApiKey]) -> None:
    if environ.get("GEMINI_REQUIRE_ALL_KEYS", "").strip().casefold() not in {"1", "true", "yes"}:
        return
    configured = {
        name: environ.get(name, "").strip()
        for name in KEY_ENV_NAMES
        if environ.get(name, "").strip()
    }
    first_slot: dict[str, str] = {}
    duplicate_pairs = []
    for name, value in configured.items():
        if value in first_slot:
            duplicate_pairs.append(f"{name} duplicates {first_slot[value]}")
        else:
            first_slot[value] = name
    missing = [name for name in KEY_ENV_NAMES if name not in configured]
    if len(keys) != len(KEY_ENV_NAMES):
        details = []
        if missing:
            details.append("missing slots: " + ",".join(missing))
        if duplicate_pairs:
            details.append("duplicate-value slots: " + ",".join(duplicate_pairs))
        raise GeminiRequestError(
            "Gemini requires ten distinct configured key slots; " + "; ".join(details)
        )


def _key_cursor_path() -> Path | None:
    raw = os.getenv("GEMINI_KEY_CURSOR_FILE", "").strip()
    if not raw:
        return None
    path = Path(raw)
    if path.is_absolute() or any(part in {"", ".", ".."} for part in path.parts):
        raise GeminiRequestError("Gemini key cursor path must be a safe repository-relative path")
    if path.is_symlink():
        raise GeminiRequestError("Gemini key cursor file must not be a symlink")
    return path


def _load_key_cursor(default: int) -> int:
    path = _key_cursor_path()
    if path is None or not path.exists():
        return default
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
        if payload.get("schema") != "gemini-key-cursor@1":
            raise ValueError("unsupported cursor schema")
        index = payload.get("next_key_index")
        if not isinstance(index, int) or not 0 <= index < len(KEY_ENV_NAMES):
            raise ValueError("invalid cursor index")
        return index
    except (OSError, ValueError, TypeError, json.JSONDecodeError) as exc:
        raise GeminiRequestError("Gemini key cursor is invalid: " + type(exc).__name__) from None


def _save_key_cursor(index: int, last_slot: str, last_model: str) -> None:
    path = _key_cursor_path()
    if path is None:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "schema": "gemini-key-cursor@1",
        "next_key_index": index,
        "last_key_slot": last_slot,
        "last_model": last_model,
    }
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(
        json.dumps(payload, sort_keys=True, indent=2) + "\n", encoding="utf-8"
    )
    temporary.replace(path)


def _positive_budget(value: str | None, default: int, name: str) -> int:
    if value is None or not value.strip():
        return default
    try:
        budget = int(value)
    except ValueError:
        raise ValueError(f"{name} must be a positive integer") from None
    if budget <= 0:
        raise ValueError(f"{name} must be a positive integer")
    return budget


def _api_keys(environ: Mapping[str, str]) -> tuple[_ApiKey, ...]:
    result: list[_ApiKey] = []
    seen: set[str] = set()
    for name in KEY_ENV_NAMES:
        value = environ.get(name, "").strip()
        if value and value not in seen:
            result.append(_ApiKey(slot=name, value=value))
            seen.add(value)
    return tuple(result)


class GeminiClient:
    """Direct Gemini API client with deterministic key/model failover."""

    def __init__(
        self,
        api_keys: Sequence[_ApiKey],
        light_models: Sequence[str] = DEFAULT_MODEL_CASCADE,
        strong_models: Sequence[str] = DEFAULT_MODEL_CASCADE,
        *,
        max_attempts: int = 20,
        timeout_seconds: float = 25.0,
        max_output_tokens: int = 2048,
        max_calls_per_cycle: int = 40,
        max_tokens_per_cycle: int = 20_000,
    ) -> None:
        if not api_keys:
            raise GeminiRequestError(
                "Gemini is not configured: add GEMINI_API_KEY or GEMINI_API_KEY_1 through "
                "GEMINI_API_KEY_9 to GitHub Actions secrets"
            )
        if (
            max_attempts <= 0
            or timeout_seconds <= 0
            or max_output_tokens <= 0
            or max_calls_per_cycle <= 0
            or max_tokens_per_cycle <= 0
        ):
            raise ValueError("Gemini request budgets must be positive")
        if (
            tuple(light_models) != DEFAULT_MODEL_CASCADE
            or tuple(strong_models) != DEFAULT_MODEL_CASCADE
        ):
            raise ValueError("GeminiClient accepts only the locked two-model cascade")
        self._api_keys = tuple(api_keys)
        self._light_models = DEFAULT_MODEL_CASCADE
        self._strong_models = DEFAULT_MODEL_CASCADE
        self._max_attempts = max_attempts
        self._timeout_seconds = timeout_seconds
        self._max_output_tokens = max_output_tokens
        self._max_calls_per_cycle = max_calls_per_cycle
        self._max_tokens_per_cycle = max_tokens_per_cycle
        self._calls_this_cycle = 0
        self._tokens_this_cycle = 0

    @classmethod
    def from_environment(
        cls, environ: Mapping[str, str] | None = None
    ) -> GeminiClient:
        values = os.environ if environ is None else environ
        keys = _api_keys(values)
        _require_ten_distinct_keys(values, keys)
        return cls(
            keys,
            _model_names(values.get("MODEL_CASCADE_LIGHT")),
            _model_names(values.get("MODEL_CASCADE_STRONG")),
            max_output_tokens=_positive_budget(
                values.get("GEMINI_MAX_OUTPUT_TOKENS"), 8192, "GEMINI_MAX_OUTPUT_TOKENS"
            ),
            max_calls_per_cycle=_positive_budget(
                values.get("GEMINI_MAX_CALLS_PER_CYCLE"), 40, "GEMINI_MAX_CALLS_PER_CYCLE"
            ),
            max_tokens_per_cycle=_positive_budget(
                values.get("GEMINI_MAX_TOKENS_PER_CYCLE"), 20_000,
                "GEMINI_MAX_TOKENS_PER_CYCLE",
            ),
        )

    @property
    def calls_this_cycle(self) -> int:
        return self._calls_this_cycle

    @property
    def tokens_this_cycle(self) -> int:
        return self._tokens_this_cycle

    def reset_cycle_budget(self) -> None:
        """Reset cumulative request/token accounting at an explicit research-cycle boundary."""
        self._calls_this_cycle = 0
        self._tokens_this_cycle = 0

    @property
    def configured_key_slots(self) -> tuple[str, ...]:
        """Expose configured slot names only; never expose key material."""
        return tuple(item.slot for item in self._api_keys)

    def generate(
        self,
        prompt: str,
        *,
        strong: bool = False,
        response_mime_type: str = "application/json",
        response_schema: dict[str, Any] | None = None,
        attempt_budget: int | None = None,
        model_override: str | None = None,
    ) -> GeminiResult:
        if not prompt.strip():
            raise ValueError("prompt must not be empty")
        input_bytes = len(prompt.encode("utf-8"))
        if input_bytes > MAX_PROMPT_BYTES:
            raise GeminiRequestError(
                f"Gemini prompt exceeds the bounded input payload ({input_bytes} bytes)"
            )
        budget = self._max_attempts if attempt_budget is None else min(
            self._max_attempts, attempt_budget
        )
        if budget <= 0:
            raise ValueError("attempt_budget must be positive")
        if self._calls_this_cycle >= self._max_calls_per_cycle:
            raise GeminiRequestError("Gemini research-cycle API call budget exhausted")
        remaining_tokens = self._max_tokens_per_cycle - self._tokens_this_cycle
        if remaining_tokens <= 0:
            raise GeminiRequestError("Gemini research-cycle token budget exhausted")
        output_token_budget = min(self._max_output_tokens, remaining_tokens)
        if model_override is not None and not model_override.strip():
            raise ValueError("model_override must not be empty")
        if model_override is not None and model_override not in ALLOWED_MODELS:
            raise GeminiRequestError(
                "model_override is outside the locked two-model Gemini allowlist"
            )
        models = (model_override,) if model_override is not None else (
            self._strong_models if strong else self._light_models
        )
        global _NEXT_KEY_INDEX
        failures: list[str] = []
        attempts = 0
        start_index = _load_key_cursor(_NEXT_KEY_INDEX) % len(self._api_keys)
        ordered_keys = self._api_keys[start_index:] + self._api_keys[:start_index]

        blocked_keys: set[str] = set()
        exhausted = False
        for model in models:
            for offset, key in enumerate(ordered_keys):
                key_index = (start_index + offset) % len(self._api_keys)
                if key.slot in blocked_keys:
                    continue
                if attempts >= budget or self._calls_this_cycle >= self._max_calls_per_cycle:
                    failures.append("budget:EXHAUSTED")
                    exhausted = True
                    break
                attempts += 1
                self._calls_this_cycle += 1
                _NEXT_KEY_INDEX = (key_index + 1) % len(self._api_keys)
                _save_key_cursor(_NEXT_KEY_INDEX, key.slot, model)
                try:
                    payload = self._request(
                        key.value,
                        model,
                        prompt,
                        response_mime_type=response_mime_type,
                        response_schema=response_schema,
                        max_output_tokens=output_token_budget,
                    )
                    text = _extract_text(payload)
                    usage = payload.get("usageMetadata", {})
                    token_count = usage.get("totalTokenCount", 0)
                    if not isinstance(token_count, int) or token_count < 0:
                        token_count = 0
                    self._tokens_this_cycle += token_count
                    if token_count > remaining_tokens:
                        raise GeminiRequestError(
                            "Gemini research-cycle token budget exceeded; response discarded"
                        )
                    return GeminiResult(
                        text=text,
                        model=model,
                        key_slot=key.slot,
                        attempts=attempts,
                        total_tokens=token_count,
                    )
                except urllib.error.HTTPError as exc:
                    status = int(exc.code)
                    detail = _http_error_detail(exc, key.value)
                    failures.append(f"{key.slot}/{model}:HTTP_{status}:{detail}")
                    if status in {401, 403}:
                        blocked_keys.add(key.slot)
                except (urllib.error.URLError, TimeoutError, OSError):
                    failures.append(f"{key.slot}/{model}:NETWORK")
                except (ValueError, KeyError, TypeError):
                    failures.append(f"{key.slot}/{model}:INVALID_RESPONSE")
            if exhausted:
                break

        summary = ", ".join(failures[:20]) or "no successful request"
        raise GeminiRequestError(
            f"Gemini request failed after {attempts} attempt(s); input_bytes={input_bytes}; "
            f"sanitized attempts: {summary}. Check key validity, API enablement, "
            "model access and quota."
        )

    def generate_routed(
        self,
        prompt: str,
        profile: Any,
        *,
        response_mime_type: str = "application/json",
        attempt_budget: int | None = None,
    ) -> GeminiResult:
        """Use only the exact evidence-qualified model revision; keys may retry, models may not."""
        profile.validate()
        if profile.provider != "google-gemini":
            raise GeminiRequestError("selected model profile is not supported by Gemini adapter")
        return self.generate(
            prompt,
            response_mime_type=response_mime_type,
            attempt_budget=attempt_budget,
            model_override=profile.model_id,
        )

    def _request(
        self,
        api_key: str,
        model: str,
        prompt: str,
        *,
        response_mime_type: str,
        response_schema: dict[str, Any] | None,
        max_output_tokens: int,
    ) -> dict[str, Any]:
        model_path = urllib.parse.quote(model, safe="-_.")
        url = f"{GEMINI_API_ROOT}/{model_path}:generateContent"
        generation_config: dict[str, Any] = {
            "responseMimeType": response_mime_type,
            "maxOutputTokens": max_output_tokens,
            "temperature": 0.2,
        }
        if response_schema is not None:
            generation_config["responseSchema"] = response_schema
        body = {
            "contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": generation_config,
        }
        request = urllib.request.Request(
            url,
            data=json.dumps(body, ensure_ascii=False).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "x-goog-api-key": api_key,
            },
            method="POST",
        )
        with urllib.request.urlopen(request, timeout=self._timeout_seconds) as response:
            decoded = json.loads(response.read().decode("utf-8"))
        if not isinstance(decoded, dict):
            raise ValueError("Gemini response must be an object")
        return decoded


def _http_error_detail(exc: urllib.error.HTTPError, api_key: str) -> str:
    """Retain Google machine-readable failure reason without leaking credentials."""
    try:
        raw = exc.read(8192).decode("utf-8", errors="replace")
        payload = json.loads(raw) if raw else {}
        error = payload.get("error", {}) if isinstance(payload, dict) else {}
        status = error.get("status", "") if isinstance(error, dict) else ""
        message = error.get("message", "") if isinstance(error, dict) else ""
        details = error.get("details", []) if isinstance(error, dict) else []
        reasons = []
        if isinstance(details, list):
            for item in details[:4]:
                if not isinstance(item, dict):
                    continue
                reason = item.get("reason")
                metadata = item.get("metadata", {})
                if not reason and isinstance(metadata, dict):
                    reason = metadata.get("quota_metric") or metadata.get("quota_id")
                if reason:
                    reasons.append(str(reason))
                violations = item.get("violations", [])
                if isinstance(violations, list):
                    for violation in violations[:2]:
                        if isinstance(violation, dict):
                            metric = violation.get("quotaMetric")
                            quota_id = violation.get("quotaId")
                            description = violation.get("description")
                            reasons.extend(
                                str(value)
                                for value in (metric, quota_id, description)
                                if value
                            )
                retry = item.get("retryDelay")
                if retry:
                    reasons.append("retryDelay=" + str(retry))
        retry_after = exc.headers.get("Retry-After") if exc.headers else None
        if retry_after:
            reasons.append("Retry-After=" + str(retry_after))
        value = " ".join(part for part in [str(status), ",".join(reasons), str(message)] if part)
    except (OSError, UnicodeError, json.JSONDecodeError, AttributeError):
        value = ""
    value = value.replace(api_key, "[REDACTED]")
    return " ".join(value.split())[:520] or "provider_body_unavailable"



def _extract_text(payload: Mapping[str, Any]) -> str:
    candidates = payload.get("candidates")
    if not isinstance(candidates, list) or not candidates:
        raise ValueError("Gemini response has no candidates")
    candidate = candidates[0]
    if not isinstance(candidate, dict):
        raise ValueError("Gemini candidate must be an object")
    content = candidate.get("content")
    if not isinstance(content, dict):
        raise ValueError("Gemini candidate has no content")
    parts = content.get("parts")
    if not isinstance(parts, list):
        raise ValueError("Gemini candidate has no text parts")
    text_parts = [
        part["text"] for part in parts
        if isinstance(part, dict) and isinstance(part.get("text"), str)
    ]
    result = "".join(text_parts).strip()
    if not result:
        raise ValueError("Gemini response text is empty")
    return result


class GeminiRoleAdapter:
    """Adapt the provider to a single role contract; returned JSON remains untrusted."""

    def __init__(self, client: GeminiClient) -> None:
        self.client = client

    def __call__(
        self,
        contract: Any,
        profile: Any,
        payload: Mapping[str, Any],
    ) -> Mapping[str, Any]:
        prompt = json.dumps(
            {
                "role_contract": asdict(contract),
                "task_payload": dict(payload),
                "trust_boundary": (
                    "Return only a JSON object. This output is untrusted, cannot approve "
                    "your own work, and cannot authorize execution, release or promotion."
                ),
            },
            sort_keys=True,
            ensure_ascii=False,
        )
        result = self.client.generate_routed(prompt, profile)
        try:
            output = json.loads(result.text)
        except json.JSONDecodeError as exc:
            raise ValueError("role output is not valid JSON") from exc
        if not isinstance(output, dict):
            raise ValueError("role output must be a JSON object")
        return output
