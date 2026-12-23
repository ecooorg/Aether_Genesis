"""A2 autonomy: automatic promotion of fully verified test-lane candidates to ``main``.

Owner decisions of 2026-12-18 (chat): "first a shadow run, then A2", and "A2 switches on automatically as soon as
ELG-6 and the rollback drill are green, and the system reports it immediately". There is no date in this rule.

* Activation (``maybe_activate``): once the cumulative shadow tally passes ELG-6 (``shadow_a1``) and the latest
  ``aether_rollback_drill.yml`` run succeeded, the level becomes A2, is recorded in ``aether/state/autonomy.json``
  and one GitHub issue mentioning the owner reports it.
* Promotion (``maybe_publish``): at A2 a candidate is published only if it passed everything the shadow lane
  checks (test_validated: sandbox build/tests, T2-03, independent Critic, the four remote required checks on its
  disposable ref, and ``publication_decision_from_e4``), changes exactly one allowlisted file, was measured against
  a base whose ``src/`` equals main's ``src/``, and the pace budget allows it (at most 2 evo commits per 7 days).
  It is cherry-picked onto main as an ``evo(reverse):`` commit, the required checks are dispatched on main, and a
  failure dispatches the production rollback workflow (probation with automatic rollback).
* Before an A2 attempt with budget left, an unmerged lineage is reset so the candidate is measured against main.

``evolution_enabled`` in settings stays false: the live pipeline is not used; promotion reuses the shadow lane's
verified candidate. The pulse never publishes.
"""

import json
import os
import shutil
import subprocess
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STATE = ROOT / "aether/state/autonomy.json"
PACE_PER_WEEK = 2
SUBJECT = "evo(reverse):"
OWNER = "ecooorg"


def _git(args, cwd=ROOT, timeout=120):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, timeout=timeout, check=False)


def load(path=STATE):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def save(data, path=STATE):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def level(data):
    return "A2" if (data or {}).get("level") == "A2" else "A1"


def pace_limit(settings=None):
    """Evo commits per 7 days: ``security.a2_pace_per_week`` (owner decision 2026-12-21: hourly), else the built-in 2."""
    value = ((settings or {}).get("security") or {}).get("a2_pace_per_week")
    return value if isinstance(value, int) and not isinstance(value, bool) and value > 0 else PACE_PER_WEEK


def requires_effect(settings=None):
    """``security.a2_require_measured_effect: false`` (owner decision 2026-12-21) lets a candidate that is test_validated
    and passed the remote checks be published without a measured gain; tests, checks and rollback stay in force."""
    return ((settings or {}).get("security") or {}).get("a2_require_measured_effect") is not False


def budget_left(data, now=None, limit=None):
    now = now or datetime.now(timezone.utc)
    recent = [item for item in (data or {}).get("published", []) if item.get("outcome") != "push_failed"
              and _parse(item.get("at")) and now - _parse(item.get("at")) < timedelta(days=7)]
    return max(0, (limit or PACE_PER_WEEK) - len(recent))


def _parse(value):
    try:
        return datetime.fromisoformat(str(value))
    except ValueError:
        return None


def activation_ready(trial, drill_ok):
    """Pure: ELG-6 passed in the shadow tally and the rollback drill is green."""
    elg6 = ((trial or {}).get("shadow_a1") or {}).get("elg6") or {}
    return elg6.get("passed") is True and drill_ok is True


def drill_green(repo=None, token=None):
    repo = repo or os.environ.get("GITHUB_REPOSITORY", "")
    token = token or os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not repo or not token:
        return False
    done = subprocess.run(
        ["gh", "api", f"repos/{repo}/actions/workflows/aether_rollback_drill.yml/runs?status=completed&per_page=1",
         "--jq", ".workflow_runs[0].conclusion // empty"],
        capture_output=True, text=True, timeout=30, check=False, env={**os.environ, "GH_TOKEN": token})
    return done.returncode == 0 and done.stdout.strip() == "success"


def notify(title, body, repo=None):
    repo = repo or os.environ.get("GITHUB_REPOSITORY", "")
    if not repo:
        return {"sent": False, "reason": "no_repository"}
    done = subprocess.run(["gh", "api", "-X", "POST", f"repos/{repo}/issues", "-f", f"title={title}",
                           "-f", f"body=@{OWNER} {body}"], capture_output=True, text=True, timeout=30, check=False)
    return {"sent": done.returncode == 0, "detail": (done.stdout or done.stderr)[-300:]}


def maybe_activate(trial, path=STATE, drill=None):
    data = load(path)
    if level(data) == "A2":
        if not (data.get("notification") or {}).get("sent"):  # 4.110: a failed report is retried
            data["notification"] = notify(
                "Aether autonomy A2 is now active",
                f"A2 switched on automatically at {data.get('activated_at')} (ELG-6 passed, rollback drill green; "
                "owner decision 2026-12-18). Fully verified candidates are promoted to main: one file, at most "
                f"{PACE_PER_WEEK} per week, required checks on main with automatic rollback.")
            save(data, path)
        return {"level": "A2", "changed": False}
    drill_ok = drill_green() if drill is None else drill
    if not activation_ready(trial, drill_ok):
        return {"level": "A1", "changed": False, "drill_green": drill_ok}
    data.update({"level": "A2", "activated_at": datetime.now(timezone.utc).isoformat(),
                 "basis": "owner chat 2026-12-18: A2 switches on automatically when ELG-6 and the rollback drill are green",
                 "elg6": (trial.get("shadow_a1") or {}).get("elg6"), "published": data.get("published", [])})
    data["notification"] = notify(
        "Aether autonomy A2 is now active",
        "ELG-6 passed in the shadow run and the rollback drill is green, so A2 switched on automatically "
        "(owner decision 2026-12-18). Fully verified test-lane candidates are now promoted to main: one file, "
        f"at most {PACE_PER_WEEK} per week, required checks on main with automatic rollback. State: aether/state/autonomy.json.")
    save(data, path)
    return {"level": "A2", "changed": True}


def src_equal(base, main, root=ROOT):
    return _git(["diff", "--quiet", base, main, "--", "src"], cwd=root).returncode == 0


def before_attempt(root=ROOT, path=STATE, settings=None):
    """At A2 with budget left, drop an unmerged lineage so the next candidate is measured against main."""
    data = load(path)
    if level(data) != "A2" or budget_left(data, limit=pace_limit(settings)) == 0:
        return {"level": level(data), "reset": False}
    from aether.core import evolution_lineage
    head = _git(["rev-parse", "HEAD"], cwd=root).stdout.strip()
    base = evolution_lineage.base_sha(root)
    if base != head and not src_equal(base, head, root):
        lineage = evolution_lineage.load_state()
        evolution_lineage._reset(lineage, "a2_measure_against_main", root, evolution_lineage.STATE)
        evolution_lineage.save_state(lineage)
        return {"level": "A2", "reset": True}
    return {"level": "A2", "reset": False}


def eligible(result, require_effect=True):
    """Pure: the attempt passed every shadow-lane gate (the measured-effect gate only when ``require_effect``)."""
    if not isinstance(result, dict) or result.get("status") != "test_validated":
        return False
    details = result.get("details") or {}
    decision = details.get("shadow_publication") or {}
    gate = decision.get("publication_gate_passed") is True or not require_effect
    return gate and (details.get("remote_checks") or {}).get("ok") is True and bool(result.get("commit"))


def maybe_publish(result, settings, root=ROOT, path=STATE):
    data = load(path)
    if level(data) != "A2":
        return {"published": False, "reason": "level_A1"}
    from aether.core import size_limits
    limits = size_limits.status(root)
    if not limits["ok"]:
        return {"published": False, "reason": "size_limit_paused", "limits": limits["reasons"]}
    if not eligible(result, requires_effect(settings)):
        return {"published": False, "reason": "not_fully_verified"}
    if budget_left(data, limit=pace_limit(settings)) == 0:
        return {"published": False, "reason": "pace_budget_exhausted"}
    from aether.core.git_sync import dispatch_required_checks, validate_changed_paths
    candidate = str(result["commit"])
    _git(["fetch", "--quiet", "origin", "refs/heads/main"], cwd=root)
    main = _git(["rev-parse", "FETCH_HEAD"], cwd=root).stdout.strip()
    parent = _git(["rev-parse", candidate + "^"], cwd=root).stdout.strip()
    changed = [p for p in _git(["diff-tree", "--no-commit-id", "--name-only", "-r", candidate], cwd=root).stdout.split() if p]
    if len(changed) != 1 or not validate_changed_paths(changed, settings)["approved"]:
        return {"published": False, "reason": "path_policy", "changed": changed}
    if not src_equal(parent, main, root):
        return {"published": False, "reason": "measured_base_differs_from_main"}
    scratch = Path(tempfile.mkdtemp(prefix="aether-a2-"))
    work = scratch / "main"
    try:
        if _git(["worktree", "add", "--detach", str(work), main], cwd=root).returncode != 0:
            return {"published": False, "reason": "worktree"}
        picked = _git(["-c", "user.name=github-actions[bot]",
                       "-c", "user.email=41898282+github-actions[bot]@users.noreply.github.com",
                       "cherry-pick", candidate], cwd=work)
        if picked.returncode != 0:
            _git(["cherry-pick", "--abort"], cwd=work)
            return {"published": False, "reason": "cherry_pick_conflict"}
        candidate_limits = size_limits.status(work)
        if not candidate_limits["ok"]:
            return {"published": False, "reason": "size_limit_candidate_rejected",
                    "limits": candidate_limits["reasons"]}
        new = _git(["rev-parse", "HEAD"], cwd=work).stdout.strip()
        if not _git(["show", "-s", "--format=%s", new], cwd=work).stdout.startswith(SUBJECT):
            return {"published": False, "reason": "subject"}
        pushed = _git(["push", "origin", new + ":refs/heads/main"], cwd=work)
    finally:
        _git(["worktree", "remove", "--force", str(work)], cwd=root)
        shutil.rmtree(scratch, ignore_errors=True)
    entry = {"at": datetime.now(timezone.utc).isoformat(), "candidate": candidate, "commit": new,
             "target": changed[0], "attempt_status": result.get("status")}
    if pushed.returncode != 0:
        entry["outcome"] = "push_failed"
        data["published"] = (data.get("published") or []) + [entry]
        save(data, path)
        return {"published": False, "reason": "push_rejected_main_moved"}
    checks = dispatch_required_checks(new, settings, ref="main")
    entry["checks_ok"] = checks.get("ok") is True
    entry["rollback"] = checks.get("rollback")
    entry["outcome"] = "kept" if entry["checks_ok"] else (
        "rolled_back" if (checks.get("rollback") or {}).get("verified") else "rollback_unverified")
    data["published"] = (data.get("published") or []) + [entry]
    save(data, path)
    from aether.core import evolution_lineage
    lineage = evolution_lineage.load_state()
    evolution_lineage._reset(lineage, "published_to_main:" + new[:12], root, evolution_lineage.STATE)
    evolution_lineage.save_state(lineage)
    if entry["outcome"] == "rollback_unverified":
        notify("Aether A2: evolution commit needs attention",
               f"Commit {new} failed the required checks on main and the automatic rollback could not be verified.")
    return {"published": True, **entry}
