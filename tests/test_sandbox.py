from __future__ import annotations

import pytest

from aether_genesis.sandbox import DockerRootlessRunner, DockerSandboxConfig


def test_container_image_must_be_pinned_by_digest() -> None:
    with pytest.raises(ValueError, match="immutable sha256 digest"):
        DockerSandboxConfig(image="python:3.12-slim")


def test_rootless_container_command_is_fail_closed() -> None:
    runner = DockerRootlessRunner(
        DockerSandboxConfig(
            image="registry.example/research/python@sha256:" + "a" * 64,
            enabled=True,
        )
    )
    command = runner.command("docker", "aether-test-worker")
    required = [
        "--pull=never",
        "--network=none",
        "--read-only",
        "--cap-drop=ALL",
        "--security-opt=no-new-privileges:true",
        "--pids-limit",
        "--memory",
        "--memory-swap",
        "--user",
        "65532:65532",
    ]
    for option in required:
        assert option in command
    assert "aether-test-worker" in command
    assert runner.config.image in command
    assert not any(item.startswith("--volume") or item == "-v" for item in command)


def test_container_runner_is_disabled_by_default() -> None:
    runner = DockerRootlessRunner(
        DockerSandboxConfig(image="registry.example/research/python@sha256:" + "b" * 64)
    )
    result = runner.run(b"def solve(value): return value\n", [1])
    assert result.status == "disabled"



def test_enabled_runner_fails_closed_without_docker(monkeypatch) -> None:
    runner = DockerRootlessRunner(
        DockerSandboxConfig(
            image="registry.example/research/python@sha256:" + "d" * 64,
            enabled=True,
        )
    )
    monkeypatch.setattr(runner, "_docker", lambda: None)
    result = runner.run(b"def solve(value): return value\n", [1])
    assert result.status == "blocked"
    assert "Docker CLI" in (result.error or "")



def test_real_rootless_docker_worker_when_configured() -> None:
    import os

    image = os.environ.get("AETHER_ROOTLESS_DOCKER_IMAGE")
    if not image:
        pytest.skip("AETHER_ROOTLESS_DOCKER_IMAGE is not configured for this runner")
    runner = DockerRootlessRunner(
        DockerSandboxConfig(
            image=image,
            enabled=True,
        )
    )
    attestation = runner.attestation()
    assert attestation.daemon_mode == "rootless"
    result = runner.run(b"def solve(value): return value + 1\n", [1])
    assert result.status == "completed"
    assert result.results[0]["value"] == 2
