"""4.108: one publication decision for the shadow and live lanes, and the ELG-6 shadow tally."""
from aether.core import shadow_a1
from aether.core.publication_gate import publication_decision_from_e4
from tests.aether.test_e4_producer import fake_measure, run_interleaved, summarize


def _e4(wall_factor, ops_factor):
    wall = summarize(run_interleaved(fake_measure(wall_factor), pairs=7))
    ops = summarize(run_interleaved(fake_measure(ops_factor), pairs=7))
    return {**wall, "ops": {"status": ops["status"], "evidence": ops["evidence"], "measurements": ops["measurements"]}}


def test_decision_prefers_ops_then_wall_and_fails_closed():
    assert publication_decision_from_e4(_e4(1.0, 0.7))["basis"] == "ops"
    wall_only = publication_decision_from_e4(_e4(0.8, 1.0))
    assert wall_only["publication_gate_passed"] is True and wall_only["basis"] == "wall"
    none = publication_decision_from_e4(_e4(1.0, 1.0))
    assert none["publication_gate_passed"] is False and none["reason"] == "no_e4_basis_passed"
    assert set(none["tried"]) == {"ops", "wall"}
    for bad in (None, {"status": "unavailable"}, {"ops": "x"}):
        assert publication_decision_from_e4(bad)["publication_gate_passed"] is False
    assert wall_only["evolution_authority"] is False and wall_only["candidate_execution_authorized"] is False


def _attempt(sha, passed, remote_ok=True, status="test_validated"):
    decision = {"publication_gate_passed": passed, "reason": "all_publication_checks_passed" if passed else "effect_below"}
    return {"status": status, "commit": sha, "details": {"shadow_publication": decision, "remote_checks": {"ok": remote_ok}}}


def test_tally_reaches_elg6_only_with_enough_distinct_candidates_and_one_full_pass():
    tally = shadow_a1.update(None, {"status": "rejected_by_critic"})
    assert tally["iterations"] == 0
    for index in range(13):
        tally = shadow_a1.update(tally, _attempt(f"{index:040x}", False))
    assert tally["elg6"]["passed"] is False and tally["rejections"] == {"effect_below": 13}
    tally = shadow_a1.update(tally, _attempt("a" * 40, True, remote_ok=False, status="test_rolled_back"))
    assert tally["would_publish"] == 1 and tally["all_gates_passed"] == 0 and tally["elg6"]["passed"] is False
    tally = shadow_a1.update(tally, _attempt("b" * 40, True))
    assert tally["elg6"] == {"passed": True, "evolution_authority": False, "checks": {
        "iterations_on_distinct_shas": True, "candidates": True, "no_gate_bypass": True,
        "one_candidate_passes_all_gates": True}}
    repeat = shadow_a1.update(tally, _attempt("b" * 40, False))
    assert repeat["distinct_candidates"] == 15 and repeat["iterations"] == 16


def test_a_passing_decision_outside_the_verified_lane_counts_as_bypass():
    tally = shadow_a1.update(None, _attempt("c" * 40, True, status="applied_verified"))
    assert tally["gate_bypasses"] == 1 and tally["elg6"]["checks"]["no_gate_bypass"] is False
