"""Cumulative test-lane lineage (4.105): acceptance rule, replay on a moved main, reset on conflict."""
import subprocess

from aether.core import evolution_lineage as lineage


def _result(ops="e4_produced", wall_effect=0.01, floor=0.02, status="test_validated", wall_status="rejected",
            ops_correct=True, wall_correct=True):
    return {"status": status, "commit": "c" * 40, "details": {"target": "src/x.ts", "e4_shadow": {
        "metric_id": "M-05", "status": wall_status,
        "measurements": {"effect": wall_effect, "noise_floor": floor, "correctness_unchanged": wall_correct},
        "ops": {"status": ops, "measurements": {"effect": 0.4, "correctness_unchanged": ops_correct}}}}}


def test_acceptance_needs_validation_exact_ops_e4_and_no_wall_regression():
    assert lineage.acceptance(_result())[0] is True
    assert lineage.acceptance(_result())[1]["kind"] == "ops"
    assert lineage.acceptance(_result(wall_status="e4_produced", wall_effect=0.2))[1]["kind"] == "wall_e4"
    assert lineage.acceptance(_result(status="test_rolled_back"))[0] is False
    assert lineage.acceptance(_result(ops="rejected"))[0] is False
    assert lineage.acceptance(_result(ops_correct=False))[0] is False
    assert lineage.acceptance(_result(wall_correct=False))[0] is False
    assert lineage.acceptance(_result(wall_effect=-0.05, floor=0.02))[1]["reason"] == "wall_time_regressed_or_unmeasured"
    assert lineage.acceptance(_result(wall_effect=-0.01, floor=0.02))[0] is True
    assert lineage.acceptance(_result(wall_effect=None))[0] is False


def _git(cwd, *args):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=True).stdout.strip()


def _repo(tmp_path):
    origin = tmp_path / "origin.git"
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(origin)], check=True)
    work = tmp_path / "work"
    subprocess.run(["git", "clone", "-q", str(origin), str(work)], check=True)
    for key, value in (("user.name", "t"), ("user.email", "t@t")):
        _git(work, "config", key, value)
    (work / "a.ts").write_text("a\n")
    (work / "b.ts").write_text("b\n")
    _git(work, "add", ".")
    _git(work, "commit", "-qm", "base")
    _git(work, "push", "-q", "origin", "HEAD:main")
    return work


def _evo(work, base, name, text):
    _git(work, "checkout", "-q", "--detach", base)
    (work / name).write_text(text)
    _git(work, "commit", "-qam", "evo(reverse): change " + name)
    sha = _git(work, "rev-parse", "HEAD")
    _git(work, "checkout", "-q", "main")
    return sha


def test_an_accepted_candidate_becomes_the_next_baseline_and_survives_a_moved_main(tmp_path):
    work = _repo(tmp_path)
    state = tmp_path / "lineage.json"
    assert lineage.prepare(work, state)["status"] == "empty"
    base = lineage.base_sha(work)
    candidate = _evo(work, base, "a.ts", "a faster\n")
    result = _result()
    result["commit"] = candidate
    assert lineage.record(result, 1, work, state)["advanced"] is True
    assert lineage.base_sha(work) == candidate
    # Core C2: the lineage is a patch file next to the state on main, never a branch
    assert [p.name for p in lineage.patches(state)] == ["0001-" + candidate[:12] + ".patch"]
    assert "lineage" not in _git(work, "ls-remote", "origin")
    # main moves on (an unrelated file); the lineage is replayed on top of it
    (work / "b.ts").write_text("b2\n")
    _git(work, "commit", "-qam", "unrelated")
    _git(work, "push", "-q", "origin", "HEAD:main")
    prepared = lineage.prepare(work, state)
    assert prepared["status"] == "ready" and prepared["commits"] == 1
    replayed = lineage.base_sha(work)
    assert _git(work, "show", replayed + ":a.ts") == "a faster"
    assert _git(work, "show", replayed + ":b.ts") == "b2"
    assert lineage.load_state(state)["accepted"][0]["kind"] == "ops"


def test_a_conflict_with_main_resets_the_lineage_and_records_why(tmp_path):
    work = _repo(tmp_path)
    state = tmp_path / "lineage.json"
    lineage.prepare(work, state)
    candidate = _evo(work, lineage.base_sha(work), "a.ts", "a faster\n")
    result = _result()
    result["commit"] = candidate
    lineage.record(result, 1, work, state)
    (work / "a.ts").write_text("a changed on main\n")
    _git(work, "commit", "-qam", "main edits the same file")
    _git(work, "push", "-q", "origin", "HEAD:main")
    assert lineage.prepare(work, state)["status"] == "reset"
    assert lineage.base_sha(work) == _git(work, "rev-parse", "HEAD")
    data = lineage.load_state(state)
    assert data["accepted"] == [] and data["resets"][-1]["reason"].startswith("replay_conflict")
    assert lineage.patches(state) == [] and list((tmp_path / "lineage" / "dropped").rglob("*.patch"))  # kept, not deleted


def test_a_rejected_attempt_leaves_the_lineage_alone(tmp_path):
    work = _repo(tmp_path)
    state = tmp_path / "lineage.json"
    lineage.prepare(work, state)
    assert lineage.record(_result(ops="rejected"), 1, work, state)["advanced"] is False
    assert lineage.base_sha(work) == _git(work, "rev-parse", "HEAD")
