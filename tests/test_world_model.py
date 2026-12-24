from aether_genesis import world_model as wm

TASKS = {
    "easy_l0": {"kind": "solve", "output": "int", "description": "Number of items.",
                "examples": [{"input": [1, 2], "output": 2}]},
    "hard_l0": {"kind": "solve", "output": "int", "description": "Longest triple chain."},
}


def _record(task, verdict, at, kind="search"):
    return {"task": {"id": task}, "project": {"id": "aether_genesis"}, "verdict": verdict,
            "created_at": at, "generator": {"kind": kind, "name": "s"}}


def test_the_model_learns_which_attempts_pass_and_reports_what_it_has_never_seen():
    records = [_record("easy_l0", "accepted", str(i)) for i in range(10)]
    records += [_record("hard_l0", "rejected", str(i)) for i in range(10)]
    records += [_record("easy_l0", "accepted", "x", kind="reference")]
    rows = wm.labelled(records, TASKS)
    assert len(rows) == 20
    model = wm.WorldModel().fit(rows)
    easy = wm.features(records[0], TASKS)
    hard = wm.features(records[10], TASKS)
    assert model.predict(easy) > 0.7 > 0.3 > model.predict(hard)
    assert model.familiarity(easy) == 1.0
    assert model.familiarity({"word=unknown"}) == 0.0
    assert "example=output_within_length" in easy
    assert wm.brier([model.predict(easy)], [1]) < 0.1
