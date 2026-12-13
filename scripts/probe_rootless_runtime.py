"""Probe actual cgroup v2 enforcement on the ephemeral rootless worker host."""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path
from typing import Any

_PROBE_SOURCE = (
    "from pathlib import Path; import json; "
    "names=('memory.max','cpu.max','pids.max'); "
    "print(json.dumps({name: Path('/sys/fs/cgroup', name).read_text().strip() "
    "for name in names}))"
)


def parse_cgroup_limits(document: dict[str, Any]) -> dict[str, int | float]:
    try:
        memory_max = int(document["memory.max"])
        cpu_quota, cpu_period = (
            int(value) for value in str(document["cpu.max"]).split()
        )
        pids_max = int(document["pids.max"])
    except (KeyError, TypeError, ValueError):
        raise ValueError("rootless worker did not expose numeric cgroup v2 limits") from None
    if memory_max <= 0 or memory_max > 256 * 1024 * 1024:
        raise ValueError("worker memory.max is missing or exceeds the 256 MiB policy")
    if cpu_period <= 0 or cpu_quota <= 0 or cpu_quota > cpu_period:
        raise ValueError("worker cpu.max is missing or exceeds the one-core policy")
    if pids_max <= 0 or pids_max > 32:
        raise ValueError("worker pids.max is missing or exceeds the 32-process policy")
    return {
        "memory_max_bytes": memory_max,
        "cpu_quota": cpu_quota,
        "cpu_period": cpu_period,
        "cpu_cores": cpu_quota / cpu_period,
        "pids_max": pids_max,
    }


def probe_rootless_limits(image: str, *, docker: str = "docker") -> dict[str, int | float]:
    if not (
        image.startswith("sha256:")
        or "@sha256:" in image
    ):
        raise ValueError("worker image must be pinned by an immutable SHA-256 digest")
    command = [
        docker, "run", "--rm", "--pull=never",
        "--network=none", "--read-only",
        "--user=65532:65532", "--cap-drop=ALL",
        "--security-opt=no-new-privileges:true",
        "--ipc=private", "--cgroupns=private",
        "--pids-limit=32", "--memory=256m", "--memory-swap=256m",
        "--cpus=1.0", "--workdir=/tmp",
        "--tmpfs=/tmp:rw,noexec,nosuid,nodev,size=16m",
        "--entrypoint=python", image, "-I", "-S", "-B", "-c", _PROBE_SOURCE,
    ]
    try:
        completed = subprocess.run(
            command, capture_output=True, text=True, timeout=20, check=False
        )
    except subprocess.TimeoutExpired:
        raise RuntimeError("rootless cgroup probe timed out") from None
    if completed.returncode != 0:
        diagnostic = completed.stderr.strip().splitlines()
        safe_detail = diagnostic[-1][:300] if diagnostic else "no diagnostic"
        raise RuntimeError(
            f"rootless cgroup probe failed with exit code {completed.returncode}: {safe_detail}"
        )
    if len(completed.stdout.encode("utf-8")) > 4096:
        raise RuntimeError("rootless cgroup probe output exceeded its bound")
    try:
        document = json.loads(completed.stdout)
    except json.JSONDecodeError:
        raise RuntimeError("rootless cgroup probe returned malformed JSON") from None
    if not isinstance(document, dict):
        raise RuntimeError("rootless cgroup probe response must be an object")
    return parse_cgroup_limits(document)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--image", required=True)
    parser.add_argument("--output", type=Path)
    arguments = parser.parse_args()
    evidence = probe_rootless_limits(arguments.image)
    rendered = json.dumps(evidence, sort_keys=True, indent=2)
    if arguments.output is not None:
        arguments.output.parent.mkdir(parents=True, exist_ok=True)
        arguments.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
