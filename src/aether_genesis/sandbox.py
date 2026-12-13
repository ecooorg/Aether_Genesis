"""Rootless Docker execution adapter for untrusted candidate experiments.

This backend is fail-closed: it requires Linux, a rootless Docker daemon, and an
immutable image digest already present locally. It never pulls images at run time.
"""
from __future__ import annotations

import base64
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import tempfile
import time
import uuid
from dataclasses import dataclass
from typing import Any

from .benchmark import TaskSuite
from .config import Settings
from .evaluation import EvaluationReport, EvaluationRequest
from .evolution import CandidateRun, RunnerLimits, WorkerCleanupError

_IMAGE_DIGEST = re.compile(r"^(?:[^@]+@sha256:[0-9a-f]{64}|sha256:[0-9a-f]{64})$")
def _set_child_output_file_limit(limit: int) -> None:
    """Bound the Docker CLI's inherited regular-file output descriptor on Linux."""
    import resource

    resource.setrlimit(resource.RLIMIT_FSIZE, (limit, limit))


_CONTAINER_HARNESS = r"""
import json, subprocess, sys

payload = json.load(sys.stdin)
candidate_child = r'''
import ast, base64, json, sys

SAFE_BUILTINS = {
    "abs": abs, "all": all, "any": any, "bool": bool,
    "dict": dict, "enumerate": enumerate, "float": float,
    "int": int, "len": len, "list": list, "max": max,
    "min": min, "range": range, "reversed": reversed,
    "round": round, "set": set, "sorted": sorted,
    "str": str, "sum": sum, "tuple": tuple, "zip": zip,
}
ALLOWED_NODES = (
    ast.Module, ast.FunctionDef, ast.arguments, ast.arg, ast.Return,
    ast.Assign, ast.AugAssign, ast.If, ast.For, ast.While,
    ast.Break, ast.Continue, ast.Pass, ast.Expr, ast.Name, ast.Load, ast.Store,
    ast.Constant, ast.BinOp, ast.UnaryOp, ast.BoolOp, ast.Compare, ast.IfExp,
    ast.Add, ast.Sub, ast.Mult, ast.Div, ast.FloorDiv, ast.Mod, ast.Pow,
    ast.UAdd, ast.USub, ast.Not, ast.And, ast.Or, ast.Eq, ast.NotEq,
    ast.Lt, ast.LtE, ast.Gt, ast.GtE, ast.Is, ast.IsNot, ast.In, ast.NotIn,
    ast.List, ast.Tuple, ast.Dict, ast.Set, ast.Subscript, ast.Slice,
    ast.Call, ast.keyword,
)
ALLOWED_CALLS = set(SAFE_BUILTINS)
request = json.load(sys.stdin)
source = base64.b64decode(request["source_b64"], validate=True).decode("utf-8")
tree = ast.parse(source)
if (
    len(tree.body) != 1
    or not isinstance(tree.body[0], ast.FunctionDef)
    or tree.body[0].name != "solve"
    or len(tree.body[0].args.args) != 1
    or tree.body[0].decorator_list
    or tree.body[0].returns is not None
    or tree.body[0].args.posonlyargs
    or tree.body[0].args.kwonlyargs
    or tree.body[0].args.vararg is not None
    or tree.body[0].args.kwarg is not None
    or tree.body[0].args.defaults
    or any(arg.annotation is not None for arg in tree.body[0].args.args)
    or any(item is not None for item in tree.body[0].args.kw_defaults)
):
    raise ValueError("candidate must be one undecorated solve function with simple arguments")
for node in ast.walk(tree):
    if not isinstance(node, ALLOWED_NODES):
        raise ValueError("candidate contains a non-allowlisted Python construct")
    if isinstance(node, ast.Name) and node.id.startswith("__"):
        raise ValueError("candidate contains a dunder name")
    if isinstance(node, ast.Call) and (
        not isinstance(node.func, ast.Name)
        or node.func.id not in ALLOWED_CALLS
        or any(keyword.arg is None for keyword in node.keywords)
    ):
        raise ValueError("candidate call is not allowlisted")
namespace = {"__builtins__": SAFE_BUILTINS}
exec(compile(tree, "<candidate>", "exec"), namespace, namespace)
solve = namespace.get("solve")
if not callable(solve):
    raise TypeError("candidate must define callable solve(value)")
results = []
for item in request["inputs"]:
    try:
        results.append({"ok": True, "value": solve(item)})
    except Exception as exc:
        results.append({"ok": False, "error": type(exc).__name__})
print(json.dumps(results, allow_nan=False, separators=(",", ":")))
'''
request = {
    "source_b64": payload["source_b64"],
    "inputs": payload["inputs"],
    "seed": payload["seed"],
}
try:
    child = subprocess.run(
        [sys.executable, "-I", "-S", "-B", "-c", candidate_child],
        input=json.dumps(request, allow_nan=False, separators=(",", ":")),
        capture_output=True,
        text=True,
        timeout=payload["wall_seconds"],
        check=False,
        env={"PYTHONIOENCODING": "utf-8"},
    )
except subprocess.TimeoutExpired:
    print("candidate child exceeded its execution deadline", file=sys.stderr)
    raise SystemExit(124)
if child.returncode != 0:
    # Never relay candidate-controlled source fragments or exception text to logs/LLM feedback.
    print("candidate child rejected or failed", file=sys.stderr)
    raise SystemExit(child.returncode or 1)
try:
    results = json.loads(child.stdout)
except json.JSONDecodeError:
    print("candidate child returned invalid result data", file=sys.stderr)
    raise SystemExit(1)
if not isinstance(results, list) or len(results) != len(payload["inputs"]):
    print("candidate child returned an invalid result count", file=sys.stderr)
    raise SystemExit(1)
print("__AETHER_RESULT__" + json.dumps(
    results, allow_nan=False, separators=(",", ":")
))
"""


_EVALUATOR_SOURCE = b"""def solve(payload):
    return (
        payload["ok"] is True
        and payload["expected_json"] == payload["actual_json"]
    )
"""

@dataclass(frozen=True, slots=True)
class DockerSandboxConfig:
    image: str
    enabled: bool = False
    limits: RunnerLimits = RunnerLimits()
    max_processes: int = 32
    tmpfs_mb: int = 16
    worker_uid: int = 65532

    def __post_init__(self) -> None:
        if not _IMAGE_DIGEST.fullmatch(self.image):
            raise ValueError("worker image must be pinned by an immutable sha256 digest")
        if self.max_processes <= 0 or self.tmpfs_mb <= 0:
            raise ValueError("worker process and tmpfs limits must be positive")
        if isinstance(self.worker_uid, bool) or not 1 <= self.worker_uid <= 65535:
            raise ValueError("worker_uid must be a non-root UID in the unprivileged range")


@dataclass(frozen=True, slots=True)
class WorkerAttestation:
    backend: str
    image: str
    image_id: str
    image_repo_digests: tuple[str, ...]
    observed_security_options: tuple[str, ...]
    daemon_mode: str
    platform: str
    policy_version: str
    limits: dict[str, int]
    limits_are_requested_not_runtime_verified: bool = True


class DockerRootlessRunner:
    """Execute candidates in disposable, rootless, network-disabled containers."""

    policy_version = "aether-rootless-docker-v2"

    def __init__(self, config: DockerSandboxConfig) -> None:
        self.config = config

    def _docker(self) -> str | None:
        return shutil.which("docker")

    def _daemon_security_options(self, docker: str) -> tuple[str, ...] | None:
        try:
            result = subprocess.run(
                [docker, "info", "--format", "{{json .SecurityOptions}}"],
                check=True,
                capture_output=True,
                text=True,
                timeout=8,
            )
            options = json.loads(result.stdout)
        except (OSError, subprocess.SubprocessError, json.JSONDecodeError):
            return None
        if not isinstance(options, list) or not all(
            isinstance(option, str) for option in options
        ):
            return None
        return tuple(options)

    def _rootless_daemon(self, docker: str) -> bool:
        options = self._daemon_security_options(docker)
        lowered = tuple(option.lower() for option in options or ())
        return any("rootless" in option for option in lowered) and any(
            "seccomp" in option for option in lowered
        )

    def _inspect_pinned_image(self, docker: str) -> tuple[str, tuple[str, ...]]:
        try:
            result = subprocess.run(
                [docker, "image", "inspect", self.config.image],
                check=True,
                capture_output=True,
                text=True,
                timeout=8,
            )
            documents = json.loads(result.stdout)
        except (OSError, subprocess.SubprocessError, json.JSONDecodeError) as exc:
            raise RuntimeError("pinned worker image could not be inspected") from exc
        if not isinstance(documents, list) or len(documents) != 1 or not isinstance(
            documents[0], dict
        ):
            raise RuntimeError("pinned worker image inspection returned an invalid response")
        image_id = documents[0].get("Id")
        repo_digests = documents[0].get("RepoDigests") or []
        if not isinstance(image_id, str) or not _IMAGE_DIGEST.fullmatch(image_id):
            raise RuntimeError("Docker did not report an immutable worker image ID")
        if not isinstance(repo_digests, list) or not all(
            isinstance(item, str) for item in repo_digests
        ):
            raise RuntimeError("Docker returned malformed worker image repository digests")
        observed = tuple(repo_digests)
        if self.config.image.startswith("sha256:"):
            matches = image_id == self.config.image
        else:
            matches = self.config.image in observed
        if not matches:
            raise RuntimeError("observed worker image does not match configured digest")
        return image_id, observed

    def attestation(self) -> WorkerAttestation:
        docker = self._docker()
        if docker is None:
            raise RuntimeError("Docker CLI is unavailable")
        security_options = self._daemon_security_options(docker)
        lowered = tuple(option.lower() for option in security_options or ())
        if not any("rootless" in option for option in lowered) or not any(
            "seccomp" in option for option in lowered
        ):
            raise RuntimeError("observed Docker daemon is not rootless with seccomp enabled")
        image_id, repo_digests = self._inspect_pinned_image(docker)
        limits = self.config.limits
        return WorkerAttestation(
            backend="docker-rootless",
            image=self.config.image,
            image_id=image_id,
            image_repo_digests=repo_digests,
            observed_security_options=security_options or (),
            daemon_mode="rootless",
            platform="linux",
            policy_version=self.policy_version,
            limits={
                "wall_seconds": limits.wall_seconds,
                "cpu_seconds": limits.cpu_seconds,
                "memory_mb": limits.memory_mb,
                "max_input_bytes": limits.max_input_bytes,
                "max_output_bytes": limits.max_output_bytes,
                "max_processes": self.config.max_processes,
                "tmpfs_mb": self.config.tmpfs_mb,
                "worker_uid": self.config.worker_uid,
            },
        )

    def command(self, docker: str, name: str) -> list[str]:
        limits = self.config.limits
        return [
            docker, "run", "--rm", "--pull=never", "--interactive",
            "--name", name, "--network=none", "--read-only",
            "--log-driver=json-file", "--log-opt", "max-size=1m",
            "--log-opt", "max-file=1",
            "--cap-drop=ALL", "--security-opt=no-new-privileges:true",
            "--ipc=private", "--cgroupns=private", "--shm-size=16m",
            "--pids-limit", str(self.config.max_processes),
            "--memory", f"{limits.memory_mb}m",
            "--memory-swap", f"{limits.memory_mb}m",
            "--cpus", "1.0",
            "--user", f"{self.config.worker_uid}:{self.config.worker_uid}",
            "--workdir", "/tmp",
            "--tmpfs", f"/tmp:rw,noexec,nosuid,nodev,size={self.config.tmpfs_mb}m",
            "--ulimit", "nofile=64:64",
            "--ulimit", f"cpu={limits.cpu_seconds}:{limits.cpu_seconds + 1}",
            "--env", "PYTHONIOENCODING=utf-8",
            "--entrypoint", "python",
            self.config.image, "-I", "-S", "-B", "-c", _CONTAINER_HARNESS,
        ]

    def _remove_container_and_verify(self, docker: str, name: str) -> None:
        try:
            subprocess.run(
                [docker, "rm", "-f", name],
                capture_output=True,
                text=True,
                timeout=4,
                check=False,
            )
            inspected = subprocess.run(
                [docker, "inspect", name],
                capture_output=True,
                text=True,
                timeout=4,
                check=False,
            )
        except (OSError, subprocess.SubprocessError) as exc:
            raise WorkerCleanupError(
                f"container cleanup could not be verified: {type(exc).__name__}"
            ) from None
        diagnostic = f"{inspected.stdout} {inspected.stderr}".lower()
        if inspected.returncode == 0:
            raise WorkerCleanupError("container still exists after cleanup")
        if "no such object" not in diagnostic and "no such container" not in diagnostic:
            raise WorkerCleanupError("container absence could not be verified")

    def run(
        self, source: bytes, inputs: list[Any], *, seed: int = 0
    ) -> CandidateRun:
        digest = hashlib.sha256(source).hexdigest()
        if not self.config.enabled:
            return CandidateRun(
                digest, "disabled", error="container candidate execution is disabled"
            )
        if not sys_platform_linux():
            return CandidateRun(
                digest, "blocked", error="rootless Docker worker requires Linux"
            )
        if len(source) > self.config.limits.max_input_bytes:
            return CandidateRun(digest, "rejected", error="candidate source exceeds input limit")
        try:
            encoded = json.dumps(
                {
                    "source_b64": base64.b64encode(source).decode("ascii"),
                    "inputs": inputs,
                    "seed": seed,
                    "wall_seconds": self.config.limits.wall_seconds,
                },
                allow_nan=False,
                separators=(",", ":"),
            ).encode("utf-8")
        except (TypeError, ValueError):
            return CandidateRun(digest, "rejected", error="worker input must be finite JSON")
        if len(encoded) > self.config.limits.max_input_bytes:
            return CandidateRun(digest, "rejected", error="worker input exceeds size limit")
        docker = self._docker()
        if docker is None:
            return CandidateRun(digest, "blocked", error="Docker CLI is unavailable")
        if not self._rootless_daemon(docker):
            return CandidateRun(digest, "blocked", error="rootless Docker daemon is unavailable")
        name = f"aether-worker-{uuid.uuid4().hex}"
        try:
            with tempfile.TemporaryFile() as output:
                process = subprocess.Popen(
                    self.command(docker, name),
                    stdin=subprocess.PIPE,
                    stdout=output,
                    stderr=subprocess.STDOUT,
                    preexec_fn=lambda: _set_child_output_file_limit(
                        self.config.limits.max_output_bytes + 1
                    ),
                )
                try:
                    process.communicate(encoded, timeout=self.config.limits.wall_seconds)
                except subprocess.TimeoutExpired:
                    try:
                        subprocess.run(
                            [docker, "kill", name],
                            capture_output=True,
                            timeout=4,
                            check=False,
                        )
                    except subprocess.SubprocessError:
                        pass
                    try:
                        process.communicate(timeout=4)
                    except subprocess.TimeoutExpired:
                        try:
                            process.kill()
                        except OSError:
                            pass
                        try:
                            process.communicate(timeout=2)
                        except subprocess.TimeoutExpired as exc:
                            raise WorkerCleanupError(
                                "Docker client could not be reaped after timeout"
                            ) from exc
                    return CandidateRun(
                        digest, "timed_out", error="container wall-clock limit exceeded"
                    )
                output.seek(0)
                raw = output.read(self.config.limits.max_output_bytes + 1)
        except (OSError, subprocess.SubprocessError) as exc:
            return CandidateRun(
                digest, "failed", error=f"container launch failed: {type(exc).__name__}"
            )
        finally:
            self._remove_container_and_verify(docker, name)
        if len(raw) > self.config.limits.max_output_bytes:
            return CandidateRun(
                digest, "rejected", error="container output exceeds size limit"
            )
        if process.returncode != 0:
            diagnostic_lines = raw.decode("utf-8", errors="replace").splitlines()
            diagnostic = diagnostic_lines[-1][:160] if diagnostic_lines else ""
            safe_diagnostic = "".join(
                character if character.isprintable() else " "
                for character in diagnostic
            )
            detail = f": {safe_diagnostic}" if safe_diagnostic else ""
            return CandidateRun(
                digest,
                "failed",
                error=f"container exited with code {process.returncode}{detail}",
            )
        marker = b"__AETHER_RESULT__"
        lines = [line for line in raw.splitlines() if line.startswith(marker)]
        if not lines:
            return CandidateRun(digest, "failed", error="container produced no result envelope")
        try:
            results = json.loads(lines[-1][len(marker):])
        except (json.JSONDecodeError, UnicodeDecodeError):
            return CandidateRun(digest, "failed", error="container returned invalid JSON")
        if not isinstance(results, list) or len(results) != len(inputs):
            return CandidateRun(digest, "failed", error="container result count mismatch")
        return CandidateRun(digest, "completed", tuple(results))

    def evaluate(
        self, request: EvaluationRequest, suite: TaskSuite, source: bytes
    ) -> EvaluationReport:
        if self.config.worker_uid != 65532:
            raise ValueError("candidate worker UID must remain distinct from evaluator UID 65533")
        if request.task_set_id != suite.suite_id or request.task_set_version != suite.version:
            raise ValueError("evaluation request does not pin the supplied task suite")
        if suite.protected and request.protected_suite_version != suite.version:
            raise ValueError("evaluation request does not pin the protected suite")
        digest = hashlib.sha256(source).hexdigest()
        if request.candidate_sha256 != digest:
            raise ValueError("evaluation request does not pin candidate source")
        wall_budget = min(self.config.limits.wall_seconds, request.budget_seconds)
        deadline = time.monotonic() + request.budget_seconds
        failures: list[str] = []
        passed = 0
        status = "passed"
        for case in suite.cases:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                status = "timed_out"
                failures.append(f"{case.task_id}: total evaluation wall-clock budget exceeded")
                break
            case_limits = RunnerLimits(
                wall_seconds=min(wall_budget, max(1, math.ceil(remaining))),
                memory_mb=self.config.limits.memory_mb,
                cpu_seconds=min(self.config.limits.cpu_seconds, request.budget_seconds),
                max_input_bytes=self.config.limits.max_input_bytes,
                max_output_bytes=self.config.limits.max_output_bytes,
            )
            candidate_runner = DockerRootlessRunner(DockerSandboxConfig(
                image=self.config.image,
                enabled=self.config.enabled,
                limits=case_limits,
                max_processes=self.config.max_processes,
                tmpfs_mb=self.config.tmpfs_mb,
                worker_uid=self.config.worker_uid,
            ))
            # The candidate sees exactly one input and never receives the expected value.
            candidate_run = candidate_runner.run(
                source, [case.input_value], seed=request.seed
            )
            if candidate_run.status != "completed":
                failures.append(f"{case.task_id}: {candidate_run.error or candidate_run.status}")
                if candidate_run.status == "timed_out":
                    status = "timed_out"
                elif candidate_run.status in {"disabled", "blocked", "rejected"}:
                    status = "inconclusive"
                else:
                    status = "failed"
                break
            if len(candidate_run.results) != 1:
                status = "failed"
                failures.append(f"{case.task_id}: worker result count mismatch")
                break

            remaining = deadline - time.monotonic()
            if remaining <= 0:
                status = "timed_out"
                failures.append(f"{case.task_id}: evaluator wall-clock budget exceeded")
                break
            evaluator_limits = RunnerLimits(
                wall_seconds=min(wall_budget, max(1, math.ceil(remaining))),
                memory_mb=self.config.limits.memory_mb,
                cpu_seconds=min(self.config.limits.cpu_seconds, request.budget_seconds),
                max_input_bytes=self.config.limits.max_input_bytes,
                max_output_bytes=self.config.limits.max_output_bytes,
            )
            # A second fresh container with a distinct non-root UID performs only
            # typed comparison. It receives no candidate source or other suite cases.
            evaluator_runner = DockerRootlessRunner(DockerSandboxConfig(
                image=self.config.image,
                enabled=self.config.enabled,
                limits=evaluator_limits,
                max_processes=self.config.max_processes,
                tmpfs_mb=self.config.tmpfs_mb,
                worker_uid=65533,
            ))
            candidate_result = candidate_run.results[0]
            if not isinstance(candidate_result, dict):
                status = "failed"
                failures.append(f"{case.task_id}: candidate result is not an object")
                break
            try:
                expected_json = json.dumps(
                    case.expected_value, sort_keys=True, separators=(",", ":"),
                    ensure_ascii=False, allow_nan=False,
                )
                actual_json = json.dumps(
                    candidate_result.get("value"), sort_keys=True, separators=(",", ":"),
                    ensure_ascii=False, allow_nan=False,
                )
            except (TypeError, ValueError):
                status = "failed"
                failures.append(f"{case.task_id}: candidate or expected value is not finite JSON")
                break
            evaluator_run = evaluator_runner.run(
                _EVALUATOR_SOURCE,
                [{
                    "ok": candidate_result.get("ok") is True,
                    "expected_json": expected_json,
                    "actual_json": actual_json,
                }],
                seed=0,
            )
            if evaluator_run.status != "completed":
                failures.append(f"{case.task_id}: isolated evaluator {evaluator_run.status}")
                if evaluator_run.status == "timed_out":
                    status = "timed_out"
                elif evaluator_run.status in {"disabled", "blocked", "rejected"}:
                    status = "inconclusive"
                else:
                    status = "failed"
                break
            if (
                len(evaluator_run.results) != 1
                or not isinstance(evaluator_run.results[0], dict)
                or evaluator_run.results[0].get("ok") is not True
                or evaluator_run.results[0].get("value") is not True
            ):
                failures.append(f"{case.task_id}: isolated evaluator returned an invalid decision")
                status = "failed"
                break
            passed += 1
        if status == "passed" and failures:
            status = "completed"
        return EvaluationReport(
            evaluator_id="genesis.docker-rootless-isolated-evaluator",
            evaluator_version=(
                f"{self.policy_version}:uid65533:{self.config.image.rsplit(':', 1)[-1]}"
            ),
            request=request,
            status=status,
            metrics={
                "accuracy": passed / len(suite.cases),
                "passed": float(passed),
                "total": float(len(suite.cases)),
            },
            failures=tuple(failures),
        )


def sys_platform_linux() -> bool:
    return os.name == "posix" and os.uname().sysname == "Linux"



def build_candidate_runner(
    settings: Settings, *, worker_image: str | None = None
) -> DockerRootlessRunner:
    """Build the configured runner; execution remains disabled unless explicitly enabled."""
    if settings.sandbox_backend != "docker-rootless":
        raise ValueError("sandbox_backend must be set to docker-rootless")
    if worker_image is None:
        raise ValueError("a digest-pinned worker image is required")
    limits = RunnerLimits(
        wall_seconds=settings.max_experiment_seconds,
        memory_mb=settings.max_candidate_memory_mb,
        cpu_seconds=min(settings.max_experiment_seconds, 30),
    )
    return DockerRootlessRunner(
        DockerSandboxConfig(
            image=worker_image,
            enabled=settings.candidate_execution_enabled,
            limits=limits,
            max_processes=settings.max_candidate_processes,
        )
    )
