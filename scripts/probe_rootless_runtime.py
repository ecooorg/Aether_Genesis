"""Probe actual cgroup and writable-storage enforcement on the rootless worker."""

from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path
from typing import Any

_PROBE_SOURCE = """
from pathlib import Path
import json

names = ("memory.max", "cpu.max", "pids.max")
cgroup = {
    name: Path("/sys/fs/cgroup", name).read_text().strip()
    for name in names
}
controllers = Path("/sys/fs/cgroup/cgroup.controllers").read_text().split()
mounts = []
for line in Path("/proc/self/mountinfo").read_text().splitlines():
    left, separator, right = line.partition(" - ")
    left_parts = left.split()
    right_parts = right.split()
    if not separator or len(left_parts) < 6 or len(right_parts) < 3:
        continue
    mountpoint = left_parts[4]
    if mountpoint in ("/", "/tmp", "/dev/shm"):
        mounts.append({
            "mountpoint": mountpoint,
            "filesystem": right_parts[0],
            "mount_options": left_parts[5].split(","),
            "super_options": right_parts[2].split(","),
        })
io_path = Path("/sys/fs/cgroup/io.max")
io_max = io_path.read_text().strip() if io_path.exists() else ""
print(json.dumps({
    "cgroup": cgroup,
    "cgroup.controllers": controllers,
    "mounts": mounts,
    "io.max": io_max,
    "io.max_file_present": io_path.exists(),
}))
"""


def _mount_size_bytes(options: list[Any]) -> int | None:
    for option in options:
        if not isinstance(option, str) or not option.startswith("size="):
            continue
        raw = option[5:].lower()
        multiplier = 1
        if raw.endswith("k"):
            multiplier, raw = 1024, raw[:-1]
        elif raw.endswith("m"):
            multiplier, raw = 1024**2, raw[:-1]
        elif raw.endswith("g"):
            multiplier, raw = 1024**3, raw[:-1]
        try:
            return int(raw) * multiplier
        except ValueError:
            return None
    return None


def parse_cgroup_limits(document: dict[str, Any]) -> dict[str, int | float | bool]:
    try:
        cgroup = document["cgroup"]
        memory_max = int(cgroup["memory.max"])
        cpu_quota, cpu_period = (int(value) for value in str(cgroup["cpu.max"]).split())
        pids_max = int(cgroup["pids.max"])
    except (KeyError, TypeError, ValueError):
        raise ValueError("rootless worker did not expose numeric cgroup v2 limits") from None
    if memory_max <= 0 or memory_max > 256 * 1024 * 1024:
        raise ValueError("worker memory.max is missing or exceeds the 256 MiB policy")
    if cpu_period <= 0 or cpu_quota <= 0 or cpu_quota > cpu_period:
        raise ValueError("worker cpu.max is missing or exceeds the one-core policy")
    if pids_max <= 0 or pids_max > 32:
        raise ValueError("worker pids.max is missing or exceeds the 32-process policy")

    mounts = document.get("mounts")
    if not isinstance(mounts, list):
        raise ValueError("worker mount policy evidence is missing")
    by_path = {mount.get("mountpoint"): mount for mount in mounts if isinstance(mount, dict)}
    root_mount = by_path.get("/")
    if not isinstance(root_mount, dict) or "ro" not in root_mount.get("mount_options", []):
        raise ValueError("worker root filesystem is not verified read-only")

    bounded_tmpfs: dict[str, int] = {}
    for mountpoint in ("/tmp", "/dev/shm"):
        mount = by_path.get(mountpoint)
        if not isinstance(mount, dict) or mount.get("filesystem") != "tmpfs":
            raise ValueError(f"worker {mountpoint} is not a tmpfs mount")
        size = _mount_size_bytes(mount.get("super_options", []))
        if size is None or size <= 0 or size > 16 * 1024 * 1024:
            raise ValueError(f"worker {mountpoint} exceeds the 16 MiB tmpfs policy")
        bounded_tmpfs[mountpoint] = size
    tmp_options = by_path["/tmp"].get("mount_options", [])
    if not {"noexec", "nosuid", "nodev"}.issubset(set(tmp_options)):
        raise ValueError("worker /tmp mount is missing noexec, nosuid or nodev")

    controllers = set(str(document.get("cgroup.controllers", "")).split())
    io_max = document.get("io.max")
    io_lines = io_max.splitlines() if isinstance(io_max, str) else []
    io_throttling_configured = any(
        value != "max"
        for line in io_lines
        for item in line.split()[1:]
        if "=" in item
        for value in [item.split("=", 1)[1]]
    )
    return {
        "memory_max_bytes": memory_max,
        "cpu_quota": cpu_quota,
        "cpu_period": cpu_period,
        "cpu_cores": cpu_quota / cpu_period,
        "pids_max": pids_max,
        "root_read_only": True,
        "tmpfs_limit_bytes": bounded_tmpfs["/tmp"],
        "shm_limit_bytes": bounded_tmpfs["/dev/shm"],
        "io_max_file_present": bool(document.get("io.max_file_present")),
        "io_max_available": "io" in controllers and bool(io_lines),
        "io_max_throttling_configured": io_throttling_configured,
    }


def probe_rootless_limits(image: str, *, docker: str = "docker") -> dict[str, int | float | bool]:
    if not (image.startswith("sha256:") or "@sha256:" in image):
        raise ValueError("worker image must be pinned by an immutable SHA-256 digest")
    command = [
        docker,
        "run",
        "--rm",
        "--pull=never",
        "--network=none",
        "--read-only",
        "--user=65532:65532",
        "--cap-drop=ALL",
        "--security-opt=no-new-privileges:true",
        "--ipc=private",
        "--cgroupns=private",
        "--shm-size=16m",
        "--pids-limit=32",
        "--memory=256m",
        "--memory-swap=256m",
        "--cpus=1.0",
        "--workdir=/tmp",
        "--tmpfs=/tmp:rw,noexec,nosuid,nodev,size=16m",
        "--entrypoint=python",
        image,
        "-I",
        "-S",
        "-B",
        "-c",
        _PROBE_SOURCE,
    ]
    try:
        completed = subprocess.run(command, capture_output=True, text=True, timeout=20, check=False)
    except subprocess.TimeoutExpired:
        raise RuntimeError("rootless runtime probe timed out") from None
    if completed.returncode != 0:
        diagnostic = completed.stderr.strip().splitlines()
        safe_detail = diagnostic[-1][:300] if diagnostic else "no diagnostic"
        raise RuntimeError(
            f"rootless runtime probe failed with exit code {completed.returncode}: {safe_detail}"
        )
    if len(completed.stdout.encode("utf-8")) > 8192:
        raise RuntimeError("rootless runtime probe output exceeded its bound")
    try:
        document = json.loads(completed.stdout)
    except json.JSONDecodeError:
        raise RuntimeError("rootless runtime probe returned malformed JSON") from None
    if not isinstance(document, dict):
        raise RuntimeError("rootless runtime probe response must be an object")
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
