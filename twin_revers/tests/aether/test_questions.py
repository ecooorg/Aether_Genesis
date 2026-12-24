"""Questions raised from surprising Lab verdicts, their probes and the random control."""
import random

from aether.core import questions
from scripts import lab_submit

TASKS = {name: {"kind": "solve", "methods": []} for name in ("sum_l0", "sum_l1", "sum_l2", "other")}


def _record(task, verdict, forecast, at, **selection):
    return {"id": f"{task}@{at}", "project": {"id": "aether_reverse"}, "task": {"id": task}, "verdict": verdict,
            "novel": verdict == "accepted", "created_at": at, "prediction": {"p_accept": forecast},
            "generator": {"selection": selection}, "candidate": {"sha256": at}, "reasons": []}


def test_only_a_surprising_verdict_raises_a_question():
    records = [_record("sum_l0", "accepted", 0.9, "1"), _record("other", "rejected", 0.5, "2")]
    assert questions.questions(records, TASKS) == []
    asked = questions.questions(records + [_record("sum_l0", "rejected", 0.85, "3")], TASKS)
    assert [(q["family"], q["expected"], q["status"]) for q in asked] == [("sum", False, "open")]


def test_the_probe_is_an_untried_sibling_and_its_verdict_answers_the_question():
    records = [_record("sum_l1", "accepted", 0.9, "1"), _record("sum_l0", "rejected", 0.85, "2")]
    question = questions.questions(records, TASKS)[0]
    assert questions.probe_task(question, TASKS, records) == "sum_l2"
    records.append(_record("sum_l2", "rejected", 0.8, "3", question=question["id"], arm="question"))
    records.append(_record("other", "accepted", 0.8, "4", arm="control"))
    result = questions.report(records, TASKS)
    assert result["answered"][0]["status"] == "repeated" and result["open_total"] == 0
    assert result["arms"] == {"question": {"judged": 1, "surprising": 1}, "control": {"judged": 1, "surprising": 0}}


def test_the_submitter_plans_one_probe_and_one_control():
    records = [_record("sum_l0", "rejected", 0.85, "2026-12-20T00:00:00Z")]
    planned = lab_submit.inquiry(TASKS, records, random.Random(1))
    assert [choice["arm"] for _, choice in planned] == ["question", "control"]
    assert planned[0][0] == "sum_l1" and planned[1][0] != "sum_l1" and planned[0][1]["question"]
    assert "question" not in planned[1][1]
    assert lab_submit.inquiry(TASKS, [], random.Random(1)) == []
