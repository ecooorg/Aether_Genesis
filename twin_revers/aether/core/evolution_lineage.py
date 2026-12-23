"""Cumulative test-lane evolution (owner decision 2026-12-18): accepted candidates become the next baseline.

Until 4.104 every attempt started again from ``main`` and nothing it found was kept: 177 of 183 measured attempts
rediscovered the same 47.5 % exact-operation reduction in ``src/analysis-source.ts``. The lineage keeps each
accepted candidate as one ``evo(reverse):`` commit, stored as a patch file in ``aether/state/lineage/`` on ``main``
(Core C2, owner 2026-12-19: ``main`` is the only permanent branch; until 4.115 a branch ``aether-evolution-lineage``
held them). Before an attempt the patches are replayed on the current ``main`` in a scratch worktree and the attempt
uses the result as its baseline, so the next candidate has to improve on everything accepted so far. Source files on
``main`` are never changed here; promoting the lineage is decision D-6 (A2). A reset moves the patches to
``lineage/dropped/<time>/`` instead of deleting them.

Acceptance (all of it, measured in the sandbox against the lineage baseline):
* the attempt is ``test_validated`` (all sandbox and remote required checks passed on the exact candidate SHA);
* the exact operation-count E4 is ``e4_produced`` with unchanged correctness;
* wall time did not get measurably worse (effect >= -noise floor) and its correctness is unchanged.
A wall-time E4 as well marks the entry ``wall_e4``; otherwise it is an ``ops`` improvement (less file and hash work,
not yet shown to be faster).
"""
from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOCAL_REF = "refs/aether/lineage"
STATE = ROOT / "aether" / "state" / "evolution_lineage.json"
SUBJECT = "evo(reverse):"


def _git(args, cwd=ROOT, timeout=120):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, timeout=timeout, check=False)


def load_state(path=STATE):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        data = {}
    if not isinstance(data, dict):
        data = {}
    data.setdefault("schema", "aether-evolution-lineage@1")
    data.pop("branch", None)
    data["storage"] = "aether/state/lineage/*.patch"
    data.setdefault("accepted", [])
    data.setdefault("resets", [])
    return data


def save_state(data, path=STATE):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")


def _number(value):
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else None


def acceptance(result):
    """``(accepted, info)`` for a ``run_evolution`` result dict; pure, never raises."""
    if not isinstance(result, dict) or result.get("status") != "test_validated":
        return False, {"reason": "not_test_validated"}
    details = result.get("details") if isinstance(result.get("details"), dict) else {}
    shadow = details.get("e4_shadow") if isinstance(details.get("e4_shadow"), dict) else {}
    ops = shadow.get("ops") if isinstance(shadow.get("ops"), dict) else {}
    ops_m = ops.get("measurements") if isinstance(ops.get("measurements"), dict) else {}
    wall = shadow.get("measurements") if isinstance(shadow.get("measurements"), dict) else {}
    info = {"metric_id": shadow.get("metric_id"), "ops_effect": _number(ops_m.get("effect")),
            "wall_effect": _number(wall.get("effect")), "wall_noise_floor": _number(wall.get("noise_floor")),
            "wall_e4": shadow.get("status") == "e4_produced"}
    if ops.get("status") != "e4_produced" or ops_m.get("correctness_unchanged") is not True:
        return False, {**info, "reason": "no_exact_ops_e4"}
    if wall.get("correctness_unchanged") is False:
        return False, {**info, "reason": "wall_correctness_changed"}
    effect, floor = info["wall_effect"], info["wall_noise_floor"] or 0.0
    if effect is None or effect < -floor:
        return False, {**info, "reason": "wall_time_regressed_or_unmeasured"}
    return True, {**info, "reason": "accepted", "kind": "wall_e4" if info["wall_e4"] else "ops"}


def base_sha(root=ROOT):
    """The lineage head prepared for this run, else ``HEAD``."""
    head = _git(["rev-parse", "HEAD"], cwd=root).stdout.strip()
    lineage = _git(["rev-parse", "--verify", "-q", LOCAL_REF], cwd=root).stdout.strip()
    if lineage and lineage != head and _git(["merge-base", "--is-ancestor", head, lineage], cwd=root).returncode == 0:
        return lineage
    return head


def patch_dir(path=STATE):
    return Path(path).parent / "lineage"


def patches(path=STATE):
    folder = patch_dir(path)
    return sorted(folder.glob("*.patch")) if folder.is_dir() else []


def _reset(data, reason, root=ROOT, path=STATE):
    _git(["update-ref", "-d", LOCAL_REF], cwd=root)
    stamp = datetime.now(timezone.utc)
    files = patches(path)
    if files:
        dropped = patch_dir(path) / "dropped" / stamp.strftime("%Y%m%dT%H%M%SZ")
        dropped.mkdir(parents=True, exist_ok=True)
        for item in files:
            item.rename(dropped / item.name)
    data["resets"] = (data.get("resets") or [])[-49:] + [{
        "at": stamp.isoformat(), "reason": reason,
        "dropped": [item.get("target") for item in data.get("accepted", [])]}]
    data["accepted"] = []
    data["head"] = None


def prepare(root=ROOT, path=STATE):
    """Replay the lineage patches on the current ``HEAD`` (main) and point ``LOCAL_REF`` at the result.

    A replay conflict (``main`` changed an accepted file) drops the lineage; the next attempts start from ``main``
    again and the reset is recorded. Returns a summary dict; never raises."""
    data = load_state(path)
    try:
        head = _git(["rev-parse", "HEAD"], cwd=root).stdout.strip()
        files = patches(path)
        if not files:
            _git(["update-ref", "-d", LOCAL_REF], cwd=root)
            return {"status": "empty", "base": head, "accepted": len(data.get("accepted", []))}
        scratch = Path(tempfile.mkdtemp(prefix="aether-lineage-"))
        work = scratch / "replay"
        if _git(["worktree", "add", "--detach", str(work), head], cwd=root).returncode != 0:
            shutil.rmtree(scratch, ignore_errors=True)
            return {"status": "unavailable", "base": head, "reason": "worktree"}
        try:
            for item in files:
                applied = _git(["-c", "user.name=github-actions[bot]",
                                "-c", "user.email=41898282+github-actions[bot]@users.noreply.github.com",
                                "am", "--3way", "--keep-non-patch", str(item.resolve())], cwd=work)
                if applied.returncode != 0:
                    _git(["am", "--abort"], cwd=work)
                    _reset(data, "replay_conflict:" + item.name, root, path)
                    save_state(data, path)
                    return {"status": "reset", "base": head, "reason": "replay_conflict"}
            replayed = _git(["rev-parse", "HEAD"], cwd=work).stdout.strip()
        finally:
            _git(["worktree", "remove", "--force", str(work)], cwd=root)
            shutil.rmtree(scratch, ignore_errors=True)
        _git(["update-ref", LOCAL_REF, replayed], cwd=root)
        data["head"] = replayed
        save_state(data, path)
        return {"status": "ready", "base": replayed, "main": head, "commits": len(files),
                "accepted": len(data.get("accepted", []))}
    except Exception as exc:  # the attempt then simply runs on main
        return {"status": "unavailable", "reason": type(exc).__name__}


def record(result, attempt, root=ROOT, path=STATE):
    """After an attempt: advance the lineage when it was accepted; drop it when its own baseline failed."""
    data = load_state(path)
    accepted, info = acceptance(result)
    reason = str((result or {}).get("reason") or "") if isinstance(result, dict) else ""
    lineage_active = base_sha(root) != _git(["rev-parse", "HEAD"], cwd=root).stdout.strip()
    if not accepted:
        if lineage_active and "Sandbox baseline validation failed" in reason:
            _reset(data, "baseline_failed_on_lineage", root, path)
            save_state(data, path)
            return {"advanced": False, "reset": True, **info}
        return {"advanced": False, **info}
    commit = str(result.get("commit") or "")
    details = result.get("details") if isinstance(result.get("details"), dict) else {}
    patch = _git(["format-patch", "-1", "--stdout", commit], cwd=root)
    if patch.returncode != 0 or not patch.stdout.strip():
        return {"advanced": False, "reason": "lineage_patch_failed", **info}
    folder = patch_dir(path)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"{len(patches(path)) + 1:04d}-{commit[:12]}.patch").write_text(patch.stdout, encoding="utf-8")
    _git(["update-ref", LOCAL_REF, commit], cwd=root)
    data["accepted"] = (data.get("accepted") or []) + [{
        "attempt": attempt, "commit": commit, "target": details.get("target"),
        "intervention": _git(["show", "-s", "--format=%s", commit], cwd=root).stdout.strip()[len(SUBJECT):].strip(),
        "metric_id": info.get("metric_id"), "kind": info.get("kind"), "ops_effect": info.get("ops_effect"),
        "wall_effect": info.get("wall_effect"), "accepted_at": datetime.now(timezone.utc).isoformat()}]
    data["head"] = commit
    save_state(data, path)
    return {"advanced": True, **info}
