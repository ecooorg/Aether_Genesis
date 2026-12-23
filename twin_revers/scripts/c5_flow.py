#!/usr/bin/env python3
"""C5.0 "stable flow" sampler. The file is identical in Aether_Genesis and Aether_Reverse.

It only reads GitHub Actions metadata and public repository state. It executes no candidate code
and holds no write authority beyond what the calling workflow grants for its ledger branch. The
same metrics are computed for both repositories so that their native evolution mechanisms can be
compared after a 24-hour cycle.

Metrics for one window [start, now]:
  * attempt lane / proposal lane: runs, outcomes, wasted share, hours with a successful run
    (flow stability), longest gap between run starts, median duration;
  * evidence flow: attempts, accepted outcomes and DISTINCT accepted candidate digests
    (replays earn nothing).

Since C5.0 a run counts as a success only if its work job ran: a run whose jobs other than the
router were all skipped (for example by an actor guard) is counted as skipped, not as flow.
In C5.0, 30 of the 42 "successful" Aether_Reverse attempt runs were such skipped runs.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import statistics
import sys
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

SCHEMA = "c5-flow-sample@2"
API = "https://api.github.com"
WASTED = ("failure", "cancelled", "skipped", "timed_out", "startup_failure")

# Per repository: the workflow files of the attempt lane and the proposal lane, and the adapter
# that reads accepted outcomes.
LANES = {
    "ecooorg/Aether_Genesis": {
        "attempt": "development-evolution.yml",
        "proposal": "gemini-research.yml",
        "adapter": "genesis_matrix",
    },
    "ecooorg/Aether_Reverse": {
        "attempt": "aether_test_evolution.yml",
        "proposal": "aether_pulse.yml",
        "adapter": "reverse_trial",
    },
}


def parse_time(text: str) -> datetime:
    value = datetime.fromisoformat(text.replace("Z", "+00:00"))
    return value if value.tzinfo else value.replace(tzinfo=UTC)


def iso(value: datetime) -> str:
    return value.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


ROUTER_JOBS = ("route",)


def effective_conclusion(run: dict[str, Any]) -> str | None:
    """Pure: a successful run whose work jobs were all skipped did no work."""
    jobs = run.get("_jobs")
    if run.get("conclusion") == "success" and jobs is not None:
        work = [j for j in jobs if j.get("name") not in ROUTER_JOBS]
        if work and all(j.get("conclusion") == "skipped" for j in work):
            return "skipped"
    return run.get("conclusion")


def summarize_runs(runs: list[dict[str, Any]], start: datetime, now: datetime) -> dict[str, Any]:
    """Pure: flow statistics of workflow runs created inside [start, now]."""
    runs = [{**r, "conclusion": effective_conclusion(r)} for r in runs]
    inside = sorted(
        (r for r in runs if start <= parse_time(r["created_at"]) <= now),
        key=lambda r: r["created_at"],
    )
    completed = [r for r in inside if r.get("status") == "completed"]
    success = [r for r in completed if r.get("conclusion") == "success"]
    wasted = [r for r in completed if r.get("conclusion") in WASTED]
    hours = max(1, int((now - start).total_seconds() // 3600))
    success_hours = {
        int((parse_time(r["created_at"]) - start).total_seconds() // 3600) for r in success
    }
    marks = [start] + [parse_time(r["created_at"]) for r in inside] + [now]
    gaps = [(b - a).total_seconds() / 60 for a, b in zip(marks, marks[1:], strict=False)]
    durations = []
    for r in completed:
        if r.get("run_started_at") and r.get("updated_at"):
            durations.append(
                (parse_time(r["updated_at"]) - parse_time(r["run_started_at"])).total_seconds()
            )
    events: dict[str, int] = {}
    for r in inside:
        events[r.get("event", "?")] = events.get(r.get("event", "?"), 0) + 1
    return {
        "runs": len(inside),
        "completed": len(completed),
        "success": len(success),
        "wasted": len(wasted),
        "wasted_share": round(len(wasted) / len(completed), 4) if completed else None,
        "events": dict(sorted(events.items())),
        "hours_elapsed": hours,
        "hours_with_success": len([h for h in success_hours if 0 <= h < hours]),
        "flow_stability": round(len([h for h in success_hours if 0 <= h < hours]) / hours, 4),
        "longest_gap_minutes": round(max(gaps), 1) if gaps else None,
        "median_duration_seconds": round(statistics.median(durations), 1) if durations else None,
        "run_ids": [r["id"] for r in inside],
    }


def distinct_flow(items: list[dict[str, Any]]) -> dict[str, Any]:
    """Pure: accepted outcomes and distinct accepted digests (items: run_id, digest, accepted)."""
    accepted = [i for i in items if i.get("accepted")]
    first_seen: dict[str, int] = {}
    for item in accepted:
        digest = item.get("digest")
        if digest and digest not in first_seen:
            first_seen[digest] = item["run_id"]
    return {
        "attempts": len(items),
        "accepted": len(accepted),
        "accepted_distinct": len(first_seen),
        "replay_share": round(1 - len(first_seen) / len(accepted), 4) if accepted else None,
        "distinct_digests": sorted(d[:16] for d in first_seen),
    }


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args: Any, **kwargs: Any) -> None:  # noqa: D401, ANN401
        return None


def request(
    path: str, token: str, *, accept: str = "application/vnd.github+json", method: str = "GET"
) -> bytes:
    url = path if path.startswith("http") else API + path
    req = urllib.request.Request(
        url,
        method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": accept,
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urllib.request.urlopen(req, timeout=60) as response:  # noqa: S310 - fixed https host
        return response.read()


def list_runs(repo: str, token: str, workflow: str, since: datetime) -> list[dict[str, Any]]:
    runs: list[dict[str, Any]] = []
    stamp = urllib.parse.quote(">=" + iso(since))
    for page in range(1, 11):
        data = json.loads(
            request(
                f"/repos/{repo}/actions/workflows/{workflow}/runs?per_page=100&page={page}&created={stamp}",
                token,
            )
        )
        batch = data.get("workflow_runs", [])
        runs.extend(batch)
        if len(batch) < 100:
            break
    return runs


def with_jobs(
    repo: str, token: str, runs: list[dict[str, Any]], start: datetime
) -> list[dict[str, Any]]:
    """Attach the job list to every successful run in the window (one API call each)."""
    out = []
    for run in runs:
        if run.get("conclusion") == "success" and parse_time(run["created_at"]) >= start:
            path = f"/repos/{repo}/actions/runs/{run['id']}/jobs?per_page=100"
            jobs = json.loads(request(path, token)).get("jobs", [])
            run = {
                **run,
                "_jobs": [{"name": j.get("name"), "conclusion": j.get("conclusion")} for j in jobs],
            }
        out.append(run)
    return out


def genesis_items(repo: str, token: str, runs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Stage A matrix: every candidate trial of every successful run (evidence artifact)."""
    items: list[dict[str, Any]] = []
    opener = urllib.request.build_opener(_NoRedirect)
    for run in runs:
        if run.get("conclusion") != "success":
            continue
        listing = json.loads(request(f"/repos/{repo}/actions/runs/{run['id']}/artifacts", token))
        for artifact in listing.get("artifacts", []):
            if not artifact["name"].startswith("stage-a-development-matrix-") or artifact.get(
                "expired"
            ):
                continue
            req = urllib.request.Request(
                artifact["archive_download_url"], headers={"Authorization": f"Bearer {token}"}
            )
            try:
                opener.open(req, timeout=60)
                continue
            except urllib.error.HTTPError as redirect:
                location = redirect.headers.get("Location")
            if not location:
                continue
            with urllib.request.urlopen(location, timeout=120) as blob:  # noqa: S310 - signed storage URL from GitHub
                archive = zipfile.ZipFile(io.BytesIO(blob.read()))
            for name in archive.namelist():
                if name.endswith("/results.json"):
                    for entry in json.loads(archive.read(name)).get("results", []):
                        items.append(
                            {
                                "run_id": run["id"],
                                "digest": entry.get("candidate_sha256"),
                                "accepted": bool(entry.get("accepted")),
                            }
                        )
            break
    return items


def reverse_items(repo: str, token: str, runs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Controlled test evolution: one item per attempt; accepted means status test_validated."""
    ids = {str(r["id"]) for r in runs}
    raw = request(
        f"/repos/{repo}/contents/aether/state/test_evolution_trial.json?ref=main",
        token,
        accept="application/vnd.github.raw",
    )
    state = json.loads(raw)
    attempts = list(state.get("attempt_history", [])) + [state]
    items = []
    for entry in attempts:
        if str(entry.get("workflow_run_id")) in ids:
            digest = entry.get("candidate_sha")
            items.append(
                {
                    "run_id": int(entry["workflow_run_id"]),
                    "digest": digest,
                    "accepted": entry.get("status") == "test_validated" and bool(digest),
                }
            )
    return items


def sample(repo: str, token: str, start: datetime, now: datetime) -> dict[str, Any]:
    lanes = LANES[repo]
    attempt_runs = with_jobs(repo, token, list_runs(repo, token, lanes["attempt"], start), start)
    proposal_runs = list_runs(repo, token, lanes["proposal"], start)
    in_window = [r for r in attempt_runs if start <= parse_time(r["created_at"]) <= now]
    items = (
        genesis_items(repo, token, in_window)
        if lanes["adapter"] == "genesis_matrix"
        else reverse_items(repo, token, in_window)
    )
    return {
        "schema": SCHEMA,
        "repo": repo,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "window_start": iso(start),
        "sampled_at": iso(now),
        "attempt_lane": {"workflow": lanes["attempt"], **summarize_runs(attempt_runs, start, now)},
        "proposal_lane": {
            "workflow": lanes["proposal"],
            **summarize_runs(proposal_runs, start, now),
        },
        "evidence": distinct_flow(items),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", ""))
    parser.add_argument("--start", required=True)
    parser.add_argument("--now", default="")
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    repo = next((k for k in LANES if k.lower() == args.repo.lower()), None)
    token = os.environ.get("GITHUB_TOKEN", "")
    if repo is None or not token:
        print("unknown repository or missing GITHUB_TOKEN", file=sys.stderr)
        return 2
    now = parse_time(args.now) if args.now else datetime.now(UTC)
    result = sample(repo, token, parse_time(args.start), now)
    with open(args.out, "w", encoding="utf-8") as handle:
        json.dump(result, handle, indent=2, sort_keys=True)
        handle.write("\n")
    print(json.dumps({k: result[k] for k in ("repo", "sampled_at", "evidence")}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
