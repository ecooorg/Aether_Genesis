"""Live initiative (owner decision 2026-12-18): motivation@1 scores and owner goals choose what Aether works on.

Until 4.105 the motivation contract (G5-10, ``motivation.py``) and the goal records (G5-12, ``goals.py``) existed only
in shadow; nothing called them. Here they get authority over two bounded choices, both already behind every gate:

* which Aether_Lab task Reverse attempts next (``scripts/lab_submit.py``), and
* which admitted (metric, target) pair the controlled test lane attacks next (``experiment.propose_hypothesis``).

Each candidate becomes a ``MotivationSignal`` built only from measured records (lab verdicts of the independent
evaluator, the attempt archive and lineage acceptances). ``assess_motivation`` validates and scores it; the highest
eligible score wins. Goal relevance comes from the owner goals below, stored as G5-12 ``owner`` goal records. No
choice made here can loosen a gate, touch ``main`` or execute anything by itself.
"""
from __future__ import annotations

import math
from datetime import datetime, timezone
from typing import Any

from aether.core.attention import rank_motivation_candidates
from aether.core.goals import Goal
from aether.core.motivation import assess_motivation

MODE = "live"
SELECTION = "motivation@1"
OWNER_AUTHORIZATION = "owner chat 2026-12-18: motivation and goals drive the live loop"
OWNER_GOALS = (
    Goal(id="owner-evolution-lineage", kind="owner",
         title="Grow the evolution lineage with measured Reverse improvements",
         rationale="Self-improvement must accumulate: each accepted candidate becomes the next baseline.",
         expected_value=0.8, uncertainty=0.5, budget_seconds=3600,
         stop_condition="attempt ceiling reached or owner stops the test lane",
         safe_method="isolated test lane only; all sandbox, E4 and remote gates; main untouched (D-6)"),
    Goal(id="owner-lab-novelty", kind="owner",
         title="Find new accepted solutions to the shared Aether_Lab tasks",
         rationale="The lab measures progress independently of Reverse's own judgement.",
         expected_value=0.7, uncertainty=0.5, budget_seconds=3600,
         stop_condition="every offered task saturated for Reverse",
         safe_method="submissions only; the lab executes candidates in its own sandbox"),
)
GOAL_IDS = {goal.id for goal in OWNER_GOALS}


def ensure_owner_goals() -> list[str]:
    """Create the owner goal records once (owner-authorized above); returns the ids that exist. Never raises."""
    present = []
    try:
        from aether.core.goals import create_goal, get_goal

        for goal in OWNER_GOALS:
            if get_goal(goal.id) is None:
                create_goal(goal, owner_authorized=True)
            present.append(goal.id)
    except Exception:
        return present
    return present


def goal_relevance(goal_id: str, goals: list[dict[str, Any]] | None = None) -> float:
    """1.0 for an active owner goal, 0.8 for an active system goal, 0.5 when no stored record could be read."""
    try:
        from aether.core.goals import list_goals, rank_goals

        ranked = rank_goals(goals if goals is not None else list_goals())
    except Exception:
        ranked = []
    for goal in ranked:
        if goal.get("id") == goal_id and goal.get("status") in {"active", "accepted"}:
            return {"owner": 1.0, "system": 0.8, "development": 0.6, "research": 0.4}.get(goal.get("kind"), 0.5)
    # no readable goal store (for example a fresh checkout): the owner goals above are authorized in code
    return 1.0 if goal_id in GOAL_IDS and not ranked else 0.5


def _clip(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def _iso(text: Any, fallback: datetime) -> str:
    return text if isinstance(text, str) and text else fallback.isoformat()


def lab_task_signals(tasks: dict[str, Any], records: list[dict[str, Any]], project: str, now: datetime,
                     relevance: float = 1.0) -> list[dict[str, Any]]:
    """One MotivationSignal payload per offered lab task, from the lab's judged records for ``project``."""
    signals = []
    for task_id in sorted(tasks):
        own = [r for r in records if r.get("project", {}).get("id") == project and r.get("task", {}).get("id") == task_id
               and r.get("verdict") in ("accepted", "rejected", "failed")]
        n = len(own)
        novel = sum(1 for r in own if r.get("novel"))
        p_novel = (novel + 0.5) / (n + 1.0)
        errors = [abs(float(r["prediction"]["p_accept"]) - (1.0 if r.get("verdict") == "accepted" else 0.0))
                  for r in own if isinstance(r.get("prediction"), dict)
                  and isinstance(r["prediction"].get("p_accept"), (int, float))]
        tokens = [float(r.get("generator", {}).get("cost", {}).get("tokens") or 0) for r in own[-10:]]
        ids = [str(r["id"]) for r in own[-10:] if r.get("id")]
        kind = str(tasks[task_id].get("kind", "speed"))
        signals.append({
            "id": "lab:" + task_id, "source": "aether_lab_ledger", "provenance": "measured",
            "evidence_class": "E3" if ids else "E1",
            "evidence_ids": ids or ["lab-task:" + str(tasks[task_id].get("digest") or task_id)],
            "observed_at": _iso(own[-1].get("created_at") if own else None, now),
            "knowledge_gap": _clip(1.0 / (1.0 + novel)),
            "information_gain": _clip(4.0 * p_novel * (1.0 - p_novel)),
            "prediction_error": _clip(sum(errors) / len(errors)) if errors else 0.5,
            "novelty": _clip(1.0 / math.sqrt(1.0 + n)),
            "goal_relevance": _clip(relevance * (1.0 if kind == "solve" else 0.8)),
            "actionability": 1.0,
            "evidence_quality": _clip(0.3 + n / 20.0),
            "resource_cost": _clip((sum(tokens) / len(tokens)) / 20000.0) if tokens else 0.2,
            "risk": 0.0,
        })
    return signals


def evolution_target_signals(history: list[dict[str, Any]], pairs: dict[str, list[str]], now: datetime,
                             relevance: float = 1.0) -> list[dict[str, Any]]:
    """One MotivationSignal payload per admitted (metric, target) pair, from the attempt archive and the lineage."""
    signals = []
    for metric_id, targets in sorted((pairs or {}).items()):
        for target in sorted(targets):
            rows = [item for item in history or [] if isinstance(item, dict)
                    and isinstance(item.get("features"), dict) and item["features"].get("target") == target]
            n = len(rows)
            accepted = sum(1 for item in rows if item["features"].get("lineage"))
            validated = sum(1 for item in rows if item.get("status") == "test_validated")
            p_accept = (accepted + 0.5) / (n + 1.0)
            runs = [str(item.get("workflow_run_id")) for item in rows[-10:] if item.get("workflow_run_id")]
            signals.append({
                "id": f"evo:{metric_id}:{target}", "source": "test_evolution_archive", "provenance": "measured",
                "evidence_class": "E2" if runs else "E1",
                "evidence_ids": ["attempt-run:" + run for run in dict.fromkeys(runs)] or ["evolution-target:" + target],
                "observed_at": now.isoformat(),
                "knowledge_gap": _clip(1.0 / (1.0 + accepted)),
                "information_gain": _clip(4.0 * p_accept * (1.0 - p_accept)),
                "prediction_error": _clip((validated - accepted) / validated) if validated else 0.5,
                "novelty": _clip(1.0 / math.sqrt(1.0 + n)),
                "goal_relevance": _clip(relevance),
                "actionability": 1.0,
                "evidence_quality": _clip(0.6 + 0.4 * min(1.0, n / 10.0)),
                "resource_cost": 0.3,
                "risk": 0.2 if target == "src/core-util.ts" else 0.1,
            })
    return signals


def satiate(signals: list[dict[str, Any]], rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Fade a focus that keeps being chosen while nothing is learned about it.

    Every history row of a focus whose prediction is still open counts as one repeat; two pulses (about one submit
    slot) halve its novelty and information gain, down to 0.05. A judged outcome resolves the rows and lifts it.
    """
    waiting: dict[str, int] = {}
    for row in rows or []:
        prediction = row.get("prediction")
        if isinstance(prediction, dict) and prediction.get("outcome") is None and row.get("focus"):
            waiting[row["focus"]] = waiting.get(row["focus"], 0) + 1
    faded = []
    for signal in signals:
        factor = max(SATIATION_FLOOR, 0.5 ** (waiting.get(signal["id"], 0) // 2))
        faded.append({**signal, "novelty": signal["novelty"] * factor,
                      "information_gain": signal["information_gain"] * factor})
    return faded


def history_rows() -> list[dict[str, Any]]:
    """The stored initiative history; empty when it cannot be read."""
    try:
        from aether.core import initiative_trace

        return initiative_trace.read_history(_state_dir())
    except Exception:
        return []


def test_lane_enabled() -> bool:
    """Whether the owner lets the test lane act on an evolution focus; unreadable settings mean no."""
    try:
        from aether.config_loader import load_settings

        return load_settings()["security"].get("test_evolution_enabled") is True
    except Exception:
        return False


def _state_dir():
    from pathlib import Path

    return Path(__file__).resolve().parents[2] / "aether" / "state"


def choose(signals: list[dict[str, Any]], now: datetime | None = None) -> dict[str, Any]:
    """Assess every signal and return the winner (``id`` or None) with the ranked eligible candidates."""
    now = now or datetime.now(timezone.utc)
    assessed = [assess_motivation(signal, now=now) for signal in signals]
    ranked = rank_motivation_candidates(assessed, capacity=max(1, len(assessed)))
    rejected = sorted({item.get("reason") for item in assessed if item.get("status") != "eligible"} - {None})
    top = ranked[0] if ranked else None
    return {"mode": MODE, "selection": SELECTION, "winner": top["id"] if top else None,
            "score": top["score"] if top else None, "components": top["components"] if top else None,
            "ranked": [{"id": item["id"], "score": item["score"]} for item in ranked[:5]],
            "candidates": len(signals), "eligible": len(ranked), "rejected_reasons": rejected}


STATE_NAME = "initiative.json"
SATIATION_FLOOR = 0.05


def _fetch_lab(name: str) -> bytes | None:
    """Read Lab evidence from the private store mounted by the calling workflow; fail closed otherwise."""
    import os
    from pathlib import Path

    root = os.environ.get("AETHER_LAB_LEDGER_DIR", "").strip()
    if not root:
        return None
    try:
        base = Path(root).resolve()
        candidate = (base / name).resolve()
        # Resolve symlinks before containment validation so a ledger link cannot escape the private mount.
        candidate.relative_to(base)
        return candidate.read_bytes() if candidate.is_file() else None
    except (OSError, RuntimeError, ValueError, TypeError):
        return None


def _known_targets() -> dict[str, list[str]]:
    """Sandbox-measurable (metric, target) pairs that exist in the repository (E4_METRIC_SCOPE)."""
    from pathlib import Path

    from aether.core.experiment import E4_METRIC_SCOPE

    root = Path(__file__).resolve().parents[2]
    files = sorted(str(path.relative_to(root)) for path in (root / "src").glob("*.ts"))
    pairs = {metric: [f for f in files if f.startswith(prefixes)] for metric, prefixes in E4_METRIC_SCOPE.items()}
    return {metric: targets for metric, targets in pairs.items() if targets}


def _traced(scope: str, signals: list[dict[str, Any]], now: datetime) -> dict[str, Any]:
    """``choose`` plus the shadow trace hash (initiative_trace.py); the choice itself is unchanged."""
    choice = choose(signals, now=now)
    try:
        from aether.core import initiative_trace

        trace = initiative_trace.decision_trace(scope, signals, choice, now)
        choice["trace_sha256"] = trace["signals_sha256"]
        _TRACES[scope] = trace
    except Exception:  # shadow only: never break the live choice
        pass
    return choice


_TRACES: dict[str, dict[str, Any]] = {}


_JUDGED: list[dict[str, Any]] = []
_ASKED: dict[str, Any] = {}


def _question_report(records: list[dict[str, Any]], tasks: dict[str, Any]) -> dict[str, Any]:
    """The owner-readable view of Reverse's own questions; a failure here never affects the choice."""
    try:
        from aether.core import questions

        return questions.report(records, tasks)
    except Exception:
        return {}


def snapshot(fetch=_fetch_lab, now: datetime | None = None) -> dict[str, Any]:
    """Pulse-time view: the owner goals, the current evolution focus and the current lab focus. Never raises."""
    import json

    now = now or datetime.now(timezone.utc)
    report: dict[str, Any] = {"at": now.isoformat(), "mode": MODE, "selection": SELECTION,
                              "authorization": OWNER_AUTHORIZATION, "goals": ensure_owner_goals()}
    _JUDGED.clear()
    _ASKED.clear()
    rows = history_rows()
    try:
        from aether.core.outcome_predictor import load_history

        evolution_signals = evolution_target_signals(
            load_history(), _known_targets(), now, relevance=goal_relevance("owner-evolution-lineage"))
        report["evolution"] = _traced("evolution", satiate(evolution_signals, rows), now)
        report["evolution"]["actionable"] = test_lane_enabled()
    except Exception as exc:
        report["evolution"] = {"winner": None, "reason": type(exc).__name__}
    try:
        tasks_raw, ledger_raw = fetch("tasks.json"), fetch("evidence.jsonl")
        if tasks_raw is None or ledger_raw is None:
            raise LookupError("lab ledger unavailable")
        tasks = json.loads(tasks_raw)["tasks"]
        records = [json.loads(line) for line in ledger_raw.decode().splitlines() if line.strip()]
        _JUDGED.extend(r for r in records if r.get("project", {}).get("id") == "aether_reverse")
        _ASKED.update(_question_report(records, tasks))
        report["lab"] = _traced("lab", satiate(lab_task_signals(
            tasks, records, "aether_reverse", now, relevance=goal_relevance("owner-lab-novelty")), rows), now)
    except Exception as exc:
        report["lab"] = {"winner": None, "reason": type(exc).__name__}
    focus = max((item for item in (report.get("evolution"), report.get("lab")) if item and item.get("winner") and item.get("actionable", True)),
                key=lambda item: item["score"], default=None)
    report["focus"] = {"id": focus["winner"], "score": focus["score"],
                       "components": focus["components"]} if focus else None
    return report


def write_snapshot(report: dict[str, Any]) -> None:
    import json
    from pathlib import Path

    path = Path(__file__).resolve().parents[2] / "aether" / "state" / STATE_NAME
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    if _ASKED:
        path.with_name("questions.json").write_text(
            json.dumps(_ASKED, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    try:  # shadow trace (owner decision 2026-12-19): last full traces plus one compact history row per pulse
        from aether.core import initiative_trace

        path.with_name("initiative_trace.json").write_text(
            json.dumps(_TRACES, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
        rows = initiative_trace.read_history(path.parent)
        if initiative_trace.resolve_from_records(rows, _JUDGED):
            initiative_trace.write_history(rows, path.parent)
        initiative_trace.append_history(
            initiative_trace.history_row(report, rows[-1] if rows else None), path.parent)
    except Exception:
        pass
