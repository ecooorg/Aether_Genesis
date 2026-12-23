"""4.105 live initiative: motivation@1 and owner goals choose the lab task and the evolution pair."""
from datetime import datetime, timezone

from aether.core import initiative

NOW = datetime(2026, 12, 18, 12, 0, tzinfo=timezone.utc)


def _row(target, lineage=False, status="test_validated", run="1"):
    return {"status": status, "workflow_run_id": run, "features": {"target": target, "lineage": lineage}}


def test_an_untried_target_beats_one_tried_many_times_without_an_accepted_change():
    history = [_row("src/analysis-source.ts", run=str(i)) for i in range(30)]
    pairs = {"M-05": ["src/analysis-source.ts"], "M-04": ["src/core-util.ts"]}
    report = initiative.choose(initiative.evolution_target_signals(history, pairs, NOW), now=NOW)
    assert report["winner"] == "evo:M-04:src/core-util.ts"
    assert report["mode"] == "live" and report["selection"] == "motivation@1" and report["eligible"] == 2


def test_an_accepted_lineage_change_keeps_a_target_attractive_while_it_still_pays():
    history = [_row("src/analysis-source.ts", lineage=(i % 2 == 0), run=str(i)) for i in range(6)]
    signal = initiative.evolution_target_signals(history, {"M-05": ["src/analysis-source.ts"]}, NOW)[0]
    assert signal["prediction_error"] == 0.5 and signal["evidence_class"] == "E2"
    assert len(signal["evidence_ids"]) == 6


def test_lab_signals_reward_the_knowledge_gap_and_carry_lab_evidence():
    tasks = {"a": {"kind": "solve", "digest": "d1"}, "b": {"kind": "speed", "digest": "d2"}}
    records = [{"id": f"r{i}", "project": {"id": "aether_reverse"}, "task": {"id": "a"}, "verdict": "accepted",
                "novel": True, "created_at": "2026-12-18T11:00:00Z", "prediction": {"p_accept": 0.9}} for i in range(4)]
    signals = {s["id"]: s for s in initiative.lab_task_signals(tasks, records, "aether_reverse", NOW)}
    assert signals["lab:a"]["evidence_class"] == "E3" and signals["lab:b"]["evidence_class"] == "E1"
    assert signals["lab:b"]["knowledge_gap"] > signals["lab:a"]["knowledge_gap"]
    assert initiative.choose(list(signals.values()), now=NOW)["winner"] == "lab:b"


def test_invalid_or_stale_signals_never_win():
    stale = initiative.lab_task_signals({"a": {"kind": "solve"}}, [
        {"id": "r", "project": {"id": "aether_reverse"}, "task": {"id": "a"}, "verdict": "rejected", "novel": False,
         "created_at": "2026-11-01T00:00:00Z"}], "aether_reverse", NOW)
    report = initiative.choose(stale, now=NOW)
    assert report["winner"] is None and "expired_evidence" in report["rejected_reasons"]


def test_owner_goals_count_fully_even_without_a_readable_goal_store():
    assert initiative.goal_relevance("owner-lab-novelty", goals=[]) == 1.0
    assert initiative.goal_relevance("unknown-goal", goals=[]) == 0.5
    goals = [{"id": "owner-lab-novelty", "kind": "owner", "status": "active", "expected_value": 0.7,
              "uncertainty": 0.5, "budget_seconds": 3600}]
    assert initiative.goal_relevance("owner-lab-novelty", goals=goals) == 1.0


def test_the_pulse_snapshot_names_one_focus_and_survives_a_missing_lab(monkeypatch):
    monkeypatch.setattr(initiative, "ensure_owner_goals", lambda: ["owner-evolution-lineage", "owner-lab-novelty"])
    report = initiative.snapshot(fetch=lambda name: None, now=NOW)
    assert report["lab"]["winner"] is None and report["goals"]
    assert report["focus"] is None or report["focus"]["id"].startswith("evo:")

def test_private_lab_fetch_requires_mounted_store_and_rejects_path_escape(tmp_path, monkeypatch):
    monkeypatch.delenv("AETHER_LAB_LEDGER_DIR", raising=False)
    assert initiative._fetch_lab("tasks.json") is None

    (tmp_path / "tasks.json").write_bytes(b'{"tasks": {}}')
    monkeypatch.setenv("AETHER_LAB_LEDGER_DIR", str(tmp_path))
    assert initiative._fetch_lab("tasks.json") == b'{"tasks": {}}'
    assert initiative._fetch_lab("../outside.json") is None

def test_private_lab_initiative_fetch_fails_closed_on_permission_error(tmp_path, monkeypatch):
    from pathlib import Path

    (tmp_path / "tasks.json").write_bytes(b"{}")
    monkeypatch.setenv("AETHER_LAB_LEDGER_DIR", str(tmp_path))
    original = Path.read_bytes

    def denied(path):
        if path.name == "tasks.json":
            raise PermissionError("denied")
        return original(path)

    monkeypatch.setattr(Path, "read_bytes", denied)
    assert initiative._fetch_lab("tasks.json") is None


def test_private_lab_initiative_has_no_public_ledger_url_fallback():
    from pathlib import Path

    source = (Path(__file__).resolve().parents[2] / "aether" / "core" / "initiative.py").read_text(encoding="utf-8")
    assert "raw.githubusercontent.com/ecooorg/Aether_Lab" not in source


def test_private_lab_initiative_fetch_rejects_symlink_escape(tmp_path, monkeypatch):
    store = tmp_path / "private-store"
    store.mkdir()
    outside = tmp_path / "outside.json"
    outside.write_bytes(b"private")
    (store / "escape.json").symlink_to(outside)
    monkeypatch.setenv("AETHER_LAB_LEDGER_DIR", str(store))
    assert initiative._fetch_lab("escape.json") is None
