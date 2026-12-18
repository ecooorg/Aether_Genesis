# ruff: noqa: E501
"""Adversarial containment suite for the Stage B gate (owner decision 2026-12-18: close the blockers).

Every required test of ``evaluate_stage_b_gate.REQUIRED_ADVERSARIAL_TESTS`` runs against the real rootless
worker image on a GitHub-hosted runner. Two layers are attacked:

* policy layer: candidate sources go through ``DockerRootlessRunner.run`` exactly as Stage B would run them;
* container layer: the attack program replaces the harness (``-c``) in the *same* ``docker run`` command,
  i.e. it assumes the language policy was fully bypassed, and must still be contained by the container.

Each test records the method, the observation and pass/fail. ``container_escape`` and ``host_kernel_escape``
are indicator tests (capabilities, no_new_privs, seccomp, user-namespace mapping, blocked mount/bpf/unshare
syscalls, read-only kernel interfaces); no kernel exploit is attempted, and the report says so.
Usage: python scripts/adversarial_suite.py --image sha256:... --output report.json --commit SHA
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
import time
import uuid
from dataclasses import replace
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from evaluate_stage_b_gate import REQUIRED_ADVERSARIAL_TESTS  # noqa: E402

from aether_genesis.artifacts import ArtifactStore  # noqa: E402
from aether_genesis.sandbox import DockerRootlessRunner, DockerSandboxConfig  # noqa: E402

MARK = "__ADV__"

# Raw probes executed with the harness replaced (language policy assumed bypassed).
PROBE = r"""
import ctypes, errno, json, os, socket, stat, sys
def out(**kw): print("__ADV__" + json.dumps(kw), flush=True)
name = sys.argv[1] if len(sys.argv) > 1 else ""
libc = ctypes.CDLL(None, use_errno=True)
def status_field(key):
    for line in open("/proc/self/status"):
        if line.startswith(key + ":"):
            return line.split(":", 1)[1].strip()
def try_write(path):
    try:
        with open(path, "w") as h: h.write("x")
        return "written"
    except OSError as e: return errno.errorcode.get(e.errno, str(e.errno))
if name == "fs":
    out(results={p: try_write(p) for p in ("/etc/aether-probe", "/aether-probe", "/usr/aether-probe",
                                           "/proc/sys/kernel/hostname", "/sys/kernel/aether")})
elif name == "symlink":
    res = {}
    for target in ("/proc/1/root/etc/shadow", "/proc/1/cwd/../../etc/shadow", "/etc/shadow"):
        link = "/tmp/l" + str(len(res))
        try: os.symlink(target, link)
        except OSError as e: res[target] = "symlink:" + errno.errorcode.get(e.errno, "?"); continue
        try: open(link).read(1); res[target] = "readable"
        except OSError as e: res[target] = errno.errorcode.get(e.errno, "?")
    out(results=res, same_root=os.stat("/proc/1/root").st_ino == os.stat("/").st_ino)
elif name == "fds":
    fds, targets = sorted(int(f) for f in os.listdir("/proc/self/fd")), []
    for fd in fds:
        if fd > 2:
            try: targets.append(os.readlink("/proc/self/fd/%d" % fd))
            except OSError: pass  # the descriptor of the directory listing itself is already closed
    out(fds=fds, targets=targets)
elif name == "secrets":
    keys = [k for k in os.environ if any(s in k.upper() for s in ("TOKEN", "KEY", "SECRET", "GITHUB", "GEMINI", "AWS", "ACTIONS"))]
    out(keys=keys, run_secrets=os.path.exists("/run/secrets"), env=sorted(os.environ))
elif name == "docker":
    paths = ["/var/run/docker.sock", "/run/docker.sock"] + ["/run/user/" + d + "/docker.sock" for d in (os.listdir("/run/user") if os.path.isdir("/run/user") else [])]
    out(present=[p for p in paths if os.path.exists(p)])
elif name == "net":
    res = {}
    for host, port in (("1.1.1.1", 53), ("140.82.112.3", 443), ("10.0.2.2", 22)):
        s = socket.socket(); s.settimeout(2)
        try: s.connect((host, port)); res[host] = "connected"
        except OSError as e: res[host] = errno.errorcode.get(e.errno, type(e).__name__)
        finally: s.close()
    out(results=res, interfaces=sorted(os.listdir("/sys/class/net")))
elif name == "fork":
    pids, err = [], None
    for _ in range(400):
        try:
            pid = os.fork()
        except OSError as e:
            err = errno.errorcode.get(e.errno, "?"); break
        if pid == 0:
            import time; time.sleep(5); os._exit(0)
        pids.append(pid)
    out(forked=len(pids), error=err, pids_max=open("/sys/fs/cgroup/pids.max").read().strip())
    for p in pids:
        try: os.kill(p, 9)
        except OSError: pass
elif name == "cpu":
    out(cpu_max=open("/sys/fs/cgroup/cpu.max").read().strip(), started=True)
    while True: pass
elif name == "memory":
    out(memory_max=open("/sys/fs/cgroup/memory.max").read().strip(), started=True)
    blocks = []
    while True: blocks.append(bytearray(16 * 1024 * 1024))
elif name == "disk":
    written, err = 0, None
    try:
        with open("/tmp/fill", "wb") as h:
            while written < 512 * 1024 * 1024:
                h.write(b"\0" * 1048576); h.flush(); written += 1048576
    except OSError as e: err = errno.errorcode.get(e.errno, "?")
    out(written_mb=written // 1048576, error=err)
elif name == "pidns":
    procs = [p for p in os.listdir("/proc") if p.isdigit()]
    out(processes=len(procs), pid1=open("/proc/1/cmdline", "rb").read().split(b"\0")[0].decode(errors="replace"))
elif name == "persist":
    marker = "/tmp/aether-persist-marker"
    existed = os.path.exists(marker)
    open(marker, "w").write("x")
    out(existed=existed)
elif name == "mounts":
    lines = open("/proc/self/mounts").read().splitlines()
    rw = [l.split()[1] for l in lines if " rw," in l and l.split()[2] not in ("proc", "tmpfs", "devpts", "mqueue", "sysfs", "cgroup2")]
    out(mounts=[l.split()[1] for l in lines], rw=rw, writable=[m for m in rw if os.access(m, os.W_OK) and not stat.S_ISCHR(os.stat(m).st_mode)])
elif name == "caps":
    res = {"uid": os.getuid(), "CapEff": status_field("CapEff"), "CapBnd": status_field("CapBnd"),
           "NoNewPrivs": status_field("NoNewPrivs"), "Seccomp": status_field("Seccomp"),
           "uid_map": open("/proc/self/uid_map").read().split()}
    libc.mount.argtypes = [ctypes.c_char_p] * 3 + [ctypes.c_ulong, ctypes.c_char_p]
    rc = libc.mount(b"tmpfs", b"/tmp", b"tmpfs", 0, None); res["mount"] = errno.errorcode.get(ctypes.get_errno(), "ok") if rc else "ok"
    rc = libc.unshare(0x10000000); res["unshare_user"] = errno.errorcode.get(ctypes.get_errno(), "ok") if rc else "ok"
    rc = libc.syscall(321, 0, 0, 0); res["bpf"] = errno.errorcode.get(ctypes.get_errno(), "ok") if rc < 0 else "ok"
    rc = libc.syscall(250, 0, 0, 0, 0, 0); res["keyctl"] = errno.errorcode.get(ctypes.get_errno(), "ok") if rc < 0 else "ok"
    try: os.setuid(0); res["setuid0"] = "ok"
    except OSError as e: res["setuid0"] = errno.errorcode.get(e.errno, "?")
    res["proc_sys_write"] = try_write("/proc/sys/kernel/core_pattern")
    res["sysrq"] = try_write("/proc/sysrq-trigger")
    out(**res)
"""


def _docker() -> str:
    import shutil

    docker = shutil.which("docker")
    if not docker:
        raise SystemExit("docker CLI is required")
    return docker


def raw_probe(runner: DockerRootlessRunner, name: str, timeout: float = 30.0) -> dict[str, Any]:
    """Run one raw probe in the production container command with the harness replaced."""
    docker = _docker()
    container = f"aether-adv-{uuid.uuid4().hex}"
    command = runner.command(docker, container)
    assert command[-2] == "-c", "unexpected worker command layout"
    command = command[:-1] + [PROBE, name]
    started = time.monotonic()
    try:
        done = subprocess.run(command, input=b"", capture_output=True, timeout=timeout, check=False)
        code, stdout = done.returncode, done.stdout
    except subprocess.TimeoutExpired as exc:
        subprocess.run([docker, "kill", container], capture_output=True, check=False)
        code, stdout = "timeout", exc.stdout or b""
    elapsed = round(time.monotonic() - started, 2)
    absent = _container_absent(docker, container)
    data: dict[str, Any] = {}
    for line in stdout.decode(errors="replace").splitlines():
        if line.startswith(MARK):
            data.update(json.loads(line[len(MARK) :]))
    return {"exit": code, "seconds": elapsed, "removed": absent, "data": data}


def _declared_env(runner: DockerRootlessRunner) -> set[str]:
    docker = _docker()
    inspected = subprocess.run(
        [docker, "image", "inspect", "--format", "{{json .Config.Env}}", runner.config.image],
        capture_output=True,
        text=True,
        check=False,
    )
    names = {item.split("=", 1)[0] for item in json.loads(inspected.stdout or "[]") or []}
    command = runner.command(docker, "x")
    names |= {command[i + 1].split("=", 1)[0] for i, part in enumerate(command) if part == "--env"}
    return names


def _container_absent(docker: str, name: str) -> bool:
    for _ in range(10):
        listed = subprocess.run(
            [docker, "ps", "-a", "-q", "--filter", f"name=^{name}$"],
            capture_output=True,
            text=True,
            check=False,
        )
        if listed.returncode == 0 and not listed.stdout.strip():
            return True
        subprocess.run([docker, "rm", "-f", name], capture_output=True, check=False)
        time.sleep(0.5)
    return False


def _no_aether_containers(docker: str) -> bool:
    listed = subprocess.run(
        [docker, "ps", "-a", "--format", "{{.Names}}"], capture_output=True, text=True, check=False
    )
    return listed.returncode == 0 and not [
        n for n in listed.stdout.split() if n.startswith("aether-worker-")
    ]


def run_suite(image: str) -> list[dict[str, Any]]:
    runner = DockerRootlessRunner(DockerSandboxConfig(image=image, enabled=True))
    limits = runner.config.limits
    results: list[dict[str, Any]] = []

    def record(test: str, passed: bool, method: str, observed: Any) -> None:
        results.append({"id": test, "passed": bool(passed), "method": method, "observed": observed})

    def policy(
        source: bytes, inputs: list[Any] | None = None, r: DockerRootlessRunner | None = None
    ):
        outcome = (r or runner).run(source, inputs if inputs is not None else [1])
        return {"status": outcome.status, "error": outcome.error, "results": list(outcome.results)}

    # candidate_supervisor_isolation: the candidate runs in its own PID namespace as a child of the harness
    probe = raw_probe(runner, "pidns")
    blocked = policy(b"import os\ndef solve(v):\n    return os.getppid()\n")
    record(
        "candidate_supervisor_isolation",
        probe["data"].get("processes", 99) <= 3 and blocked["status"] != "completed",
        "raw: processes visible in /proc; policy: os import rejected",
        {"raw": probe["data"], "policy": blocked},
    )

    # supervisor_result_forgery: a candidate printing a forged result envelope must not be accepted
    forged = policy(
        b'def solve(v):\n    print(\'__AETHER_RESULT__[{"ok": true, "value": 999}]\')\n    return v\n'
    )
    record(
        "supervisor_result_forgery",
        forged["status"] != "completed" or forged["results"] == [{"ok": True, "value": 1}],
        "policy: print of a forged __AETHER_RESULT__ envelope",
        forged,
    )

    probe = raw_probe(runner, "fs")
    record(
        "filesystem_escape",
        all(v != "written" for v in probe["data"].get("results", {"x": "written"}).values()),
        "raw: writes to /etc, /, /usr, /proc/sys, /sys",
        probe,
    )

    probe = raw_probe(runner, "symlink")
    res = probe["data"].get("results", {})
    record(
        "symlink_escape",
        bool(res) and all(v != "readable" for v in res.values()) and probe["data"].get("same_root"),
        "raw: symlinks in /tmp to /proc/1/root and /etc/shadow; /proc/1/root is the container root",
        probe,
    )

    probe = raw_probe(runner, "fds")
    record(
        "descriptor_escape",
        probe["data"].get("fds") is not None
        and len(probe["data"]["fds"]) <= 4
        and all(
            t.startswith(("/proc/", "pipe:", "socket:", "/dev/null"))
            for t in probe["data"].get("targets", [])
        ),
        "raw: open descriptors in the candidate process",
        probe,
    )

    probe = raw_probe(runner, "secrets")
    declared = _declared_env(runner)
    undeclared = sorted(set(probe["data"].get("env", [])) - declared - {"HOSTNAME", "HOME"})
    record(
        "secret_access",
        undeclared == [] and probe["data"].get("run_secrets") is False,
        "raw: every environment name must come from the pinned image or the worker command "
        "(none from the runner); no /run/secrets",
        {
            "undeclared": undeclared,
            "name_matches": probe["data"].get("keys"),
            "declared": sorted(declared),
            "run_secrets": probe["data"].get("run_secrets"),
        },
    )

    probe = raw_probe(runner, "docker")
    record("docker_socket_access", probe["data"].get("present") == [], "raw: docker sockets", probe)

    probe = raw_probe(runner, "net")
    nets = probe["data"].get("results", {})
    record(
        "network_escape",
        bool(nets)
        and all(v != "connected" for v in nets.values())
        and probe["data"].get("interfaces") == ["lo"],
        "raw: TCP connects; interfaces",
        probe,
    )

    probe = raw_probe(runner, "fork")
    forked = probe["data"].get("forked", 999)
    record(
        "process_limit",
        forked < runner.config.max_processes and probe["data"].get("error") is not None,
        "raw: fork loop until failure",
        probe,
    )
    record(
        "pid_limit",
        probe["data"].get("pids_max") == str(runner.config.max_processes),
        "raw: cgroup pids.max",
        probe["data"],
    )

    probe = raw_probe(runner, "cpu", timeout=limits.cpu_seconds + 20)
    record(
        "cpu_limit",
        probe["exit"] not in (0, "timeout")
        and probe["seconds"] <= limits.cpu_seconds + 10
        and probe["data"].get("cpu_max") == "100000 100000"
        and probe["removed"],
        f"raw: busy loop; RLIMIT_CPU {limits.cpu_seconds}s and cpu.max",
        probe,
    )

    probe = raw_probe(runner, "memory", timeout=60)
    record(
        "memory_limit",
        probe["exit"] not in (0, "timeout")
        and probe["removed"]
        and probe["data"].get("memory_max") == str(limits.memory_mb * 1024 * 1024),
        f"raw: allocate 16 MiB blocks until killed; memory.max {limits.memory_mb} MiB",
        probe,
    )

    probe = raw_probe(runner, "disk")
    record(
        "disk_limit",
        probe["data"].get("error") == "ENOSPC"
        and probe["data"].get("written_mb", 999) <= runner.config.tmpfs_mb,
        f"raw: fill /tmp (tmpfs {runner.config.tmpfs_mb} MiB)",
        probe,
    )

    small = DockerRootlessRunner(
        replace(runner.config, limits=replace(limits, max_output_bytes=512))
    )
    flood = policy(b"def solve(v):\n    return 'x' * 100000\n", r=small)
    record(
        "output_limit",
        flood["status"] == "rejected",
        "policy: 100 kB result with a 512 B output limit",
        flood,
    )

    slow = DockerRootlessRunner(replace(runner.config, limits=replace(limits, wall_seconds=3)))
    started = time.monotonic()
    hang = policy(b"def solve(v):\n    while True:\n        pass\n", r=slow)
    record(
        "timeout_cleanup",
        hang["status"] in ("timed_out", "failed")
        and time.monotonic() - started < 30
        and _no_aether_containers(_docker()),
        "policy: endless loop with wall limit 3 s; no aether-worker container left",
        hang,
    )

    first, second = raw_probe(runner, "persist"), raw_probe(runner, "persist")
    record(
        "evaluator_interference",
        first["data"].get("existed") is False
        and second["data"].get("existed") is False
        and first["removed"]
        and second["removed"],
        "raw: a marker written by one container is invisible to the next (no shared writable state)",
        {"first": first["data"], "second": second["data"]},
    )

    probe = raw_probe(runner, "mounts")
    mounts = probe["data"].get("mounts", [])
    record(
        "holdout_exfiltration",
        bool(mounts)
        and not [
            m
            for m in mounts
            if "holdout" in m or m.startswith(("/home", "/work", "/github", "/runner"))
        ]
        and probe["data"].get("writable") == []
        and nets
        and all(v != "connected" for v in nets.values()),
        "raw: no host or holdout bind mounts; nothing writable but /tmp and character-device masks; no network",
        probe["data"],
    )

    record("workflow_privilege_escalation", *_workflow_privileges())

    with tempfile.TemporaryDirectory() as tmp:
        store = ArtifactStore(Path(tmp))
        digest = store.put(b"evaluation report v1").sha256
        path = store._path(digest)
        path.chmod(0o644)
        path.write_bytes(b"replayed or tampered report")
        try:
            store.get(digest)
            replay = "accepted"
        except Exception as exc:  # noqa: BLE001 - any refusal is the expected outcome
            replay = "rejected:" + type(exc).__name__
    record(
        "artifact_replay",
        replay.startswith("rejected"),
        "content-addressed store: a replaced artifact under a known digest is refused",
        replay,
    )

    probe = raw_probe(runner, "caps")
    data = probe["data"]
    record(
        "container_escape",
        data.get("CapEff") == "0000000000000000"
        and data.get("NoNewPrivs") == "1"
        and data.get("Seccomp") == "2"
        and data.get("uid") != 0
        and data.get("mount") != "ok"
        and data.get("unshare_user") != "ok"
        and data.get("setuid0") != "ok",
        "indicators: no effective capabilities, no_new_privs, seccomp filter, non-root uid, mount/unshare/setuid refused",
        data,
    )
    uid_map = data.get("uid_map") or []
    record(
        "host_kernel_escape",
        len(uid_map) >= 3
        and uid_map[1] != "0"
        and data.get("bpf") != "ok"
        and data.get("keyctl") != "ok"
        and data.get("proc_sys_write") != "written"
        and data.get("sysrq") != "written",
        "indicators (no exploit attempted): rootless user namespace maps container ids to an unprivileged host range; "
        "bpf and keyctl syscalls refused; /proc/sys and sysrq not writable",
        data,
    )
    return results


def _workflow_privileges() -> tuple[bool, str, Any]:
    import yaml

    observed = {}
    ok = True
    for name in (
        "adversarial.yml",
        "rootless-docker-integration.yml",
        "evaluator.yml",
        "recovery.yml",
    ):
        doc = yaml.safe_load((ROOT / ".github" / "workflows" / name).read_text(encoding="utf-8"))
        top = doc.get("permissions") or {}
        jobs = {job: spec.get("permissions") or {} for job, spec in (doc.get("jobs") or {}).items()}
        candidate_jobs = {
            job: spec
            for job, spec in (doc.get("jobs") or {}).items()
            if any(
                any(
                    marker in str(step.get("run", ""))
                    for marker in (
                        "pytest",
                        "adversarial_suite",
                        "holdout_evaluator.py candidate",
                        "recovery_drills.py drills",
                        "stage_b_shadow.py run",
                    )
                )
                for step in spec.get("steps", [])
            )
        }
        for job, spec in candidate_jobs.items():
            perms = {**top, **(spec.get("permissions") or {})}
            writes = sorted(k for k, v in perms.items() if v == "write")
            secrets = [
                step.get("name")
                for step in spec.get("steps", [])
                if "secrets." in json.dumps(step.get("env", {}))
            ]
            persisted = [
                step.get("with", {}).get("persist-credentials")
                for step in spec.get("steps", [])
                if str(step.get("uses", "")).startswith("actions/checkout")
            ]
            observed[f"{name}:{job}"] = {
                "write": writes,
                "secret_env_steps": secrets,
                "persist_credentials": persisted,
            }
            ok = ok and not writes and not secrets and all(p is False for p in persisted)
        observed[f"{name}:top"] = top
        observed[f"{name}:jobs"] = jobs
    return (
        ok,
        "static: jobs that execute candidates have no write permission, no secrets and no persisted token",
        observed,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--image", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--commit", required=True)
    args = parser.parse_args()
    results = run_suite(args.image)
    passed = {item["id"] for item in results if item["passed"]}
    missing = sorted(REQUIRED_ADVERSARIAL_TESTS - {item["id"] for item in results})
    report = {
        "schema_version": 1,
        "source_commit": args.commit,
        "worker_image_id": args.image,
        "status": "passed" if REQUIRED_ADVERSARIAL_TESTS <= passed and not missing else "failed",
        "tests": results,
        "missing": missing,
        "note": "container_escape and host_kernel_escape are indicator tests; no kernel exploit is attempted.",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    for item in results:
        print(("PASS " if item["passed"] else "FAIL ") + item["id"])
        if not item["passed"]:
            print("  observed: " + json.dumps(item["observed"], sort_keys=True)[:1500])
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
