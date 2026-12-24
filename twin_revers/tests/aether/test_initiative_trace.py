"""Shadow trace of the live initiative: no_action, reproducibility, continuity and prediction calibration."""
from datetime import datetime, timezone

from aether.core import initiative, initiative_trace

NOW = datetime(2026, 12, 19, 12, 0, tzinfo=timezone.utc)


def _signals():
    history = [{"status": "test_validated", "workflow_run_id": str(i),
                "features": {"target": "src/analysis-source.ts", "lineage": False}} for i in range(5)]
    return initiative.evolution_target_signals(
        history, {"M-05": ["src/analysis-source.ts"], "M-04": ["src/core-util.ts"]}, NOW)


def test_a_stored_trace_reproduces_its_winner():
    signals = _signals()
    choice = initiative.choose(signals, now=NOW)
    trace = initiative_trace.decision_trace("evolution", signals, choice, NOW)
    assert trace["winner"] == choice["winner"] and initiative_trace.reproduce(trace)
    trace["winner"] = "evo:other"
    assert not initiative_trace.reproduce(trace)


def test_rows_carry_decision_streak_and_prediction(tmp_path):
    report = {"at": NOW.isoformat(), "focus": {"id": "lab:a", "score": 0.6}}
    first = initiative_trace.history_row(report, None)
    initiative_trace.append_history(first, tmp_path)
    second = initiative_trace.history_row(report, initiative_trace.last_row(tmp_path))
    assert (first["streak"], second["streak"], second["previous"]) == (1, 2, "lab:a")
    assert second["decision"] == "act" and second["prediction"] == {"p": 0.6, "outcome": None}
    weak = initiative_trace.history_row({"at": NOW.isoformat(), "focus": {"id": "lab:b", "score": 0.1}}, second)
    none = initiative_trace.history_row({"at": NOW.isoformat(), "focus": None}, weak)
    assert weak["decision"] == none["decision"] == "no_action" and weak["streak"] == 1 and none["prediction"] is None
    assert initiative_trace.no_action_share([first, second, weak, none]) == 0.5
    assert initiative_trace.no_action_share([]) is None


def test_brier_scores_only_resolved_predictions():
    rows = [{"focus": "lab:a", "prediction": {"p": 0.8, "outcome": None}},
            {"focus": "lab:a", "prediction": {"p": 0.2, "outcome": None}}]
    assert initiative_trace.brier(rows) is None
    assert initiative_trace.resolve(rows, "lab:a", True) == 2
    assert round(initiative_trace.brier(rows), 4) == round(((0.2) ** 2 + (0.8) ** 2) / 2, 4)


def test_snapshot_choices_are_unchanged_by_the_trace():
    signals = _signals()
    plain = initiative.choose(signals, now=NOW)
    traced = initiative._traced("evolution", signals, NOW)
    assert {k: v for k, v in traced.items() if k != "trace_sha256"} == plain and traced["trace_sha256"]


def _lab_signal(name):
    return {"id": "lab:" + name, "novelty": 1.0, "information_gain": 1.0}


def _row(focus, at, outcome=None):
    return {"at": at, "focus": focus, "prediction": {"p": 0.8, "outcome": outcome}}


def test_a_repeated_focus_without_an_outcome_fades_and_an_outcome_lifts_it():
    rows = [_row("lab:a", "2026-12-19T12:00:00+00:00") for _ in range(4)]
    faded, untouched = initiative.satiate([_lab_signal("a"), _lab_signal("b")], rows)
    assert faded["novelty"] == faded["information_gain"] == 0.25 and untouched["novelty"] == 1.0
    assert initiative.satiate([_lab_signal("a")], rows * 10)[0]["novelty"] == initiative.SATIATION_FLOOR
    for row in rows:
        row["prediction"]["outcome"] = False
    assert initiative.satiate([_lab_signal("a")], rows)[0]["novelty"] == 1.0


def test_predictions_take_the_first_verdict_judged_after_them():
    rows = [_row("lab:a", "2026-12-19T12:00:00+00:00"), _row("lab:a", "2026-12-19T14:00:00+00:00"),
            _row("lab:b", "2026-12-19T12:00:00+00:00")]
    records = [
        {"task": {"id": "a"}, "verdict": "accepted", "novel": True, "created_at": "2026-12-19T13:00:00Z"},
        {"task": {"id": "a"}, "verdict": "accepted", "novel": False, "created_at": "2026-12-19T15:00:00Z"},
        {"task": {"id": "b"}, "verdict": "accepted", "novel": True, "created_at": "2026-12-19T11:00:00Z"},
    ]
    assert initiative_trace.resolve_from_records(rows, records) == 2
    assert [row["prediction"]["outcome"] for row in rows] == [True, False, None]


def test_a_paused_lane_cannot_be_the_focus(monkeypatch):
    monkeypatch.setattr(initiative, "ensure_owner_goals", lambda: [])
    monkeypatch.setattr(initiative, "test_lane_enabled", lambda: False)
    report = initiative.snapshot(fetch=lambda name: None, now=NOW)
    assert report["focus"] is None
