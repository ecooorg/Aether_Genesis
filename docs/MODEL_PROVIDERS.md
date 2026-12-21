# Model Provider Configuration

This document remains the operational source of truth for the currently implemented Gemini adapter, model cascades, key slots and budgets. The target L0–L3 task-routing contract is defined in [AI_MODEL_ORCHESTRATION.md](AI_MODEL_ORCHESTRATION.md). No multi-provider router or additional provider access is implied; use only configured adapters until a separately tested implementation is delivered.


## Gemini credential carousel

The optional Gemini adapter reads these GitHub Actions secret names in deterministic order:
1. `GEMINI_API_KEY`
2. `GEMINI_API_KEY_1` through `GEMINI_API_KEY_9`

Empty values are skipped and duplicate secret values are deduplicated. The adapter exposes configured slot names for diagnostics, never key material. Credentials are sent only in the Google API request header and are never placed in candidate environments or artifacts.

## Key and model cascade

For each key, the adapter tries the selected model cascade in order. A 401/403 authentication or permission failure skips the remaining models for that key and advances to the next key. Quota, server, network and invalid-response failures continue through the model cascade before moving to the next key. Error summaries contain only key-slot names, model IDs and sanitized status categories.

`MODEL_CASCADE_LIGHT` and `MODEL_CASCADE_STRONG` are comma-separated ordered model lists. The configured lists are deduplicated while preserving order. Current repository defaults are `gemini-3.5-flash-lite,gemini-3.1-flash-lite`; GitHub Actions variables override the defaults.

## API budgets

- Maximum attempts per generation request: 20 (ten keys × two models).
- Default cumulative calls per research-cycle client: 40.
- Default cumulative token budget per research cycle: 20,000.
- Output-token allowance is capped by the remaining cycle token budget.
- `GEMINI_MAX_CALLS_PER_CYCLE` and `GEMINI_MAX_TOKENS_PER_CYCLE` can override the cumulative budgets with positive integers.
- A new workflow run creates a new client and therefore a new budget. `reset_cycle_budget()` is available only for an explicit in-process cycle boundary.

The Gemini workflow runs on a 12-hour schedule, relevant source changes and manual dispatch. It retains proposal and failure evidence for 30 days. A successful live run confirms only the key/model slot used in that run; fallback keys are exercised by deterministic mocked tests and are not presumed live-validated unless a real fallback occurs.

## Trust boundary

Gemini output is untrusted research text. The workflow scores, validates and deduplicates proposals; it does not apply model-generated patches, execute generated source, or write to `main`. Model calls are an optional research aid and are not required for offline core tests or Stage A.
