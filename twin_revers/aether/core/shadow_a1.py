"""A1 shadow application (ELG-6), owner decision 2026-12-18: "first a shadow run, then A2".

Every test-lane attempt that reaches the publication step already runs the full live cycle on a disposable ref:
candidate, T2-03 preregistration, independent Critic, sandbox build/tests, E4 measurement, the four remote
required checks and automatic removal of a failed candidate. What it never does is write to ``main``. Since
4.108 each such attempt also records the publication decision the live lane would take
(``publication_decision_from_e4``). This module keeps the cumulative shadow tally and evaluates ELG-6:
at least 14 verification iterations on distinct candidate SHAs, at least 10 candidates, zero gate bypasses and
at least one candidate that passes every gate (remote checks green and publication gate passed).

It is diagnostic: it grants no authority and never changes ``evolution_enabled``. Enabling A2 stays an explicit
owner step after ELG-6 and the rollback drill are green.
"""

MIN_ITERATIONS = 14
MIN_CANDIDATES = 10
MAX_SHAS = 200


def update(previous, result):
    """Fold one attempt result into the cumulative tally (pure)."""
    tally = dict(previous or {})
    shas = list(tally.get("candidate_shas") or [])
    tally.setdefault("iterations", 0)
    tally.setdefault("would_publish", 0)
    tally.setdefault("all_gates_passed", 0)
    tally.setdefault("gate_bypasses", 0)
    tally.setdefault("rejections", {})
    details = (result or {}).get("details") or {}
    decision = details.get("shadow_publication")
    commit = (result or {}).get("commit")
    if not isinstance(decision, dict) or not commit:
        return tally  # the attempt ended before the publication step
    tally["iterations"] += 1
    if commit not in shas:
        shas.append(commit)
    remote_ok = (details.get("remote_checks") or {}).get("ok") is True
    passed = decision.get("publication_gate_passed") is True
    if passed:
        tally["would_publish"] += 1
        if remote_ok:
            tally["all_gates_passed"] += 1
    else:
        reason = str(decision.get("reason") or "unknown")
        tally["rejections"][reason] = tally["rejections"].get(reason, 0) + 1
    if passed and (result or {}).get("status") not in ("test_validated", "test_rolled_back", "test_candidate_unverified"):
        tally["gate_bypasses"] += 1  # a passing decision outside the verified lane would be a bypass
    tally["candidate_shas"] = shas[-MAX_SHAS:]
    tally["distinct_candidates"] = len(set(tally["candidate_shas"]))
    tally["elg6"] = evaluate(tally)
    return tally


def evaluate(tally):
    distinct = len(set((tally or {}).get("candidate_shas") or []))
    checks = {
        "iterations_on_distinct_shas": min(int((tally or {}).get("iterations", 0)), distinct) >= MIN_ITERATIONS,
        "candidates": distinct >= MIN_CANDIDATES,
        "no_gate_bypass": int((tally or {}).get("gate_bypasses", 0)) == 0,
        "one_candidate_passes_all_gates": int((tally or {}).get("all_gates_passed", 0)) >= 1,
    }
    return {"passed": all(checks.values()), "checks": checks, "evolution_authority": False}
