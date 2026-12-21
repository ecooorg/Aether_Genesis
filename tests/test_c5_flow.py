"""C5.0 stable-flow sampler: pure statistics only (no network)."""

import importlib.util
from datetime import UTC, datetime, timedelta
from pathlib import Path

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "c5_flow.py").exists())
SPEC = importlib.util.spec_from_file_location("c5_flow", ROOT / "scripts" / "c5_flow.py")
assert SPEC and SPEC.loader
c5 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(c5)

START = datetime(2026, 12, 14, 18, 0, tzinfo=UTC)


def run(minutes, conclusion="success", event="schedule", status="completed", number=None):
    created = START + timedelta(minutes=minutes)
    return {
        "id": number or minutes + 1,
        "created_at": c5.iso(created),
        "run_started_at": c5.iso(created),
        "event": event,
        "updated_at": c5.iso(created + timedelta(minutes=5)),
        "status": status,
        "conclusion": conclusion,
    }


def test_flow_statistics_count_hours_gaps_and_waste():
    runs = [
        run(5),
        run(70, "failure"),
        run(130),
        run(131, "cancelled"),
        run(-30),
    ]  # the last one is before the window
    result = c5.summarize_runs(runs, START, START + timedelta(hours=4))
    assert (result["runs"], result["completed"], result["success"], result["wasted"]) == (
        4,
        4,
        2,
        2,
    )
    assert result["wasted_share"] == 0.5
    assert (result["hours_elapsed"], result["hours_with_success"], result["flow_stability"]) == (
        4,
        2,
        0.5,
    )
    assert (
        result["longest_gap_minutes"] == 109.0
    )  # from the run at minute 131 to the end at minute 240
    assert result["median_duration_seconds"] == 300.0 and result["events"] == {"schedule": 4}


def test_an_empty_window_is_not_a_division_error():
    result = c5.summarize_runs([], START, START + timedelta(minutes=10))
    assert (
        result["runs"] == 0 and result["wasted_share"] is None and result["flow_stability"] == 0.0
    )
    assert result["longest_gap_minutes"] == 10.0


def test_replays_of_one_candidate_count_once():
    items = [
        {"run_id": 1, "digest": "a" * 64, "accepted": True},
        {"run_id": 2, "digest": "a" * 64, "accepted": True},
        {"run_id": 3, "digest": "b" * 64, "accepted": True},
        {"run_id": 3, "digest": "c" * 64, "accepted": False},
    ]
    flow = c5.distinct_flow(items)
    assert (flow["attempts"], flow["accepted"], flow["accepted_distinct"]) == (4, 3, 2)
    assert flow["replay_share"] == 0.3333 and flow["distinct_digests"] == ["a" * 16, "b" * 16]
    assert c5.distinct_flow([])["replay_share"] is None


def test_both_repositories_are_configured_with_the_same_lane_keys():
    assert set(c5.LANES) == {"ecooorg/Aether_Genesis", "ecooorg/Aether_Reverse"}
    assert all(set(lane) == {"attempt", "proposal", "adapter"} for lane in c5.LANES.values())


def test_a_run_whose_work_jobs_were_all_skipped_is_not_flow():
    start = c5.parse_time("2026-12-14T00:00:00Z")
    now = c5.parse_time("2026-12-14T03:00:00Z")
    base = {"status": "completed", "conclusion": "success", "event": "workflow_dispatch"}
    route = {"name": "route", "conclusion": "success"}
    runs = [
        {
            **base,
            "id": 1,
            "created_at": "2026-12-14T00:10:00Z",
            "_jobs": [route, {"name": "work", "conclusion": "skipped"}],
        },
        {
            **base,
            "id": 2,
            "created_at": "2026-12-14T01:10:00Z",
            "_jobs": [route, {"name": "work", "conclusion": "success"}],
        },
        {**base, "id": 3, "created_at": "2026-12-14T02:10:00Z"},
    ]
    summary = c5.summarize_runs(runs, start, now)
    assert summary["success"] == 2 and summary["wasted"] == 1 and summary["hours_with_success"] == 2
    only_router = {"conclusion": "success", "_jobs": [{"name": "route", "conclusion": "success"}]}
    assert c5.effective_conclusion(only_router) == "success"
