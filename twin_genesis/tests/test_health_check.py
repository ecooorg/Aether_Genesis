from scripts import health_check as hc


def test_a_parse_failure_run_does_not_stay_red_after_its_workflow_succeeded() -> None:
    runs = [
        {
            "id": 1,
            "name": ".github/workflows/x.yml",
            "workflow_id": 7,
            "conclusion": "failure",
            "created_at": "2026-12-18T17:00:00Z",
        },
        {
            "id": 2,
            "name": "X Suite",
            "workflow_id": 7,
            "conclusion": "success",
            "created_at": "2026-12-18T18:00:00Z",
        },
    ]
    result = hc.evaluate_red(runs, set())
    assert [item["name"] for item in result] == ["red: X Suite"]
    assert all(item["ok"] for item in result)


def test_renamed_numbered_and_deleted_workflows_do_not_stay_red(monkeypatch) -> None:
    now = hc.datetime(2026, 12, 24, 12, tzinfo=hc.timezone.utc)
    rows = [
        ("Graph Update #1", 7, "failure", "10"),
        ("Graph Update #2", 7, "success", "11"),
        ("Deleted", 8, "failure", "09"),
        ("CI", 9, "failure", "11"),
    ]
    runs = [
        {
            "id": i,
            "name": n,
            "workflow_id": w,
            "conclusion": c,
            "created_at": f"2026-12-24T{h}:00:00Z",
            "event": "push",
        }
        for i, (n, w, c, h) in enumerate(rows)
    ]
    monkeypatch.setattr(hc, "read_runs", lambda *args: runs)
    monkeypatch.setattr(hc, "current_workflows", lambda repo: {7, 9})
    monkeypatch.setattr(hc, "sync_issue", lambda *args: "none")
    checks, _ = hc.run({"repo": "o/r", "owner_mention": "o"}, now, [], True)
    assert [c["name"] for c in checks if not c["ok"]] == ["red: CI"]
