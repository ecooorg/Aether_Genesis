"""A2 autonomy rules (owner decisions 2026-12-18): event-driven activation, full-verification promotion, pace."""
from datetime import datetime, timedelta, timezone

from aether.core import autonomy


def test_activation_needs_elg6_and_a_green_drill_and_no_date():
    passed = {"shadow_a1": {"elg6": {"passed": True}}}
    assert autonomy.activation_ready(passed, True) is True
    assert autonomy.activation_ready(passed, False) is False
    assert autonomy.activation_ready({"shadow_a1": {"elg6": {"passed": False}}}, True) is False
    assert autonomy.activation_ready({}, True) is False


def test_maybe_activate_records_a2_once_and_reports(tmp_path, monkeypatch):
    sent = []
    monkeypatch.setattr(autonomy, "notify", lambda title, body, repo=None: sent.append(title) or {"sent": True})
    path = tmp_path / "autonomy.json"
    trial = {"shadow_a1": {"elg6": {"passed": True}}}
    assert autonomy.maybe_activate({"shadow_a1": {"elg6": {"passed": False}}}, path, drill=True)["changed"] is False
    assert autonomy.maybe_activate(trial, path, drill=True) == {"level": "A2", "changed": True}
    assert autonomy.maybe_activate(trial, path, drill=True) == {"level": "A2", "changed": False}
    assert sent == ["Aether autonomy A2 is now active"]
    assert autonomy.load(path)["level"] == "A2"


def test_pace_budget_counts_the_last_seven_days_only():
    now = datetime(2026, 12, 20, tzinfo=timezone.utc)
    data = {"published": [{"at": (now - timedelta(days=1)).isoformat(), "outcome": "kept"},
                          {"at": (now - timedelta(days=8)).isoformat(), "outcome": "kept"},
                          {"at": (now - timedelta(hours=1)).isoformat(), "outcome": "push_failed"}]}
    assert autonomy.budget_left(data, now) == 1
    data["published"].append({"at": now.isoformat(), "outcome": "rolled_back"})
    assert autonomy.budget_left(data, now) == 0


def test_only_fully_verified_candidates_are_eligible():
    good = {"status": "test_validated", "commit": "a" * 40, "details": {
        "shadow_publication": {"publication_gate_passed": True}, "remote_checks": {"ok": True}}}
    assert autonomy.eligible(good) is True
    for broken in ({**good, "status": "test_rolled_back"},
                   {**good, "details": {**good["details"], "remote_checks": {"ok": False}}},
                   {**good, "details": {**good["details"], "shadow_publication": {"publication_gate_passed": False}}},
                   {**good, "commit": None}, None):
        assert autonomy.eligible(broken) is False


def test_a1_never_publishes(tmp_path):
    assert autonomy.maybe_publish({"status": "test_validated"}, {}, path=tmp_path / "none.json") == {
        "published": False, "reason": "level_A1"}


def test_a_failed_activation_report_is_retried(tmp_path, monkeypatch):
    path = tmp_path / "autonomy.json"
    autonomy.save({"level": "A2", "activated_at": "x", "notification": {"sent": False}}, path)
    monkeypatch.setattr(autonomy, "notify", lambda title, body, repo=None: {"sent": True})
    assert autonomy.maybe_activate({}, path, drill=False) == {"level": "A2", "changed": False}
    assert autonomy.load(path)["notification"] == {"sent": True}


def test_owner_settings_open_the_pace_and_the_measured_effect_gate():
    settings = {"security": {"a2_pace_per_week": 168, "a2_require_measured_effect": False}}
    assert autonomy.pace_limit(settings) == 168 and autonomy.pace_limit({}) == autonomy.PACE_PER_WEEK
    assert autonomy.requires_effect(settings) is False and autonomy.requires_effect({}) is True
    now = datetime(2026, 12, 21, tzinfo=timezone.utc)
    data = {"published": [{"at": now.isoformat(), "outcome": "kept"}] * 5}
    assert autonomy.budget_left(data, now) == 0
    assert autonomy.budget_left(data, now, limit=168) == 163
    unmeasured = {"status": "test_validated", "commit": "a" * 40, "details": {
        "shadow_publication": {"publication_gate_passed": False}, "remote_checks": {"ok": True}}}
    assert autonomy.eligible(unmeasured) is False
    assert autonomy.eligible(unmeasured, require_effect=False) is True
    failed = {**unmeasured, "details": {**unmeasured["details"], "remote_checks": {"ok": False}}}
    assert autonomy.eligible(failed, require_effect=False) is False


def test_size_limit_pauses_publication(tmp_path, monkeypatch):
    from aether.core import size_limits

    (tmp_path / "state.json").write_text('{"level": "A2"}')
    monkeypatch.setattr(size_limits, "status", lambda *a, **k: {"ok": False, "reasons": ["main 20.1 MB > 20 MB"]})
    out = autonomy.maybe_publish({"status": "test_validated"}, {}, path=tmp_path / "state.json")
    assert out["reason"] == "size_limit_paused"


def test_size_status_reports_source_payload(tmp_path):
    import subprocess

    from aether.core import size_limits

    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    (tmp_path / "src").mkdir()
    (tmp_path / "src/a.ts").write_bytes(b"x" * 1024 * 1024)
    (tmp_path / "twin_genesis").mkdir()
    (tmp_path / "twin_genesis/candidate.py").write_bytes(b"x" * 2 * 1024 * 1024)
    subprocess.run(["git", "-C", str(tmp_path), "add", "-A"], check=True)
    state = size_limits.status(tmp_path, token="")
    assert state["ok"] is True
    assert state["main_mb"] == 1.0
    assert state["twin_mb"] == 2.0
    assert state["combined_mb"] == 3.0
    assert state["data_tree_mb"] is None
