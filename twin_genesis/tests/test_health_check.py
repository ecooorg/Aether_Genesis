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
