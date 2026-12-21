"""Deterministic quality triage and cross-cycle deduplication for research proposals."""
from __future__ import annotations

import hashlib
import json
import os
import re
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

HISTORY_SCHEMA_VERSION = 1
MAX_HISTORY_ENTRIES = 500
DUPLICATE_THRESHOLD = 0.78
_TOKEN = re.compile(r"[a-z0-9]+")
_STOP_WORDS = {
    "about", "after", "also", "and", "are", "for", "from", "into", "its",
    "more", "only", "our", "that", "the", "their", "then", "this", "through",
    "with", "will", "would", "should", "could", "using", "use", "when", "where",
    "which", "while", "than", "there", "these", "those", "they", "them",
}
_METRIC_WORDS = {
    "accuracy", "pass", "rate", "latency", "memory", "tokens", "error",
    "coverage", "throughput", "regression", "score", "count", "seconds",
    "milliseconds", "bytes", "variance", "precision", "recall", "failures",
}
_FALSIFIERS = {
    "below", "above", "less", "more", "unless", "fails", "failure", "zero",
    "never", "not", "does", "cannot", "exceed", "within", "outside", "increase",
    "decrease", "regression", "threshold", "greater", "lower",
}
_TEST_ACTIONS = {
    "assert", "benchmark", "compare", "count", "evaluate", "measure", "profile",
    "repeat", "run", "sample", "test", "track", "validate", "verify",
}
_CAUSAL_MARKERS = {"because", "if", "when", "therefore", "reduce", "improve", "increase"}


def _tokens(value: str) -> set[str]:
    return {
        token for token in _TOKEN.findall(value.casefold())
        if len(token) > 2 and token not in _STOP_WORDS
    }


def _proposal_token_groups(proposal: Mapping[str, str]) -> tuple[set[str], set[str]]:
    core_fields = ("title", "problem", "hypothesis", "intervention")
    detail_fields = ("test_plan", "success_metric", "falsification_condition")
    core = _tokens(" ".join(proposal[field] for field in core_fields))
    details = _tokens(" ".join(proposal[field] for field in detail_fields))
    return core, details


def _jaccard(left: set[str], right: set[str]) -> float:
    union = left | right
    return len(left & right) / len(union) if union else 0.0


def _similarity(core: set[str], details: set[str], entry: Mapping[str, Any]) -> float:
    prior_core = set(entry.get("core_tokens", []))
    prior_details = set(entry.get("detail_tokens", []))
    return 0.7 * _jaccard(core, prior_core) + 0.3 * _jaccard(details, prior_details)


def _fingerprint(core: set[str], details: set[str]) -> str:
    canonical = "core:" + " ".join(sorted(core)) + "\ndetails:" + " ".join(sorted(details))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _quality_score(proposal: Mapping[str, str]) -> tuple[int, list[str]]:
    metric_tokens = _tokens(proposal["success_metric"])
    falsification_tokens = _tokens(proposal["falsification_condition"])
    test_tokens = _tokens(proposal["test_plan"])
    hypothesis_tokens = _tokens(proposal["hypothesis"])
    checks = {
        "measurable_success_metric": bool(
            metric_tokens & _METRIC_WORDS or re.search(r"\d", proposal["success_metric"])
        ),
        "explicit_falsification_condition": bool(
            falsification_tokens & _FALSIFIERS
            or re.search(r"\d", proposal["falsification_condition"])
        ),
        "operational_test_plan": bool(test_tokens & _TEST_ACTIONS),
        "testable_hypothesis": bool(hypothesis_tokens & _CAUSAL_MARKERS),
        "specific_risk_statement": len(proposal["risk"].split()) >= 8,
        "bounded_prerequisites": len(proposal["prerequisites"].split()) >= 4,
    }
    weights = {
        "measurable_success_metric": 25,
        "explicit_falsification_condition": 20,
        "operational_test_plan": 20,
        "testable_hypothesis": 15,
        "specific_risk_statement": 10,
        "bounded_prerequisites": 10,
    }
    score = sum(weights[name] for name, passed in checks.items() if passed)
    return score, [name for name, passed in checks.items() if passed]


def load_history(path: Path) -> list[dict[str, Any]]:
    """Load a bounded, schema-checked history file; malformed history fails closed."""
    if not path.exists():
        return []
    if path.stat().st_size > 2_000_000:
        raise ValueError("proposal history file exceeds the size limit")
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict) or value.get("schema_version") != HISTORY_SCHEMA_VERSION:
        raise ValueError("proposal history has an unsupported schema")
    entries = value.get("entries")
    if not isinstance(entries, list) or len(entries) > MAX_HISTORY_ENTRIES:
        raise ValueError("proposal history entry list is invalid or oversized")
    cleaned: list[dict[str, Any]] = []
    for entry in entries:
        if not isinstance(entry, dict):
            raise ValueError("proposal history contains a malformed entry")
        fingerprint = entry.get("fingerprint")
        core = entry.get("core_tokens")
        details = entry.get("detail_tokens")
        if (
            not isinstance(fingerprint, str)
            or not re.fullmatch(r"[0-9a-f]{64}", fingerprint)
            or not isinstance(core, list)
            or not isinstance(details, list)
            or any(not isinstance(token, str) for token in core + details)
        ):
            raise ValueError("proposal history entry failed validation")
        cleaned.append({
            "fingerprint": fingerprint,
            "proposal_id": str(entry.get("proposal_id", ""))[:120],
            "title": str(entry.get("title", ""))[:300],
            "core_tokens": core[:500],
            "detail_tokens": details[:500],
            "cycle_id": str(entry.get("cycle_id", ""))[:120],
            "created_at": str(entry.get("created_at", ""))[:80],
        })
    return cleaned


def assess_proposals(
    proposals: Sequence[Mapping[str, str]],
    history: Sequence[Mapping[str, Any]],
    *,
    cycle_id: str,
    created_at: str,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Annotate proposals with rubric checks and deterministic near-duplicate matches."""
    known = [dict(entry) for entry in history]
    assessed: list[dict[str, Any]] = []
    seen_fingerprints = {str(entry["fingerprint"]) for entry in known}

    for proposal in proposals:
        core, details = _proposal_token_groups(proposal)
        fingerprint = _fingerprint(core, details)
        score, passed_checks = _quality_score(proposal)
        best_entry: Mapping[str, Any] | None = None
        best_similarity = 0.0
        if fingerprint in seen_fingerprints:
            best_similarity = 1.0
            best_entry = next(entry for entry in known if entry["fingerprint"] == fingerprint)
        else:
            for entry in known:
                similarity = _similarity(core, details, entry)
                if similarity > best_similarity:
                    best_similarity = similarity
                    best_entry = entry

        is_duplicate = best_entry is not None and best_similarity >= DUPLICATE_THRESHOLD
        disposition = (
            "duplicate" if is_duplicate
            else "novel_review" if score >= 60
            else "novel_needs_refinement"
        )
        item: dict[str, Any] = dict(proposal)
        item.update({
            "quality_score": score,
            "quality_checks_passed": passed_checks,
            "quality_rubric_version": 1,
            "disposition": disposition,
            "duplicate_similarity": round(best_similarity, 3) if is_duplicate else 0.0,
            "duplicate_of": (
                f"{best_entry.get('cycle_id', 'history')}:{best_entry.get('proposal_id', '')}"
                if is_duplicate and best_entry is not None else None
            ),
        })
        assessed.append(item)

        if not is_duplicate:
            known.append({
                "fingerprint": fingerprint,
                "proposal_id": proposal["id"],
                "title": proposal["title"],
                "core_tokens": sorted(core),
                "detail_tokens": sorted(details),
                "cycle_id": cycle_id,
                "created_at": created_at,
            })
            seen_fingerprints.add(fingerprint)

    return assessed, known[-MAX_HISTORY_ENTRIES:]


def save_history(path: Path, entries: Sequence[Mapping[str, Any]]) -> None:
    """Atomically persist only the bounded, validated history index."""
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "schema_version": HISTORY_SCHEMA_VERSION,
        "entries": list(entries[-MAX_HISTORY_ENTRIES:]),
    }
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(
        json.dumps(payload, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
        encoding="utf-8",
    )
    os.replace(temporary, path)
