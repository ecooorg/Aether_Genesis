# ruff: noqa: E501
"""Recovery drills for the Stage B gate (owner decision 2026-12-18: close the blockers).

Runs the six drills of ``evaluate_stage_b_gate.REQUIRED_RECOVERY_DRILLS`` on GitHub-hosted runners against the
real evidence ledger (SQLite, hash chain), the content-addressed artifact store and the rootless Docker worker:

* ``drills``  (machine A, rootless Docker): daemon_restart, power_loss (SIGKILL during ledger writes),
  sqlite_corruption (damage, detection, restore from an online backup), disk_full (a 256 KiB tmpfs),
  artifact_store_damage (tamper, detection, restore); it also seeds the state and exports a ledger checkpoint.
* ``restore`` (machine B, a fresh runner VM): clean_machine_restore from the uploaded state, verified against the
  checkpoint (which the workflow signs, anchoring it in the public Sigstore log), then resumes by appending.
* ``merge``: one recovery report for the commit; status "passed" only if every drill passed.
"""

from __future__ import annotations

import argparse
import errno
import json
import os
import shutil
import signal
import sqlite3
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from evaluate_stage_b_gate import REQUIRED_RECOVERY_DRILLS  # noqa: E402

from aether_genesis.artifacts import ArtifactStore  # noqa: E402
from aether_genesis.contracts import ResearchEvent  # noqa: E402
from aether_genesis.evidence import EvidenceLedger  # noqa: E402

WRITER = r"""
import sys
sys.path.insert(0, sys.argv[2])
from aether_genesis.contracts import ResearchEvent
from aether_genesis.evidence import EvidenceLedger
ledger = EvidenceLedger(sys.argv[1])
i = 0
while True:
    ledger.append(ResearchEvent(event_type="drill.power_loss", payload={"i": i, "pad": "x" * 2048}))
    i += 1
"""


def _integrity(path: Path) -> str:
    try:
        with sqlite3.connect(path) as connection:
            return str(connection.execute("PRAGMA integrity_check").fetchone()[0])
    except sqlite3.DatabaseError as exc:
        return "error:" + type(exc).__name__


def _seed(state: Path) -> dict[str, Any]:
    state.mkdir(parents=True, exist_ok=True)
    ledger = EvidenceLedger(state / "evidence.sqlite3")
    store = ArtifactStore(state / "artifacts")
    digests = []
    for index in range(20):
        ref = store.put(f"drill artifact {index}".encode())
        digests.append(ref.sha256)
        ledger.append(
            ResearchEvent(event_type="artifact.registered", payload={"artifact_sha256": ref.sha256})
        )
    with sqlite3.connect(state / "evidence.sqlite3") as connection:
        connection.execute("PRAGMA wal_checkpoint(TRUNCATE)")
    ledger.export_checkpoint(state / "checkpoint.json")
    (state / "artifacts.json").write_text(json.dumps(digests) + "\n", encoding="utf-8")
    return {"events": len(ledger.events()), "artifacts": len(digests)}


def drill_daemon_restart(image: str, restart: str) -> dict[str, Any]:
    from aether_genesis.sandbox import DockerRootlessRunner, DockerSandboxConfig

    runner = DockerRootlessRunner(DockerSandboxConfig(image=image, enabled=True))
    source = b"def solve(value): return value + 1\n"
    before = runner.run(source, [1])
    restarted = subprocess.run(
        ["bash", "-c", restart], capture_output=True, text=True, timeout=180, check=False
    )
    ready = False
    for _ in range(60):
        if subprocess.run(["docker", "info"], capture_output=True, check=False).returncode == 0:
            ready = True
            break
        time.sleep(2)
    after = runner.run(source, [41])
    leftovers = subprocess.run(
        ["docker", "ps", "-a", "--format", "{{.Names}}"],
        capture_output=True,
        text=True,
        check=False,
    ).stdout.split()
    observed = {
        "before": before.status,
        "restart_exit": restarted.returncode,
        "ready": ready,
        "after": after.status,
        "after_value": list(after.results),
        "leftover_workers": [n for n in leftovers if n.startswith("aether-worker-")],
    }
    passed = (
        before.status == "completed"
        and restarted.returncode == 0
        and ready
        and after.status == "completed"
        and after.results[0].get("value") == 42
        and not observed["leftover_workers"]
    )
    return {
        "id": "daemon_restart",
        "passed": passed,
        "observed": observed,
        "method": "worker run, rootless daemon restart, worker run again; no worker container left behind",
    }


def drill_power_loss(work: Path) -> dict[str, Any]:
    db = work / "power" / "evidence.sqlite3"
    db.parent.mkdir(parents=True, exist_ok=True)
    EvidenceLedger(db)
    process = subprocess.Popen([sys.executable, "-c", WRITER, str(db), str(ROOT / "src")])
    time.sleep(3.0)
    os.kill(process.pid, signal.SIGKILL)
    process.wait(timeout=10)
    integrity = _integrity(db)
    ledger = EvidenceLedger(db)
    problems = ledger.verify()
    count = len(ledger.events())
    ledger.append(ResearchEvent(event_type="drill.resumed", payload={}))
    resumed = ledger.verify() == [] and len(ledger.events()) == count + 1
    passed = (
        process.returncode == -signal.SIGKILL
        and integrity == "ok"
        and problems == []
        and count > 0
        and resumed
    )
    return {
        "id": "power_loss",
        "passed": passed,
        "method": "SIGKILL of a process appending to the ledger, then integrity_check, hash-chain verify and resume",
        "observed": {
            "exit": process.returncode,
            "integrity": integrity,
            "problems": problems[:5],
            "events_survived": count,
            "resumed": resumed,
        },
    }


def drill_sqlite_corruption(state: Path, work: Path) -> dict[str, Any]:
    source = state / "evidence.sqlite3"
    backup = work / "backup.sqlite3"
    with sqlite3.connect(source) as live, sqlite3.connect(backup) as copy:
        live.backup(copy)
    damaged = work / "damaged.sqlite3"
    shutil.copy2(source, damaged)
    data = bytearray(damaged.read_bytes())
    page = 4096
    for offset in range(page + 100, min(len(data), 3 * page), 7):
        data[offset] ^= 0x5A
    damaged.write_bytes(bytes(data))
    integrity = _integrity(damaged)
    try:
        problems = EvidenceLedger(damaged).verify()
        verify_error = None
    except Exception as exc:  # noqa: BLE001 - any refusal counts as detection
        problems, verify_error = ["raised"], type(exc).__name__
    detected = integrity != "ok" or bool(problems)
    restored = work / "restored.sqlite3"
    shutil.copy2(backup, restored)
    restored_ledger = EvidenceLedger(restored)
    restored_ok = (
        _integrity(restored) == "ok"
        and restored_ledger.verify() == []
        and restored_ledger.verify_against_checkpoint(state / "checkpoint.json") == []
    )
    return {
        "id": "sqlite_corruption",
        "passed": detected and restored_ok,
        "method": "flip bytes in ledger pages, require detection, restore from an online SQLite backup and verify against the checkpoint",
        "observed": {
            "integrity_after_damage": integrity[:200],
            "verify_problems": problems[:3],
            "verify_error": verify_error,
            "detected": detected,
            "restored_ok": restored_ok,
        },
    }


def drill_disk_full(small: Path) -> dict[str, Any]:
    store = ArtifactStore(small / "artifacts")
    ledger = EvidenceLedger(small / "evidence.sqlite3")
    stored, error = [], None
    for index in range(10_000):
        try:
            ref = store.put(os.urandom(16384) + str(index).encode())
            ledger.append(
                ResearchEvent(
                    event_type="artifact.registered", payload={"artifact_sha256": ref.sha256}
                )
            )
            stored.append(ref.sha256)
        except (OSError, sqlite3.OperationalError) as exc:
            error = errno.errorcode.get(getattr(exc, "errno", None) or 0) or str(exc)[:80]
            break
    leftovers = [p.name for p in (small / "artifacts").rglob(".artifact-*")]
    intact = all(store.verify(digest) for digest in stored)
    integrity = _integrity(small / "evidence.sqlite3")
    try:
        chain = EvidenceLedger(small / "evidence.sqlite3").verify()
    except Exception as exc:  # noqa: BLE001
        chain = ["raised:" + type(exc).__name__]
    passed = (
        error is not None
        and bool(stored)
        and intact
        and not leftovers
        and integrity == "ok"
        and chain == []
    )
    return {
        "id": "disk_full",
        "passed": passed,
        "method": "fill a 256 KiB tmpfs with artifacts and ledger events until the write fails",
        "observed": {
            "stored": len(stored),
            "error": error,
            "temp_leftovers": leftovers[:5],
            "artifacts_intact": intact,
            "integrity": integrity,
            "chain_problems": chain[:3],
        },
    }


def drill_artifact_damage(state: Path, work: Path) -> dict[str, Any]:
    digests = json.loads((state / "artifacts.json").read_text())
    backup = work / "artifacts-backup"
    shutil.copytree(state / "artifacts", backup)
    store = ArtifactStore(state / "artifacts")
    victim = digests[3]
    path = store._path(victim)
    path.chmod(0o644)
    path.write_bytes(b"damaged")
    detected = store.verify(victim) is False
    try:
        store.get(victim)
        refused = False
    except ValueError:
        refused = True
    shutil.copy2(ArtifactStore(backup)._path(victim), path)
    restored = all(store.verify(digest) for digest in digests)
    return {
        "id": "artifact_store_damage",
        "passed": detected and refused and restored,
        "method": "overwrite one stored artifact, require verify()/get() to refuse it, restore from a backup copy",
        "observed": {
            "detected": detected,
            "get_refused": refused,
            "all_verified_after_restore": restored,
        },
    }


def drill_clean_restore(state: Path) -> dict[str, Any]:
    ledger = EvidenceLedger(state / "evidence.sqlite3")
    store = ArtifactStore(state / "artifacts")
    digests = json.loads((state / "artifacts.json").read_text())
    chain = ledger.verify()
    against = ledger.verify_against_checkpoint(state / "checkpoint.json")
    artifacts_ok = all(store.verify(digest) for digest in digests)
    before = len(ledger.events())
    ledger.append(
        ResearchEvent(event_type="restore.resumed", payload={"host": os.uname().nodename})
    )
    resumed = ledger.verify() == [] and len(ledger.events()) == before + 1
    return {
        "id": "clean_machine_restore",
        "passed": chain == [] and against == [] and artifacts_ok and resumed,
        "method": "fresh runner VM: verify the uploaded ledger against the signed checkpoint and every artifact digest, then resume",
        "observed": {
            "chain_problems": chain[:3],
            "checkpoint_problems": against[:3],
            "artifacts_ok": artifacts_ok,
            "events": before,
            "resumed": resumed,
            "host": os.uname().nodename,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="mode", required=True)
    d = sub.add_parser("drills")
    d.add_argument("--state", type=Path, required=True)
    d.add_argument("--work", type=Path, required=True)
    d.add_argument("--small", type=Path, required=True)
    d.add_argument("--image", required=True)
    d.add_argument("--restart", required=True)
    d.add_argument("--output", type=Path, required=True)
    r = sub.add_parser("restore")
    r.add_argument("--state", type=Path, required=True)
    r.add_argument("--output", type=Path, required=True)
    m = sub.add_parser("merge")
    m.add_argument("--parts", type=Path, nargs="+", required=True)
    m.add_argument("--commit", required=True)
    m.add_argument("--checkpoint-sha256", required=True)
    m.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.mode == "drills":
        args.work.mkdir(parents=True, exist_ok=True)
        seeded = _seed(args.state)
        results = [
            drill_power_loss(args.work),
            drill_sqlite_corruption(args.state, args.work),
            drill_disk_full(args.small),
            drill_artifact_damage(args.state, args.work),
            drill_daemon_restart(args.image, args.restart),
        ]
        payload = {"seeded": seeded, "drills": results}
    elif args.mode == "restore":
        payload = {"drills": [drill_clean_restore(args.state)]}
    else:
        drills = [item for part in args.parts for item in json.loads(part.read_text())["drills"]]
        passed = {item["id"] for item in drills if item["passed"]}
        payload = {
            "schema_version": 1,
            "source_commit": args.commit,
            "checkpoint_sha256": args.checkpoint_sha256,
            "status": "passed" if REQUIRED_RECOVERY_DRILLS <= passed else "failed",
            "missing": sorted(REQUIRED_RECOVERY_DRILLS - passed),
            "drills": drills,
        }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    for item in payload["drills"]:
        print(("PASS " if item["passed"] else "FAIL ") + item["id"])
        if not item["passed"]:
            print("  observed: " + json.dumps(item["observed"], sort_keys=True)[:1500])
    return 0 if all(item["passed"] for item in payload["drills"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
