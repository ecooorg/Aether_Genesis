#!/usr/bin/env python3
"""Build a compact, owner-only diagnostics snapshot from canonical Aether evidence sources."""
from __future__ import annotations
import argparse, json, os, re, sys, urllib.error, urllib.request
from collections import Counter, defaultdict
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_API = "https://aether-chat-api.ecooorg.workers.dev"
SCHEMA = "aether-diagnostics@1"

def read_json(path: Path) -> dict[str, Any] | None:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
        return value if isinstance(value, dict) else None
    except (OSError, ValueError):
        return None

def read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows = []
    try:
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                value = json.loads(line)
                if isinstance(value, dict): rows.append(value)
            except ValueError: pass
    except OSError: pass
    return rows

def setting_bool(text: str, key: str) -> bool | None:
    match = re.search(r"(?m)^\s*" + re.escape(key) + r":\s*(true|false)\s*(?:#.*)?$", text)
    return match.group(1) == "true" if match else None

def short(value: Any, size: int = 12) -> str | None:
    return str(value)[:size] if value else None


def timestamp_age_seconds(value: Any) -> int | None:
    if not value:
        return None
    try:
        parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=UTC)
        return max(0, int((datetime.now(UTC) - parsed).total_seconds()))
    except ValueError:
        return None

def summarize_reverse(trial: dict[str, Any] | None, settings_text: str) -> dict[str, Any]:
    if not trial:
        return {"available": False, "status": "unavailable", "warnings": ["Reverse trial state could not be read."]}
    history = trial.get("attempt_history") if isinstance(trial.get("attempt_history"), list) else []
    counts = Counter(str(item.get("status", "unknown")) for item in history if isinstance(item, dict))
    settings_global = setting_bool(settings_text, "evolution_enabled")
    settings_test = setting_bool(settings_text, "test_evolution_enabled")
    state_global, state_test = trial.get("global_evolution_enabled"), trial.get("test_evolution_enabled")
    warnings = []
    if settings_global is not None and state_global is not None and settings_global != bool(state_global):
        warnings.append("Global evolution flag differs between settings and trial state; settings are authoritative.")
    if settings_test is not None and state_test is not None and settings_test != bool(state_test):
        warnings.append("Test-evolution flag differs between settings and trial state; settings are authoritative.")
    recorded_age = timestamp_age_seconds(trial.get("recorded_at"))
    if recorded_age is not None and recorded_age > 3600:
        warnings.append(f"Reverse trial state is stale ({recorded_age // 60} minutes old).")
    candidates = {str(item.get("candidate_sha")) for item in history if isinstance(item, dict) and item.get("candidate_sha")}
    latest = next((item for item in reversed(history) if isinstance(item, dict)), {})
    validated = sum(value for key, value in counts.items() if key in {"test_validated", "validated"})
    failed = sum(value for key, value in counts.items() if key in {"failed", "rejected"})
    rolled_back = sum(value for key, value in counts.items() if key in {"rolled_back", "test_rolled_back"})
    return {
        "available": True, "status": str(trial.get("status", "unknown")),
        "attempts": int(trial.get("attempt_count") or len(history)), "history_records": len(history),
        "status_counts": dict(counts), "validated": validated, "failed": failed, "rolled_back": rolled_back,
        "unique_candidates": len(candidates),
        "global_evolution_enabled": settings_global if settings_global is not None else (bool(state_global) if state_global is not None else None),
        "test_evolution_enabled": settings_test if settings_test is not None else (bool(state_test) if state_test is not None else None),
        "trial_global_evolution_enabled": state_global, "trial_test_evolution_enabled": state_test,
        "recorded_age_seconds": recorded_age,
        "settings_global_evolution_enabled": settings_global, "settings_test_evolution_enabled": settings_test,
        "last_completed_phase": trial.get("last_completed_phase"),
        "last_attempt": {"status": latest.get("status"), "run_id": latest.get("workflow_run_id"),
                         "candidate_sha": short(latest.get("candidate_sha")), "base_sha": short(latest.get("base_sha"))},
        "recorded_at": trial.get("recorded_at"), "warnings": warnings,
        "recent_attempts": [{"status": item.get("status"), "run_id": item.get("workflow_run_id"),
                             "candidate_sha": short(item.get("candidate_sha")), "base_sha": short(item.get("base_sha"))}
                            for item in history[-20:] if isinstance(item, dict)],
    }

def summarize_genesis(rows: list[dict[str, Any]]) -> dict[str, Any]:
    if not rows:
        return {"available": False, "status": "unavailable", "warnings": ["Genesis population history could not be read."]}
    latest, window = rows[-1], rows[-100:]
    improvements = sum(bool(item.get("improvements")) for item in window)
    mean_solved = round(sum(int(item.get("solved") or 0) for item in window) / len(window), 2)
    warnings = []
    latest_age = timestamp_age_seconds(latest.get("at"))
    if latest_age is not None and latest_age > 3600:
        warnings.append(f"Genesis population history is stale ({latest_age // 60} minutes old).")
    if len(window) >= 20 and improvements == 0:
        warnings.append(f"No recorded improvement in the last {len(window)} generations; possible search saturation.")
    return {
        "available": True, "generation": int(latest.get("generation") or len(rows)), "generations_recorded": len(rows),
        "solved": int(latest.get("solved") or 0), "total_tasks": len(latest.get("best_correct") or {}),
        "total_correct": int(latest.get("total_correct") or 0),
        "improvement_generations_total": sum(bool(item.get("improvements")) for item in rows),
        "window_size": len(window), "improvement_generations_window": improvements,
        "mean_solved_window": mean_solved, "stagnation": len(window) >= 20 and improvements == 0,
        "last_run_id": latest.get("run_id"), "last_at": latest.get("at"), "latest_age_seconds": latest_age,
        "source_commit": short(latest.get("source_commit")), "latest_improvements": latest.get("improvements") or [],
        "warnings": warnings,
        "recent_generations": [{"generation": item.get("generation"), "at": item.get("at"), "solved": item.get("solved"),
                                "total_correct": item.get("total_correct"),
                                "improvements": [str(change.get("task")) for change in (item.get("improvements") or [])
                                                 if isinstance(change, dict)][:5], "run_id": item.get("run_id")}
                               for item in rows[-20:]],
    }

def summarize_lab(data_root: Path) -> dict[str, Any]:
    ledger = data_root / "lab" / "lab-ledger"
    status, evidence = read_json(ledger / "status.json"), read_jsonl(ledger / "evidence.jsonl")
    if not status:
        return {"available": False, "status": "unavailable", "warnings": ["Private Lab ledger is unavailable."]}
    totals = status.get("totals") if isinstance(status.get("totals"), dict) else {}
    recent, verdicts = evidence[-150:], Counter()
    projects: dict[str, Counter[str]] = defaultdict(Counter)
    for item in recent:
        verdict = str(item.get("verdict", "unknown")); verdicts[verdict] += 1
        project = item.get("project") if isinstance(item.get("project"), dict) else {}
        projects[str(project.get("id", "unknown"))][verdict] += 1
    head, last_id = status.get("head"), evidence[-1].get("id") if evidence else None
    warnings = []
    freshness_seconds = None
    generated_at = status.get("generated_at")
    if generated_at:
        try:
            generated = datetime.fromisoformat(str(generated_at).replace("Z", "+00:00"))
            freshness_seconds = max(0, int((datetime.now(UTC) - generated).total_seconds()))
            if freshness_seconds > 3600:
                warnings.append(f"Lab ledger status snapshot is stale ({freshness_seconds // 60} minutes old).")
        except ValueError:
            warnings.append("Lab ledger status snapshot has an invalid generated_at timestamp.")
    if head and last_id and head != last_id: warnings.append("Lab ledger head does not match the last readable evidence record.")
    if int(status.get("records") or 0) != len(evidence): warnings.append("Lab ledger record count differs from the readable evidence file.")
    return {
        "available": True, "status": "attention" if warnings else "available",
        "lab_version": status.get("lab_version"), "generated_at": status.get("generated_at"), "freshness_seconds": freshness_seconds,
        "records": int(status.get("records") or 0), "totals": totals, "recent_window": len(recent),
        "recent_verdicts": dict(verdicts), "recent_by_project": {key: dict(value) for key, value in projects.items()},
        "head_matches_last_record": bool(head and last_id and head == last_id),
        "record_count_matches": int(status.get("records") or 0) == len(evidence),
        "last_evidence_at": evidence[-1].get("created_at") if evidence else None, "warnings": warnings,
        "recent_events": [{"at": item.get("created_at"),
                           "project": (item.get("project") or {}).get("id") if isinstance(item.get("project"), dict) else None,
                           "verdict": item.get("verdict"),
                           "task": (item.get("task") or {}).get("id") if isinstance(item.get("task"), dict) else None,
                           "generator": (item.get("generator") or {}).get("name") if isinstance(item.get("generator"), dict) else None,
                           "kind": item.get("kind"), "novel": bool(item.get("novel")),
                           "p_accept": (item.get("prediction") or {}).get("p_accept") if isinstance(item.get("prediction"), dict) else None,
                           "cost": (item.get("generator") or {}).get("cost") if isinstance(item.get("generator"), dict) else None,
                           "reasons": [str(reason)[:180] for reason in (item.get("reasons") or [])[:2]],
                           "evidence_id": short(item.get("id"))} for item in evidence[-40:]],
    }

def github_json(repo: str, endpoint: str, token: str | None) -> dict[str, Any]:
    url = f"https://api.github.com/repos/{repo}/{endpoint.lstrip('/')}"
    headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28",
               "User-Agent": "Aether-Control-Center"}
    if token: headers["Authorization"] = f"Bearer {token}"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=12) as response:
            value = json.loads(response.read()); return value if isinstance(value, dict) else {}
    except urllib.error.HTTPError as error:
        if token and error.code in {401, 403, 404} and repo != "ecooorg/Aether_Reverse":
            return github_json(repo, endpoint, None)
        return {"_error": f"github_http_{error.code}"}
    except (OSError, ValueError, TimeoutError):
        return {"_error": "github_unavailable"}

def summarize_actions(repo: str, token: str | None) -> dict[str, Any]:
    response = github_json(repo, "actions/runs?branch=main&per_page=10", token)
    if response.get("_error"): return {"available": False, "error": response["_error"], "runs": [], "active_jobs": []}
    runs = [item for item in (response.get("workflow_runs") or [])
            if item.get("name") != "Aether diagnostics snapshot" and item.get("conclusion") != "skipped"]
    compact = [{"id": item.get("id"), "name": item.get("name"), "event": item.get("event"),
                "status": item.get("status"), "conclusion": item.get("conclusion"),
                "created_at": item.get("created_at"), "updated_at": item.get("updated_at"),
                "head_sha": short(item.get("head_sha")), "url": item.get("html_url")} for item in runs[:10]]
    active_jobs, latest = [], runs[0] if runs else {}
    if latest.get("id") and latest.get("status") in {"queued", "in_progress", "waiting", "requested"}:
        jobs = github_json(repo, f"actions/runs/{latest['id']}/jobs?per_page=100", token)
        if not jobs.get("_error"):
            active_jobs = [{"name": job.get("name"), "status": job.get("status"),
                            "conclusion": job.get("conclusion"), "started_at": job.get("started_at")}
                           for job in jobs.get("jobs", [])]
    return {"available": True, "runs": compact, "active_jobs": active_jobs}

def build_snapshot(root: Path = ROOT, lab_root: Path | None = None, private_root: Path | None = None,
                   include_actions: bool = True) -> dict[str, Any]:
    lab_root, private_root = lab_root or root / ".lab", private_root or root / ".private-data"
    trial = read_json(root / "aether" / "state" / "test_evolution_trial.json")
    try: settings = (root / "aether" / "config" / "settings.yaml").read_text(encoding="utf-8")
    except OSError: settings = ""
    genesis_rows = read_jsonl(lab_root / "data" / "evolution" / "genesis" / "generations.jsonl")
    reverse, genesis, lab = summarize_reverse(trial, settings), summarize_genesis(genesis_rows), summarize_lab(private_root)
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    actions = {}
    if include_actions:
        for name, repo in (("reverse", "ecooorg/Aether_Reverse"), ("genesis", "ecooorg/Aether_Genesis"), ("lab", "ecooorg/Aether_Lab")):
            actions[name] = summarize_actions(repo, token)
    warnings = list(reverse.get("warnings", [])) + list(genesis.get("warnings", [])) + list(lab.get("warnings", []))
    for name, result in actions.items():
        if result.get("runs") and result["runs"][0].get("conclusion") in {"failure", "timed_out", "action_required", "startup_failure"}:
            warnings.append(f"Latest {name.title()} workflow is {result['runs'][0].get('conclusion')}.")
    events = []
    last_attempt = reverse.get("last_attempt") or {}
    if last_attempt:
        run_id = last_attempt.get("run_id")
        events.append({"at": reverse.get("recorded_at"), "agent": "REVERSE", "kind": "attempt",
                       "title": f"Attempt {reverse.get('attempts')} · {last_attempt.get('status') or 'unknown'}",
                       "detail": f"Candidate {last_attempt.get('candidate_sha') or 'not generated'} · phase {reverse.get('last_completed_phase') or 'unknown'}",
                       "status": last_attempt.get("status"), "url": f"https://github.com/ecooorg/Aether_Reverse/actions/runs/{run_id}" if run_id else None})
    for item in genesis.get("recent_generations", []):
        events.append({"at": item.get("at"), "agent": "GENESIS", "kind": "generation",
                       "title": f"Generation {item.get('generation')}",
                       "detail": f"{item.get('solved')}/10 solved · {item.get('total_correct')} correct",
                       "status": "improved" if item.get("improvements") else "no_improvement", "run_id": item.get("run_id")})
    for item in lab.get("recent_events", []):
        events.append({"at": item.get("at"), "agent": "LAB", "kind": "evaluation",
                       "title": f"{item.get('project') or 'unknown'} · {item.get('task') or 'evaluation'}",
                       "detail": f"{item.get('generator') or 'unknown generator'} · {item.get('verdict') or 'unknown'}",
                       "status": item.get("verdict"), "reason": "; ".join(item.get("reasons") or [])[:240],
                       "novel": item.get("novel")})
    for name, result in actions.items():
        for run in result.get("runs", []):
            events.append({"at": run.get("created_at"), "agent": name.upper(), "kind": "workflow",
                           "title": run.get("name") or "GitHub Actions",
                           "detail": f"{run.get('status')} · {run.get('conclusion') or 'running'}",
                           "status": run.get("conclusion") or run.get("status"), "url": run.get("url")})
    events.sort(key=lambda item: str(item.get("at") or ""), reverse=True)
    sources = {"reverse_state": {"available": reverse.get("available", False), "repository": "ecooorg/Aether_Reverse"},
               "genesis_population": {"available": genesis.get("available", False), "repository": "ecooorg/Aether_Lab"},
               "lab_ledger": {"available": lab.get("available", False), "repository": "private ecooorg/Aether-data"},
               "github_actions": {"available": all(item.get("available") for item in actions.values()) if actions else False}}
    return {"schema": SCHEMA, "generated_at": datetime.now(UTC).isoformat(), "source_sha": os.environ.get("GITHUB_SHA"),
            "overall": "attention" if warnings else "healthy", "agents": {"reverse": reverse, "genesis": genesis},
            "lab": lab, "actions": actions, "sources": sources, "warnings": warnings[:30], "timeline": events[:80]}

def publish(snapshot: dict[str, Any]) -> None:
    secret = os.environ.get("AETHER_API_WEBHOOK_SECRET", "")
    if not secret: raise RuntimeError("AETHER_API_WEBHOOK_SECRET is not configured")
    origin = os.environ.get("AETHER_API_URL", DEFAULT_API).rstrip("/")
    request = urllib.request.Request(origin + "/api/diagnostics/publish",
        data=json.dumps(snapshot, separators=(",", ":")).encode("utf-8"),
        headers={"Authorization": "Bearer " + secret, "Content-Type": "application/json", "User-Agent": "Aether-Control-Center"},
        method="POST")
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            if response.status not in {200, 201, 202}: raise RuntimeError(f"diagnostics_publish_http_{response.status}")
    except urllib.error.HTTPError as error: raise RuntimeError(f"diagnostics_publish_http_{error.code}") from None

def main() -> int:
    parser = argparse.ArgumentParser(); parser.add_argument("--publish", action="store_true"); args = parser.parse_args()
    snapshot = build_snapshot()
    if args.publish:
        publish(snapshot)
        print(json.dumps({"published": True, "generated_at": snapshot["generated_at"], "overall": snapshot["overall"],
                          "reverse_attempts": snapshot["agents"]["reverse"].get("attempts"),
                          "genesis_generation": snapshot["agents"]["genesis"].get("generation"),
                          "lab_records": snapshot["lab"].get("records"), "warnings": len(snapshot["warnings"])}))
    else: print(json.dumps(snapshot, indent=2))
    return 0

if __name__ == "__main__": sys.exit(main())
