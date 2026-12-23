import json
import os

from aether.config_loader import load_settings
from aether.storage.db import record_api_call, record_tokens

_CALLS_THIS_PULSE = 0
_TOKENS_THIS_PULSE = 0

GEMINI_KEY_ENV_NAMES = (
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
ALLOWED_GEMINI_MODELS = ("gemini-3.5-flash-lite", "gemini-3.1-flash-lite")
_NEXT_KEY_INDEX = 0


class GeminiRequestError(RuntimeError):
    """Sanitized Gemini failure; never includes key material or raw SDK text."""


def reset_pulse_budget():
    global _CALLS_THIS_PULSE, _TOKENS_THIS_PULSE
    _CALLS_THIS_PULSE = 0
    _TOKENS_THIS_PULSE = 0


def has_api_key():
    """Return whether any supported Gemini API key is configured."""
    return bool(_configured_api_keys())


def _configured_api_keys():
    """Return configured Gemini keys in deterministic primary-then-carousel order."""
    keys = []
    for name in GEMINI_KEY_ENV_NAMES:
        value = os.getenv(name, "").strip()
        if value and value not in keys:
            keys.append(value)
    return keys


def _model_cascade(deep=False):
    """Return the only two permitted models; environment cannot add or replace either."""
    configured = os.getenv("MODEL_CASCADE_STRONG" if deep else "MODEL_CASCADE_LIGHT", "").strip()
    if configured:
        candidates = tuple(dict.fromkeys(item.strip() for item in configured.split(",") if item.strip()))
        if candidates != ALLOWED_GEMINI_MODELS:
            raise GeminiRequestError(
                "Gemini model policy is locked to gemini-3.5-flash-lite,gemini-3.1-flash-lite"
            )
    legacy = os.getenv("AETHER_DEEP_MODEL" if deep else "AETHER_FAST_MODEL", "").strip()
    if legacy and legacy not in ALLOWED_GEMINI_MODELS:
        raise GeminiRequestError("legacy Gemini model override is outside the locked allowlist")
    return list(ALLOWED_GEMINI_MODELS)


def _require_ten_distinct_keys(keys):
    if os.getenv("GEMINI_REQUIRE_ALL_KEYS", "").strip().casefold() not in {"1", "true", "yes"}:
        return
    if len(keys) != len(GEMINI_KEY_ENV_NAMES):
        missing = [name for name in GEMINI_KEY_ENV_NAMES if not os.getenv(name, "").strip()]
        raise GeminiRequestError(
            "Gemini requires ten distinct configured key slots; missing slots: "
            + (",".join(missing) or "duplicate key values")
        )


def _safe_error_detail(exc, keys):
    """Expose provider status/message for diagnosis while redacting credentials."""
    value = getattr(exc, "message", None) or str(exc)
    response = getattr(exc, "response", None)
    if response is not None:
        try:
            payload = response.json()
            error = payload.get("error", payload) if isinstance(payload, dict) else {}
            if isinstance(error, dict):
                value = error.get("message") or error.get("status") or value
        except Exception:
            pass
    for key in keys:
        value = value.replace(key, "[REDACTED]")
    return " ".join(str(value).split())[:220] or "provider_detail_unavailable"


def _safe_error_code(exc):
    """Extract only a numeric HTTP status or a generic SDK error category."""
    response = getattr(exc, "response", None)
    for value in (
        getattr(exc, "status_code", None),
        getattr(response, "status_code", None),
        getattr(exc, "code", None),
    ):
        if isinstance(value, int):
            return str(value)
    name = type(exc).__name__.casefold()
    if "auth" in name or "permission" in name:
        return "AUTH"
    if "timeout" in name:
        return "TIMEOUT"
    if "connection" in name or "transport" in name:
        return "NETWORK"
    return "SDK_ERROR"


def generate(prompt, deep=False, response_schema=None, model_override=None):
    global _CALLS_THIS_PULSE, _TOKENS_THIS_PULSE
    settings = load_settings()
    runtime = settings["runtime"]
    keys = _configured_api_keys()
    if not keys:
        raise GeminiRequestError(
            "Gemini is not configured: add GEMINI_API_KEY or one of "
            "GEMINI_API_KEY_1 through GEMINI_API_KEY_9 to Actions secrets"
        )
    _require_ten_distinct_keys(keys)
    if _CALLS_THIS_PULSE >= runtime["max_api_calls_per_pulse"]:
        raise GeminiRequestError("Aether per-pulse API call budget exhausted")
    if _TOKENS_THIS_PULSE >= runtime["max_tokens_per_pulse"]:
        raise GeminiRequestError("Aether per-pulse token budget exhausted")

    # Direct mode deliberately uses Google's official SDK endpoint. The Jina Reader
    # integration is for web retrieval only and never proxies Gemini requests.
    direct_mode = os.getenv("AETHER_GEMINI_DIRECT_MODE", "true").strip().casefold() in {
        "1", "true", "yes", "on"
    }
    if not direct_mode:
        raise GeminiRequestError(
            "AETHER_GEMINI_DIRECT_MODE must be true; proxied Gemini transport is not configured"
        )

    from google import genai

    if model_override is not None and not str(model_override).strip():
        raise ValueError("model_override must not be empty")
    if model_override is not None and model_override not in ALLOWED_GEMINI_MODELS:
        raise GeminiRequestError("model_override is outside the locked two-model Gemini allowlist")
    models = [model_override] if model_override is not None else _model_cascade(deep)
    config = (
        {"response_mime_type": "application/json", "response_schema": response_schema}
        if response_schema else None
    )
    failures = []
    response = None
    budget_exhausted = False

    # Rotate the starting key across calls; after any used key, the next call starts
    # with its successor. Within a call each key gets the complete two-model cascade.
    global _NEXT_KEY_INDEX
    start_index = _NEXT_KEY_INDEX % len(keys)
    ordered_keys = keys[start_index:] + keys[:start_index]
    for offset, key in enumerate(ordered_keys):
        key_index = ((start_index + offset) % len(keys)) + 1
        try:
            client = genai.Client(api_key=key)
        except Exception as exc:
            failures.append(
                f"key{key_index}:{_safe_error_code(exc)}:{_safe_error_detail(exc, keys)}"
            )
            _NEXT_KEY_INDEX = (start_index + offset + 1) % len(keys)
            continue

        for model in models:
            if _CALLS_THIS_PULSE >= runtime["max_api_calls_per_pulse"]:
                budget_exhausted = True
                failures.append("budget:EXHAUSTED")
                break
            _CALLS_THIS_PULSE += 1
            record_api_call()
            try:
                response = client.models.generate_content(
                    model=model, contents=prompt, config=config
                )
                break
            except Exception as exc:
                code = _safe_error_code(exc)
                detail = _safe_error_detail(exc, keys)
                failures.append(f"key{key_index}/{model}:{code}:{detail}")
                # A credential-specific auth failure will not improve by changing
                # models; move directly to the next independently configured key.
                if code in {"AUTH", "401", "403"}:
                    break

        _NEXT_KEY_INDEX = (start_index + offset + 1) % len(keys)
        if response is not None or budget_exhausted:
            break

    if response is None:
        attempts = ", ".join(failures[:14]) or "no successful request"
        raise GeminiRequestError(
            f"Gemini request failed after {len(keys)} key(s) and {len(models)} model(s); "
            f"sanitized attempts: {attempts}. Check key validity, API enablement, "
            "model access and quota."
        )

    usage = getattr(response, "usage_metadata", None)
    tokens = max(0, int(getattr(usage, "total_token_count", 0) or 0)) if usage else 0
    _TOKENS_THIS_PULSE += tokens
    record_tokens(tokens)
    return response.text or ""



def generate_routed(prompt, profile, response_schema=None):
    """Use the exact evidence-qualified model; key rotation never changes model identity."""
    profile.validate()
    if profile.provider != "google-gemini":
        raise GeminiRequestError("selected model profile is not supported by Gemini adapter")
    return generate(
        prompt,
        response_schema=response_schema,
        model_override=profile.model,
    )


class GeminiRoleAdapter:
    """Role-specific adapter; provider output is parsed as data and remains untrusted."""

    def __init__(self, role_id):
        self.role_id = role_id

    def __call__(self, contract, profile, payload):
        if contract.role_id != self.role_id:
            raise ValueError("role contract does not match adapter identity")
        prompt = json.dumps(
            {
                "role_contract": {
                    "role_id": contract.role_id,
                    "version": contract.version,
                    "purpose": contract.purpose,
                    "input_schema": contract.input_schema,
                    "output_schema": contract.output_schema,
                    "authority": contract.authority,
                    "minimum_tier": contract.minimum_tier,
                    "context_policy": contract.context_policy,
                    "handoff_policy": contract.handoff_policy,
                    "error_policy": contract.error_policy,
                },
                "task_payload": dict(payload),
                "trust_boundary": (
                    "Return only one JSON object. Output is untrusted; do not approve your own "
                    "work and do not authorize execution, release or promotion."
                ),
            },
            sort_keys=True,
            ensure_ascii=False,
        )
        response = generate_routed(prompt, profile)
        try:
            result = json.loads(response)
        except (TypeError, json.JSONDecodeError) as exc:
            raise ValueError("role output is not valid JSON") from exc
        if not isinstance(result, dict):
            raise ValueError("role output must be a JSON object")
        return result


def build_gemini_role_handlers():
    """Return seven distinct role adapters suitable for RoleRuntime injection."""
    from aether.core.model_orchestration import ROLES

    return {role: GeminiRoleAdapter(role) for role in ROLES}
