from __future__ import annotations

import pytest

from scripts.probe_rootless_runtime import parse_cgroup_limits


def test_cgroup_probe_accepts_enforced_memory_cpu_and_pid_limits() -> None:
    evidence = parse_cgroup_limits({
        "memory.max": "268435456",
        "cpu.max": "100000 100000",
        "pids.max": "32",
    })
    assert evidence == {
        "memory_max_bytes": 268435456,
        "cpu_quota": 100000,
        "cpu_period": 100000,
        "cpu_cores": 1.0,
        "pids_max": 32,
    }


@pytest.mark.parametrize(
    "document",
    [
        {"memory.max": "max", "cpu.max": "100000 100000", "pids.max": "32"},
        {"memory.max": "268435456", "cpu.max": "max 100000", "pids.max": "32"},
        {"memory.max": "268435456", "cpu.max": "200000 100000", "pids.max": "32"},
        {"memory.max": "268435456", "cpu.max": "100000 100000", "pids.max": "max"},
        {"memory.max": "536870912", "cpu.max": "100000 100000", "pids.max": "32"},
    ],
)
def test_cgroup_probe_fails_closed_when_limits_are_missing_or_too_wide(document) -> None:
    with pytest.raises(ValueError):
        parse_cgroup_limits(document)
