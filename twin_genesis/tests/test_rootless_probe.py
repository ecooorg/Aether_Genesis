from __future__ import annotations

from typing import Any

import pytest

from scripts.probe_rootless_runtime import parse_cgroup_limits


def _valid_runtime_document() -> dict[str, Any]:
    return {
        "cgroup": {
            "memory.max": "268435456",
            "cpu.max": "100000 100000",
            "pids.max": "32",
        },
        "cgroup.controllers": "cpu memory pids",
        "mounts": [
            {
                "mountpoint": "/",
                "filesystem": "overlay",
                "mount_options": ["ro", "relatime"],
                "super_options": ["ro"],
            },
            {
                "mountpoint": "/tmp",
                "filesystem": "tmpfs",
                "mount_options": ["rw", "noexec", "nosuid", "nodev"],
                "super_options": ["rw", "size=16384k"],
            },
            {
                "mountpoint": "/dev/shm",
                "filesystem": "tmpfs",
                "mount_options": ["rw", "nosuid", "nodev"],
                "super_options": ["rw", "size=16m"],
            },
        ],
        "io.max": "",
        "io.max_file_present": True,
    }


def test_runtime_probe_accepts_cgroup_and_writable_storage_limits() -> None:
    evidence = parse_cgroup_limits(_valid_runtime_document())
    assert evidence == {
        "memory_max_bytes": 268435456,
        "cpu_quota": 100000,
        "cpu_period": 100000,
        "cpu_cores": 1.0,
        "pids_max": 32,
        "root_read_only": True,
        "tmpfs_limit_bytes": 16 * 1024 * 1024,
        "shm_limit_bytes": 16 * 1024 * 1024,
        "io_max_file_present": True,
        "io_max_available": False,
        "io_max_throttling_configured": False,
    }


@pytest.mark.parametrize(
    "path,update",
    [
        ("memory.max", "max"),
        ("cpu.max", "max 100000"),
        ("pids.max", "max"),
        ("memory.max", "536870912"),
    ],
)
def test_runtime_probe_rejects_missing_or_excessive_cgroup_limits(path, update) -> None:
    document = _valid_runtime_document()
    document["cgroup"][path] = update
    with pytest.raises(ValueError):
        parse_cgroup_limits(document)


def test_runtime_probe_rejects_writable_root_filesystem() -> None:
    document = _valid_runtime_document()
    document["mounts"][0]["mount_options"] = ["rw"]
    with pytest.raises(ValueError, match="read-only"):
        parse_cgroup_limits(document)


@pytest.mark.parametrize(
    "mountpoint,filesystem,options",
    [
        ("/tmp", "overlay", ["rw", "size=16m"]),
        ("/tmp", "tmpfs", ["rw", "size=32m"]),
        ("/dev/shm", "overlay", ["rw", "size=16m"]),
        ("/dev/shm", "tmpfs", ["rw", "size=32m"]),
    ],
)
def test_runtime_probe_rejects_unbounded_or_non_tmpfs_writable_mounts(
    mountpoint, filesystem, options
) -> None:
    document = _valid_runtime_document()
    selected = next(item for item in document["mounts"] if item["mountpoint"] == mountpoint)
    selected["filesystem"] = filesystem
    selected["super_options"] = options
    with pytest.raises(ValueError):
        parse_cgroup_limits(document)


def test_runtime_probe_distinguishes_io_controller_from_throttling() -> None:
    document = _valid_runtime_document()
    document["cgroup.controllers"] = "cpu io memory pids"
    document["io.max"] = "8:0 rbps=max wbps=max riops=max wiops=max"
    evidence = parse_cgroup_limits(document)
    assert evidence["io_max_file_present"] is True
    assert evidence["io_max_available"] is True
    assert evidence["io_max_throttling_configured"] is False

    document["io.max"] = "8:0 rbps=1048576 wbps=max riops=max wiops=max"
    evidence = parse_cgroup_limits(document)
    assert evidence["io_max_throttling_configured"] is True
