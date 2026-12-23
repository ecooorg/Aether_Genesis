from __future__ import annotations

import hashlib

import pytest

from aether_genesis.artifacts import ArtifactStore
from aether_genesis.benchmark import TaskCase, TaskSuite
from aether_genesis.evaluation import EvaluationRequest
from aether_genesis.evolution import CandidateRun, RunnerLimits, WorkerCleanupError
from aether_genesis.holdout import EphemeralHoldoutStore
from aether_genesis.sandbox import (
    _EVALUATOR_SOURCE,
    DockerRootlessRunner,
    DockerSandboxConfig,
)


def test_container_image_must_be_pinned_by_digest() -> None:
    with pytest.raises(ValueError, match="immutable sha256 digest"):
        DockerSandboxConfig(image="python:3.12-slim")


def test_local_worker_image_id_is_an_immutable_digest() -> None:
    runner = DockerRootlessRunner(DockerSandboxConfig(image="sha256:" + "a" * 64, enabled=True))
    assert runner.config.image.startswith("sha256:")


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
        "--log-driver=json-file",
        "--log-opt",
        "max-size=1m",
        "--log-opt",
        "max-file=1",
        "--cap-drop=ALL",
        "--security-opt=no-new-privileges:true",
        "--pids-limit",
        "--memory",
        "--memory-swap",
        "--user",
        "65532:65532",
        "--ipc=private",
        "--cgroupns=private",
        "--shm-size=16m",
        "--tmpfs",
        "--ulimit",
    ]
    for option in required:
        assert option in command
    assert "aether-test-worker" in command
    assert runner.config.image in command
    assert not any(item.startswith("--security-opt=seccomp=") for item in command)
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


def _configured_rootless_runner(
    limits: RunnerLimits | None = None,
) -> DockerRootlessRunner:
    import os

    image = os.environ.get("AETHER_ROOTLESS_DOCKER_IMAGE")
    if not image:
        pytest.skip("AETHER_ROOTLESS_DOCKER_IMAGE is not configured for this runner")
    return DockerRootlessRunner(
        DockerSandboxConfig(
            image=image,
            enabled=True,
            limits=limits or RunnerLimits(),
        )
    )


def test_real_rootless_docker_worker_when_configured() -> None:
    runner = _configured_rootless_runner()
    attestation = runner.attestation()
    assert attestation.daemon_mode == "rootless"
    result = runner.run(b"def solve(value): return value + 1\n", [1])
    assert result.status == "completed", result.error
    assert result.results[0]["value"] == 2


@pytest.mark.parametrize(
    "source",
    [
        b"def solve(value): open('/tmp/blocked', 'w').write('x'); return value\n",
        b"def solve(value): open('/etc/passwd').read(); return value\n",
        b"import socket\ndef solve(value): return value\n",
        b"import subprocess\ndef solve(value): return value\n",
    ],
    ids=["filesystem-write", "host-file-read", "socket", "subprocess"],
)
def test_real_rootless_worker_rejects_restricted_operations(source: bytes) -> None:
    result = _configured_rootless_runner().run(source, [1])
    assert result.status == "failed", result.error
    assert result.results == ()
    assert result.error == "container exited with code 1"


def test_real_rootless_worker_enforces_output_file_limit() -> None:
    runner = _configured_rootless_runner(RunnerLimits(max_output_bytes=512))
    source = b"def solve(value): return 'x' * 4096\n"
    result = runner.run(source, [1])
    assert result.status == "rejected"
    assert result.error == "container output exceeds size limit"


def test_runner_factory_requires_explicit_backend_and_pinned_image() -> None:
    from aether_genesis.config import Settings
    from aether_genesis.sandbox import build_candidate_runner

    with pytest.raises(ValueError, match="sandbox_backend"):
        build_candidate_runner(Settings())
    with pytest.raises(ValueError, match="image"):
        build_candidate_runner(Settings(sandbox_backend="docker-rootless"))
    runner = build_candidate_runner(
        Settings(
            sandbox_backend="docker-rootless",
            candidate_execution_enabled=True,
        ),
        worker_image="registry.example/python@sha256:" + "e" * 64,
    )
    assert runner.config.enabled is True


def test_container_policy_has_no_privileged_mount_or_secret_injection() -> None:
    runner = DockerRootlessRunner(
        DockerSandboxConfig(
            image="registry.example/research/python@sha256:" + "c" * 64,
            enabled=True,
        )
    )
    command = runner.command("docker", "worker")
    forbidden = {
        "--privileged",
        "--mount",
        "--volume",
        "-v",
        "--env-file",
        "--network=host",
    }
    assert forbidden.isdisjoint(command)
    assert command.count("--env") == 1
    assert "PYTHONIOENCODING=utf-8" in command
    assert "HOME=" not in " ".join(command)
    tmpfs = command[command.index("--tmpfs") + 1]
    assert "noexec" in tmpfs
    assert "nosuid" in tmpfs
    assert "nodev" in tmpfs


def test_rootless_daemon_detection_fails_closed(monkeypatch) -> None:
    from types import SimpleNamespace

    runner = DockerRootlessRunner(
        DockerSandboxConfig(
            image="registry.example/research/python@sha256:" + "f" * 64,
            enabled=True,
        )
    )
    monkeypatch.setattr(
        "aether_genesis.sandbox.subprocess.run",
        lambda *args, **kwargs: SimpleNamespace(
            stdout='["name=rootless","name=seccomp,profile=builtin"]'
        ),
    )
    assert runner._rootless_daemon("docker")
    monkeypatch.setattr(
        "aether_genesis.sandbox.subprocess.run",
        lambda *args, **kwargs: SimpleNamespace(stdout='["name=seccomp"]'),
    )
    assert not runner._rootless_daemon("docker")


def test_non_linux_host_is_rejected_before_docker_access(monkeypatch) -> None:
    runner = DockerRootlessRunner(
        DockerSandboxConfig(
            image="registry.example/research/python@sha256:" + "9" * 64,
            enabled=True,
        )
    )
    monkeypatch.setattr("aether_genesis.sandbox.sys_platform_linux", lambda: False)
    monkeypatch.setattr(runner, "_docker", lambda: None)
    result = runner.run(b"def solve(value): return value\\n", [1])
    assert result.status == "blocked"
    assert "requires Linux" in (result.error or "")


def test_evaluator_program_is_inside_the_candidate_allowlisted_language() -> None:
    from aether_genesis.sandbox import _EVALUATOR_SOURCE
    from scripts.validate_gemini_candidate import _static_source_checks

    assert _static_source_checks(_EVALUATOR_SOURCE.decode("utf-8")) == []


def test_container_harness_uses_child_process_and_no_candidate_audit_hook() -> None:
    from aether_genesis.sandbox import _CONTAINER_HARNESS

    assert "candidate_child = r'''" in _CONTAINER_HARNESS
    assert "subprocess.run(" in _CONTAINER_HARNESS
    assert "ALLOWED_NODES" in _CONTAINER_HARNESS
    assert "SAFE_BUILTINS" in _CONTAINER_HARNESS
    assert "sys.addaudithook" not in _CONTAINER_HARNESS
    assert "exec(compile(tree" in _CONTAINER_HARNESS


def test_real_rootless_worker_rejects_forged_harness_envelope() -> None:
    source = b"import os\nos._exit(0)\ndef solve(value): return value\n"
    result = _configured_rootless_runner().run(source, [1])
    assert result.status == "failed"
    assert result.results == ()
    assert result.error == "container exited with code 1"


def test_evaluator_sends_one_case_per_fresh_worker(monkeypatch) -> None:
    import hashlib

    source = b"def solve(value): return value + 1\\n"
    digest = hashlib.sha256(source).hexdigest()
    runner = DockerRootlessRunner(
        DockerSandboxConfig(
            image="registry.example/research/python@sha256:" + "1" * 64,
            enabled=True,
            limits=RunnerLimits(wall_seconds=10, cpu_seconds=5),
        )
    )

    calls: list[tuple[int, bytes, list[object]]] = []

    def fake_run(self, candidate: bytes, inputs: list[object], *, seed: int = 0) -> CandidateRun:
        calls.append((self.config.worker_uid, candidate, inputs))
        if candidate == source:
            return CandidateRun(
                digest,
                "completed",
                ({"ok": True, "value": inputs[0] + 1},),
            )
        assert candidate == _EVALUATOR_SOURCE
        return CandidateRun(
            hashlib.sha256(candidate).hexdigest(),
            "completed",
            ({"ok": True, "value": True},),
        )

    monkeypatch.setattr(DockerRootlessRunner, "run", fake_run)
    suite = TaskSuite(
        "held-out",
        "v1",
        (TaskCase("case-a", 1, 2), TaskCase("case-b", 2, 3)),
        protected=True,
    )
    request = EvaluationRequest(digest, "held-out", "v1", 7, "v1", 10)
    report = runner.evaluate(request, suite, source)

    assert report.status == "passed"
    assert report.metrics["accuracy"] == 1.0
    assert [call[0] for call in calls] == [65532, 65533, 65532, 65533]
    assert calls[0][2] == [1]
    assert calls[1][2] == [{"ok": True, "expected_json": "2", "actual_json": "2"}]
    assert calls[2][2] == [2]
    assert calls[3][2] == [{"ok": True, "expected_json": "3", "actual_json": "3"}]


def test_evaluator_stops_after_worker_failure(monkeypatch) -> None:
    import hashlib

    source = b"def solve(value): return value + 1\\n"
    digest = hashlib.sha256(source).hexdigest()
    runner = DockerRootlessRunner(
        DockerSandboxConfig(
            image="registry.example/research/python@sha256:" + "2" * 64,
            enabled=True,
        )
    )
    calls: list[list[object]] = []

    def fake_run(self, candidate: bytes, inputs: list[object], *, seed: int = 0) -> CandidateRun:
        calls.append(inputs)
        return CandidateRun(digest, "timed_out", error="worker timeout")

    monkeypatch.setattr(DockerRootlessRunner, "run", fake_run)
    suite = TaskSuite(
        "held-out",
        "v1",
        (TaskCase("case-a", 1, 2), TaskCase("case-b", 2, 3)),
        protected=True,
    )
    request = EvaluationRequest(digest, "held-out", "v1", 7, "v1", 10)
    report = runner.evaluate(request, suite, source)

    assert report.status == "timed_out"
    assert calls == [[1]]


def test_real_rootless_evaluator_runs_suite_in_isolated_workers() -> None:
    import hashlib

    source = b"def solve(value): return value + 1\n"
    digest = hashlib.sha256(source).hexdigest()
    suite = TaskSuite(
        "worker-isolation",
        "v1",
        (TaskCase("first", 10, 11), TaskCase("second", 20, 21)),
        protected=True,
    )
    request = EvaluationRequest(digest, "worker-isolation", "v1", 11, "v1", 20)
    report = _configured_rootless_runner().evaluate(request, suite, source)

    assert report.status == "passed", report.failures
    assert report.metrics["accuracy"] == 1.0


def test_container_cleanup_requires_verified_absence(monkeypatch) -> None:
    from subprocess import CompletedProcess

    runner = DockerRootlessRunner(
        DockerSandboxConfig(image="registry.example/worker@sha256:" + "a" * 64)
    )
    responses = iter(
        [
            CompletedProcess(["docker", "rm"], 0, "", ""),
            CompletedProcess(["docker", "inspect"], 0, "[]", ""),
        ]
    )
    monkeypatch.setattr(
        "aether_genesis.sandbox.subprocess.run",
        lambda *args, **kwargs: next(responses),
    )

    with pytest.raises(WorkerCleanupError, match="still exists"):
        runner._remove_container_and_verify("docker", "aether-worker-test")


def test_container_cleanup_accepts_confirmed_absence(monkeypatch) -> None:
    from subprocess import CompletedProcess

    runner = DockerRootlessRunner(
        DockerSandboxConfig(image="registry.example/worker@sha256:" + "b" * 64)
    )
    responses = iter(
        [
            CompletedProcess(["docker", "rm"], 1, "", "Error: No such object: worker"),
            CompletedProcess(["docker", "inspect"], 1, "", "Error: No such object: worker"),
        ]
    )
    monkeypatch.setattr(
        "aether_genesis.sandbox.subprocess.run",
        lambda *args, **kwargs: next(responses),
    )

    runner._remove_container_and_verify("docker", "aether-worker-test")


def test_evaluator_runs_in_distinct_unprivileged_container(monkeypatch) -> None:
    import hashlib

    source = b"def solve(value): return value + 1\\n"
    digest = hashlib.sha256(source).hexdigest()
    runner = DockerRootlessRunner(
        DockerSandboxConfig(
            image="registry.example/worker@sha256:" + "a" * 64,
            enabled=True,
        )
    )
    calls: list[tuple[int, bytes, list[object]]] = []

    def fake_run(self, candidate: bytes, inputs: list[object], *, seed: int = 0) -> CandidateRun:
        calls.append((self.config.worker_uid, candidate, inputs))
        if candidate == source:
            return CandidateRun(digest, "completed", ({"ok": True, "value": 2},))
        assert candidate == _EVALUATOR_SOURCE
        return CandidateRun(
            hashlib.sha256(candidate).hexdigest(),
            "completed",
            ({"ok": True, "value": True},),
        )

    monkeypatch.setattr(DockerRootlessRunner, "run", fake_run)
    suite = TaskSuite("isolated-evaluator", "v1", (TaskCase("one", 1, 2),), protected=True)
    request = EvaluationRequest(digest, suite.suite_id, suite.version, 1, suite.version, 10)
    report = runner.evaluate(request, suite, source)

    assert report.status == "passed"
    assert report.evaluator_id == "genesis.docker-rootless-isolated-evaluator"
    assert [call[0] for call in calls] == [65532, 65533]
    assert calls[0][2] == [1]
    assert calls[1][2] == [{"ok": True, "expected_json": "2", "actual_json": "2"}]


def test_isolated_evaluator_failure_never_counts_as_a_pass(monkeypatch) -> None:
    import hashlib

    source = b"def solve(value): return value\\n"
    digest = hashlib.sha256(source).hexdigest()
    runner = DockerRootlessRunner(
        DockerSandboxConfig(
            image="registry.example/worker@sha256:" + "b" * 64,
            enabled=True,
        )
    )

    def fake_run(self, candidate: bytes, inputs: list[object], *, seed: int = 0) -> CandidateRun:
        if candidate == source:
            return CandidateRun(digest, "completed", ({"ok": True, "value": 1},))
        assert candidate == _EVALUATOR_SOURCE
        return CandidateRun(
            hashlib.sha256(candidate).hexdigest(), "failed", error="evaluator failed"
        )

    monkeypatch.setattr(DockerRootlessRunner, "run", fake_run)
    suite = TaskSuite("evaluator-failure", "v1", (TaskCase("one", 1, 1),), protected=True)
    request = EvaluationRequest(digest, suite.suite_id, suite.version, 1, suite.version, 10)
    report = runner.evaluate(request, suite, source)

    assert report.status == "failed"
    assert report.metrics["accuracy"] == 0.0


def test_worker_uid_must_be_non_root() -> None:
    with pytest.raises(ValueError, match="non-root UID"):
        DockerSandboxConfig(image="sha256:" + "a" * 64, worker_uid=0)


@pytest.mark.parametrize(
    "path",
    ["/var/run/docker.sock", "/proc/self/environ", "/run/secrets"],
    ids=["docker-socket", "process-environment", "runtime-secrets"],
)
def test_real_rootless_worker_rejects_control_plane_file_access(path: str) -> None:
    source = ("def solve(value):\n    return open(" + repr(path) + ", 'rb')\n").encode()
    result = _configured_rootless_runner().run(source, [None])
    assert result.status == "failed"
    assert result.error == "container exited with code 1"


def test_real_rootless_worker_rejects_environment_introspection() -> None:
    source = b"def solve(value):\n    return os.environ\n"
    result = _configured_rootless_runner().run(source, [None])
    assert result.status == "failed"
    assert result.error == "container exited with code 1"


def test_real_rootless_differential_holdout_end_to_end(tmp_path) -> None:
    runner = _configured_rootless_runner()
    parent_source = b"def solve(value): return value + 7\n"
    public_suite = TaskSuite(
        "integer-differential",
        "v1",
        (TaskCase("public-a", 1, 8), TaskCase("public-b", 2, 9)),
    )
    store = EphemeralHoldoutStore(ArtifactStore(tmp_path / "holdout"), runner)
    holdout = store.create(parent_source, public_suite, sample_count=4, seed=20261213)
    restored = store.load(holdout.artifact_sha256)
    assert restored.suite.digest == holdout.suite.digest

    request = EvaluationRequest(
        hashlib.sha256(parent_source).hexdigest(),
        holdout.suite.suite_id,
        holdout.suite.version,
        17,
        holdout.suite.version,
        60,
    )
    report = runner.evaluate(request, holdout.suite, parent_source)
    assert report.status == "passed"
    assert report.metrics["accuracy"] == 1.0


def test_evaluation_rejects_candidate_uid_shared_with_evaluator() -> None:
    runner = DockerRootlessRunner(
        DockerSandboxConfig(image="sha256:" + "d" * 64, enabled=True, worker_uid=65533)
    )
    source = b"def solve(value): return value\n"
    import hashlib

    suite = TaskSuite("uid-separation", "v1", (TaskCase("one", 1, 1),), protected=True)
    request = EvaluationRequest(
        hashlib.sha256(source).hexdigest(),
        suite.suite_id,
        suite.version,
        1,
        suite.version,
        5,
    )
    with pytest.raises(ValueError, match="distinct from evaluator UID"):
        runner.evaluate(request, suite, source)


def test_attestation_rejects_unobserved_or_mismatched_image(monkeypatch) -> None:
    import json
    from subprocess import CompletedProcess

    runner = DockerRootlessRunner(DockerSandboxConfig(image="sha256:" + "a" * 64, enabled=True))
    responses = iter(
        [
            CompletedProcess(
                ["docker", "info"],
                0,
                json.dumps(["name=rootless", "name=seccomp,profile=builtin"]),
                "",
            ),
            CompletedProcess(
                ["docker", "image", "inspect"],
                0,
                json.dumps([{"Id": "sha256:" + "b" * 64, "RepoDigests": []}]),
                "",
            ),
        ]
    )
    monkeypatch.setattr(
        "aether_genesis.sandbox.subprocess.run",
        lambda *args, **kwargs: next(responses),
    )
    monkeypatch.setattr(runner, "_docker", lambda: "docker")
    with pytest.raises(RuntimeError, match="does not match configured digest"):
        runner.attestation()


def test_worker_attestation_distinguishes_requested_limits_from_observed_limits() -> None:
    from dataclasses import asdict

    from aether_genesis.sandbox import WorkerAttestation

    attestation = WorkerAttestation(
        backend="docker-rootless",
        image="sha256:" + "a" * 64,
        image_id="sha256:" + "a" * 64,
        image_repo_digests=(),
        observed_security_options=("name=rootless", "name=seccomp,profile=builtin"),
        daemon_mode="rootless",
        platform="linux",
        policy_version="aether-rootless-docker-v2",
        limits={},
    )
    serialized = asdict(attestation)
    assert serialized["limits_are_requested_not_runtime_verified"] is True
    assert attestation.limits_are_requested_not_runtime_verified is True
    assert attestation.image_id == "sha256:" + "a" * 64
    assert any("rootless" in option for option in attestation.observed_security_options)
    assert any("seccomp" in option for option in attestation.observed_security_options)


def test_nonzero_container_output_is_not_relayed_to_reports(monkeypatch) -> None:
    runner = DockerRootlessRunner(
        DockerSandboxConfig(
            image="sha256:" + "c" * 64,
            enabled=True,
        )
    )
    monkeypatch.setattr(runner, "_docker", lambda: "docker")
    monkeypatch.setattr(runner, "_rootless_daemon", lambda docker: True)
    monkeypatch.setattr(runner, "_remove_container_and_verify", lambda docker, name: None)

    class FakeProcess:
        returncode = 1

        def __init__(self, command, **kwargs) -> None:
            kwargs["stdout"].write(b"candidate-controlled diagnostic payload\\n")

        def communicate(self, input=None, timeout=None):
            return None, None

    monkeypatch.setattr("aether_genesis.sandbox.subprocess.Popen", FakeProcess)
    result = runner.run(b"def solve(value): return value\\n", [1])
    assert result.status == "failed"
    assert result.error == "container exited with code 1"
    assert "candidate-controlled" not in (result.error or "")
