"""Bounded candidate execution and evidence-backed evolutionary population management.

The local runner is defense-in-depth, not a security boundary. Use a container/VM
sandbox with syscall, filesystem and network isolation for hostile candidates.
"""
from __future__ import annotations

import hashlib
import io
import json
import math
import os
import shutil
import signal
import subprocess
import sys
import tarfile
import tempfile
from collections.abc import Callable, Sequence
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from .artifacts import ArtifactStore
from .benchmark import TaskSuite
from .contracts import ResearchEvent
from .evaluation import (
    EvaluationPolicy,
    EvaluationReport,
    EvaluationRequest,
    json_values_equal,
)
from .evidence import EvidenceLedger
from .experiment_queue import ExperimentQueue
from .research import ResearchOrchestrator
from .research_controls import CandidateAttemptRegistry, SearchSaturationController

_SHA256_LENGTH = 64
_HARNESS = r"""
import importlib.util, json, os, pathlib, random, sys
root = pathlib.Path.cwd().resolve()
stdlib = pathlib.Path(sys.prefix).resolve()
def audit(event, args):
    if event.startswith((
        "socket.", "subprocess.", "os.system", "os.exec", "os.fork",
        "os.posix_spawn", "os.kill", "os.chdir", "os.chroot",
        "os.setuid", "os.setgid", "os.listdir", "os.scandir",
        "os.readlink", "os.remove", "os.rename", "os.truncate",
        "os.mkdir", "os.rmdir", "os.chmod", "os.chown", "os.link",
        "os.symlink", "os.utime", "ctypes.dlopen"
    )):
        raise PermissionError("operation denied by candidate runner")
    if event == "open" and args and isinstance(args[0], (str, bytes, os.PathLike)):
        path = pathlib.Path(args[0])
        if not path.is_absolute():
            path = pathlib.Path.cwd() / path
        try:
            resolved = path.resolve()
            inside = resolved == root or root in resolved.parents
            trusted = resolved == stdlib or stdlib in resolved.parents
        except (OSError, RuntimeError):
            raise PermissionError("path resolution denied")
        mode = args[1] if len(args) > 1 else "r"
        flags = args[2] if len(args) > 2 and isinstance(args[2], int) else 0
        write_flags = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND
        writing = (
            isinstance(mode, str) and any(flag in mode for flag in "wax+")
        ) or bool(flags & write_flags)
        if not inside and (writing or not trusted):
            raise PermissionError("filesystem access outside workspace denied")
sys.addaudithook(audit)
spec = importlib.util.spec_from_file_location("candidate", root / "candidate.py")
if spec is None or spec.loader is None:
    raise RuntimeError("candidate module cannot be loaded")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
payload = json.load(sys.stdin)
random.seed(payload["seed"])
results = []
for item in payload["inputs"]:
    try:
        results.append({"ok": True, "value": module.solve(item)})
    except BaseException as exc:
        results.append({"ok": False, "error": type(exc).__name__})
print("__AETHER_RESULT__" + json.dumps(results, allow_nan=False, separators=(",", ":")))
"""


def _valid_digest(value: str) -> bool:
    return len(value) == _SHA256_LENGTH and all(c in "0123456789abcdef" for c in value)


@dataclass(frozen=True, slots=True)
class RunnerLimits:
    wall_seconds: int = 10
    memory_mb: int = 256
    cpu_seconds: int = 5
    max_input_bytes: int = 1_000_000
    max_output_bytes: int = 1_000_000

    def __post_init__(self) -> None:
        if min(self.wall_seconds, self.memory_mb, self.cpu_seconds,
               self.max_input_bytes, self.max_output_bytes) <= 0:
            raise ValueError("runner limits must be positive")


@dataclass(frozen=True, slots=True)
class CandidateRun:
    candidate_sha256: str
    status: str
    results: tuple[dict[str, Any], ...] = ()
    error: str | None = None


class WorkerCleanupError(RuntimeError):
    """Raised when a disposable worker's termination cannot be verified."""


class CandidateRunner:
    """Explicitly opt-in local runner with resource limits and Python audit restrictions.

    This does not replace OS/container isolation. Never run hostile candidates on
    a machine containing secrets or valuable writable data.
    """

    def __init__(
        self,
        *,
        enabled: bool = False,
        acknowledge_local_runner_risk: bool = False,
        limits: RunnerLimits | None = None,
    ) -> None:
        self.enabled = enabled
        self.acknowledge_local_runner_risk = acknowledge_local_runner_risk
        self.limits = limits or RunnerLimits()

    def run(
        self, source: bytes, inputs: list[Any], *, seed: int = 0
    ) -> CandidateRun:
        digest = hashlib.sha256(source).hexdigest()
        if not self.enabled:
            return CandidateRun(digest, "disabled", error="candidate execution is disabled")
        if os.name != "posix":
            return CandidateRun(
                digest, "blocked", error="local resource-limited runner currently requires POSIX"
            )
        if not self.acknowledge_local_runner_risk:
            return CandidateRun(
                digest, "blocked",
                error="explicit acknowledgement of local runner limitations is required",
            )
        if len(source) > self.limits.max_input_bytes:
            return CandidateRun(digest, "rejected", error="candidate source exceeds input limit")
        try:
            encoded = json.dumps(
                {"inputs": inputs, "seed": seed},
                allow_nan=False,
                separators=(",", ":"),
            ).encode()
        except (TypeError, ValueError):
            return CandidateRun(digest, "rejected", error="inputs must be finite JSON values")
        if len(encoded) > self.limits.max_input_bytes:
            return CandidateRun(digest, "rejected", error="candidate inputs exceed input limit")

        with tempfile.TemporaryDirectory(prefix="aether-candidate-") as directory:
            workspace = Path(directory)
            (workspace / "candidate.py").write_bytes(source)
            (workspace / "runner.py").write_text(_HARNESS, encoding="utf-8")
            env = {"PATH": os.defpath, "PYTHONIOENCODING": "utf-8"}
            with tempfile.TemporaryFile() as output:
                process = subprocess.Popen(
                    [sys.executable, "-I", "-S", str(workspace / "runner.py")],
                    cwd=workspace,
                    env=env,
                    stdin=subprocess.PIPE,
                    stdout=output,
                    stderr=subprocess.STDOUT,
                    start_new_session=(os.name == "posix"),
                    preexec_fn=self._limits_preexec if os.name == "posix" else None,
                )
                try:
                    process.communicate(encoded, timeout=self.limits.wall_seconds)
                except subprocess.TimeoutExpired:
                    if os.name == "posix":
                        try:
                            os.killpg(process.pid, signal.SIGKILL)
                        except ProcessLookupError:
                            pass
                    else:
                        process.kill()
                    process.communicate()
                    return CandidateRun(digest, "timed_out", error="wall-clock limit exceeded")
                output.seek(0)
                stdout = output.read(self.limits.max_output_bytes + 1)
            if len(stdout) > self.limits.max_output_bytes:
                return CandidateRun(
                    digest, "rejected", error="candidate output exceeds output limit"
                )
            if process.returncode != 0:
                return CandidateRun(
                    digest, "failed", error=f"runner exited with code {process.returncode}"
                )
            marker = b"__AETHER_RESULT__"
            lines = [line for line in stdout.splitlines() if line.startswith(marker)]
            if not lines:
                return CandidateRun(
                    digest, "failed", error="runner produced no valid result envelope"
                )
            try:
                values = json.loads(lines[-1][len(marker):])
            except (json.JSONDecodeError, UnicodeDecodeError):
                return CandidateRun(digest, "failed", error="runner returned invalid JSON")
            if not isinstance(values, list) or len(values) != len(inputs):
                return CandidateRun(digest, "failed", error="runner result count mismatch")
            return CandidateRun(digest, "completed", tuple(values))

    def evaluate(
        self, request: EvaluationRequest, suite: TaskSuite, source: bytes
    ) -> EvaluationReport:
        return self.evaluate_source(request, suite, source)

    def evaluate_source(
        self, request: EvaluationRequest, suite: TaskSuite, source: bytes
    ) -> EvaluationReport:
        if request.task_set_id != suite.suite_id or request.task_set_version != suite.version:
            raise ValueError("evaluation request does not pin the supplied task suite")
        if suite.protected and request.protected_suite_version != suite.version:
            raise ValueError("evaluation request does not pin the protected suite")
        digest = hashlib.sha256(source).hexdigest()
        if request.candidate_sha256 != digest:
            raise ValueError("evaluation request does not pin candidate source")
        limits = self.limits
        if request.budget_seconds < limits.wall_seconds:
            limits = RunnerLimits(
                wall_seconds=request.budget_seconds,
                memory_mb=limits.memory_mb,
                cpu_seconds=min(limits.cpu_seconds, request.budget_seconds),
                max_input_bytes=limits.max_input_bytes,
                max_output_bytes=limits.max_output_bytes,
            )
            runner = CandidateRunner(
                enabled=self.enabled,
                acknowledge_local_runner_risk=self.acknowledge_local_runner_risk,
                limits=limits,
            )
            run = runner.run(
                source, [case.input_value for case in suite.cases], seed=request.seed
            )
        else:
            run = self.run(
                source, [case.input_value for case in suite.cases], seed=request.seed
            )
        failures: list[str] = []
        passed = 0
        if run.status == "completed":
            for case, result in zip(suite.cases, run.results, strict=True):
                if (
                    isinstance(result, dict)
                    and result.get("ok") is True
                    and json_values_equal(result.get("value"), case.expected_value)
                ):
                    passed += 1
                else:
                    failures.append(f"{case.task_id}: candidate error or output mismatch")
            status = "passed" if not failures else "completed"
        elif run.status == "timed_out":
            status = "timed_out"
            failures.append(run.error or "runner timed out")
        elif run.status in {"disabled", "blocked", "rejected"}:
            status = "inconclusive"
            failures.append(run.error or run.status)
        else:
            status = "failed"
            failures.append(run.error or "candidate execution failed")
        accuracy = passed / len(suite.cases)
        return EvaluationReport(
            evaluator_id="genesis.local-restricted-runner",
            evaluator_version="0.1",
            request=request,
            status=status,
            metrics={"accuracy": accuracy, "passed": float(passed),
                     "total": float(len(suite.cases))},
            failures=tuple(failures),
        )

    def _limits_preexec(self) -> None:
        import resource

        memory = self.limits.memory_mb * 1024 * 1024
        cpu = self.limits.cpu_seconds
        resource.setrlimit(resource.RLIMIT_AS, (memory, memory))
        resource.setrlimit(resource.RLIMIT_CPU, (cpu, cpu + 1))
        resource.setrlimit(resource.RLIMIT_FSIZE, (self.limits.max_output_bytes,) * 2)
        resource.setrlimit(resource.RLIMIT_NOFILE, (32, 32))
        if hasattr(resource, "RLIMIT_CORE"):
            resource.setrlimit(resource.RLIMIT_CORE, (0, 0))


@dataclass(frozen=True, slots=True)
class CandidateRecord:
    candidate_sha256: str
    parent_sha256: str | None
    generation: int
    quality: float
    descriptor: tuple[float, ...]
    artifact_sha256: str
    experiment_id: str

    def __post_init__(self) -> None:
        if not _valid_digest(self.candidate_sha256) or not _valid_digest(self.artifact_sha256):
            raise ValueError("candidate and artifact IDs must be SHA-256 digests")
        if self.parent_sha256 is not None and not _valid_digest(self.parent_sha256):
            raise ValueError("parent_sha256 must be a SHA-256 digest")
        if self.generation < 0 or not self.experiment_id.strip():
            raise ValueError("generation and experiment identity are invalid")
        if not math.isfinite(self.quality) or any(not math.isfinite(v) for v in self.descriptor):
            raise ValueError("quality and descriptor values must be finite")
        if not self.descriptor:
            raise ValueError("behavior descriptor must not be empty")


class PopulationArchive:
    """Content-addressed candidate archive with immutable lineage events."""

    def __init__(self, ledger: EvidenceLedger, artifacts: ArtifactStore) -> None:
        self.ledger = ledger
        self.artifacts = artifacts

    def records(self) -> list[CandidateRecord]:
        return [
            CandidateRecord(
                candidate_sha256=p["candidate_sha256"],
                parent_sha256=p["parent_sha256"],
                generation=p["generation"],
                quality=p["quality"],
                descriptor=tuple(p["descriptor"]),
                artifact_sha256=p["artifact_sha256"],
                experiment_id=p["experiment_id"],
            )
            for event in self.ledger.events()
            if event.get("event_type") == "evolution.candidate.registered"
            for p in [event["payload"]]
        ]

    def register(
        self, source: bytes, *, parent_sha256: str | None, quality: float,
        descriptor: tuple[float, ...], experiment_id: str,
    ) -> CandidateRecord:
        digest = hashlib.sha256(source).hexdigest()
        known = {record.candidate_sha256: record for record in self.records()}
        if digest in known:
            raise ValueError("candidate is already registered")
        if parent_sha256 is None:
            generation = 0
        else:
            if parent_sha256 not in known:
                raise ValueError("parent candidate is not present in the archive")
            generation = known[parent_sha256].generation + 1
        artifact = self.artifacts.put(source)
        record = CandidateRecord(digest, parent_sha256, generation, quality,
                                  descriptor, artifact.sha256, experiment_id)
        self.ledger.append(ResearchEvent(
            event_type="evolution.candidate.registered",
            payload=asdict(record),
            provenance={"artifact_sha256": artifact.sha256},
        ))
        return record

    def source(self, record: CandidateRecord) -> bytes:
        data = self.artifacts.get(record.artifact_sha256)
        if hashlib.sha256(data).hexdigest() != record.candidate_sha256:
            raise ValueError("candidate artifact digest does not match candidate identity")
        return data

    def statistics(self, *, bins: int = 10) -> dict[str, Any]:
        """Return deterministic population and MAP-Elites occupancy statistics."""
        records = self.records()
        elites = MapElitesArchive(bins=bins).elites(records) if records else {}
        generations = [record.generation for record in records]
        qualities = [record.quality for record in records]
        return {
            "candidate_count": len(records),
            "generation_count": len(set(generations)),
            "max_generation": max(generations, default=0),
            "mean_quality": sum(qualities) / len(qualities) if qualities else 0.0,
            "elite_cell_count": len(elites),
            "elite_occupancy": (
                len(elites) / (bins ** len(records[0].descriptor)) if records else 0.0
            ),
        }


class NoveltySearch:
    """Deterministic k-nearest-neighbor novelty score over behavior descriptors."""

    def __init__(self, neighbors: int = 5) -> None:
        if neighbors <= 0:
            raise ValueError("neighbors must be positive")
        self.neighbors = neighbors

    def score(self, descriptor: tuple[float, ...],
              population: list[CandidateRecord]) -> float:
        distances = []
        for record in population:
            if len(record.descriptor) != len(descriptor):
                continue
            distances.append(math.sqrt(sum(
                (left - right) ** 2
                for left, right in zip(descriptor, record.descriptor, strict=True)
            )))
        if not distances:
            return 1.0
        nearest = sorted(distances)[:self.neighbors]
        return sum(nearest) / len(nearest)


class MapElitesArchive:
    """Small MAP-Elites grid retaining the highest-quality candidate per cell."""

    def __init__(self, bins: int = 10) -> None:
        if bins <= 0:
            raise ValueError("bins must be positive")
        self.bins = bins

    def cell(self, descriptor: tuple[float, ...]) -> tuple[int, ...]:
        if not descriptor or any(not 0.0 <= value <= 1.0 for value in descriptor):
            raise ValueError("MAP-Elites descriptors must be normalized to [0, 1]")
        return tuple(min(self.bins - 1, int(value * self.bins)) for value in descriptor)

    def elites(self, population: list[CandidateRecord]) -> dict[tuple[int, ...], CandidateRecord]:
        result: dict[tuple[int, ...], CandidateRecord] = {}
        for record in population:
            key = self.cell(record.descriptor)
            incumbent = result.get(key)
            if incumbent is None or (record.quality, record.candidate_sha256) > (
                incumbent.quality, incumbent.candidate_sha256
            ):
                result[key] = record
        return result


@dataclass(frozen=True, slots=True)
class CandidateComparison:
    accepted: bool
    reasons: tuple[str, ...]
    quality_delta: float


def compare_candidate(
    baseline: EvaluationReport,
    candidate: EvaluationReport,
    *,
    minimum_quality_delta: float = 0.0,
    policy: EvaluationPolicy | None = None,
) -> CandidateComparison:
    """Reject incomplete reports, failed protected tests, and quality regressions."""
    if not math.isfinite(minimum_quality_delta):
        raise ValueError("minimum_quality_delta must be finite")
    reasons: list[str] = []
    valid_statuses = {"passed", "completed"}
    if baseline.status not in valid_statuses:
        reasons.append("baseline evaluation is incomplete or failed")
    if candidate.status not in valid_statuses:
        reasons.append("candidate evaluation is incomplete or failed")
    if baseline.evaluator_id != candidate.evaluator_id or (
        baseline.evaluator_version != candidate.evaluator_version
    ):
        reasons.append("evaluator identity or version differs")
    if baseline.request.protected_suite_version != candidate.request.protected_suite_version:
        reasons.append("protected suite versions differ")
    if baseline.request.task_set_id != candidate.request.task_set_id:
        reasons.append("task set identities differ")
    if baseline.request.task_set_version != candidate.request.task_set_version:
        reasons.append("task set versions differ")
    if baseline.request.seed != candidate.request.seed:
        reasons.append("evaluation seeds differ")
    if baseline.request.budget_seconds != candidate.request.budget_seconds:
        reasons.append("evaluation budgets differ")
    base = baseline.metrics.get("accuracy")
    current = candidate.metrics.get("accuracy")
    if (
        base is None or current is None
        or not math.isfinite(base) or not math.isfinite(current)
        or not 0.0 <= base <= 1.0 or not 0.0 <= current <= 1.0
    ):
        delta = float("-inf")
        reasons.append("required accuracy metric is missing or outside [0, 1]")
    else:
        delta = current - base
        if delta < minimum_quality_delta:
            reasons.append("candidate does not meet minimum quality improvement")
    new_failures = set(candidate.failures) - set(baseline.failures)
    allowed_new_failures = policy.max_new_failures if policy is not None else 0
    if len(new_failures) > allowed_new_failures:
        reasons.append("candidate introduces new failures in protected or previously unseen cases")
    if policy is not None:
        reasons.extend(policy.rejection_reasons(candidate))
    return CandidateComparison(not reasons, tuple(reasons), delta)

 
class ParentSelector:
    """Deterministic quality/novelty selector; selection never bypasses evaluation."""

    def __init__(self, novelty_weight: float = 0.25, neighbors: int = 5) -> None:
        if not math.isfinite(novelty_weight) or novelty_weight < 0:
            raise ValueError("novelty_weight must be finite and non-negative")
        self.novelty_weight = novelty_weight
        self.novelty = NoveltySearch(neighbors)

    def select(self, population: list[CandidateRecord]) -> CandidateRecord:
        if not population:
            raise ValueError("cannot select a parent from an empty population")
        ranked = [
            (
                record.quality + self.novelty_weight * self.novelty.score(
                    record.descriptor,
                    [
                        other for other in population
                        if other.candidate_sha256 != record.candidate_sha256
                    ],
                ),
                record.candidate_sha256,
                record,
            )
            for record in population
        ]
        return max(ranked, key=lambda item: (item[0], item[1]))[2]


@dataclass(frozen=True, slots=True)
class EvolutionTrial:
    report: EvaluationReport
    comparison: CandidateComparison
    archived_candidate: CandidateRecord | None
    event_sequence: int
    observation_sequence: int | None = None


@dataclass(frozen=True, slots=True)
class CandidateTrialSpec:
    source: bytes
    request: EvaluationRequest
    experiment_id: str
    descriptor: tuple[float, ...]
    minimum_quality_delta: float = 0.0


class EvolutionEngine:
    """Evaluate a candidate against a baseline and archive only accepted results."""

    def __init__(
        self,
        ledger: EvidenceLedger,
        archive: PopulationArchive,
        runner: Any,
        *,
        research_orchestrator: ResearchOrchestrator | None = None,
        capability: str | None = None,
        archive_writes_enabled: bool = True,
        evaluation_policy: EvaluationPolicy | None = None,
        stop_file: str | Path | None = None,
        checkpoint_path: str | Path | None = None,
        saturation_controller: SearchSaturationController | None = None,
        lane_recovery_check: Callable[[str, str], bool] | None = None,
    ) -> None:
        if (research_orchestrator is None) != (capability is None):
            raise ValueError("research_orchestrator and capability must be configured together")
        self.ledger = ledger
        self.archive = archive
        self.runner = runner
        self.candidate_attempts = CandidateAttemptRegistry(ledger)
        self.saturation_controller = saturation_controller or SearchSaturationController(ledger)
        self.research_orchestrator = research_orchestrator
        self.capability = capability
        self.archive_writes_enabled = archive_writes_enabled
        self.evaluation_policy = evaluation_policy
        self.stop_file = Path(stop_file) if stop_file is not None else None
        self.checkpoint_path = (
            Path(checkpoint_path) if checkpoint_path is not None else None
        )
        self.lane_recovery_check = lane_recovery_check

    def _verify_ledger(self) -> list[str]:
        problems = self.ledger.verify()
        if self.checkpoint_path is not None:
            problems.extend(
                self.ledger.verify_against_checkpoint(self.checkpoint_path)
            )
        return problems

    def _last_lane_event(self) -> dict[str, Any] | None:
        for event in reversed(self.ledger.events()):
            if event.get("event_type") in {
                "evolution.lane.stopped", "evolution.lane.resumed",
            }:
                return {str(key): value for key, value in event.items()}
        return None

    @property
    def lane_stopped(self) -> bool:
        event = self._last_lane_event()
        return event is not None and event.get("event_type") == "evolution.lane.stopped"

    def stop_lane(self, reason: str) -> None:
        if not reason.strip():
            raise ValueError("lane stop reason must not be empty")
        if self.lane_stopped:
            return
        self.ledger.append(ResearchEvent(
            event_type="evolution.lane.stopped",
            payload={"reason": reason},
        ))

    def resume_lane(self, *, reason: str) -> None:
        """Resume only after machine-verified recovery; never via a human bypass."""
        if not self.lane_stopped:
            raise ValueError("evolution lane is not stopped")
        if not reason.strip():
            raise ValueError("lane resume reason must not be empty")
        if self.stop_file is not None and self.stop_file.exists():
            raise PermissionError("automated recovery denied: stop file is still present")
        if self.lane_recovery_check is None:
            raise PermissionError("automated lane recovery verifier is not configured")
        integrity_problems = self._verify_ledger()
        if integrity_problems:
            raise PermissionError("automated recovery denied: evidence integrity check failed")
        stopped_event = self._last_lane_event()
        stop_reason = str(
            stopped_event.get("payload", {}).get("reason", "unspecified")
            if stopped_event is not None else "unspecified"
        )
        if not self.lane_recovery_check(stop_reason, reason):
            raise PermissionError("automated recovery verifier rejected lane resume")
        self.ledger.append(ResearchEvent(
            event_type="evolution.lane.resumed",
            payload={
                "reason": reason,
                "recovery_verifier": "configured-machine-check",
                "recovered_stop_reason": stop_reason,
            },
        ))

    def _assert_lane_running(self) -> None:
        event = self._last_lane_event()
        if event is not None and event.get("event_type") == "evolution.lane.stopped":
            reason = event.get("payload", {}).get("reason", "unspecified")
            raise RuntimeError(f"evolution lane is stopped: {reason}")
        if self.stop_file is not None and self.stop_file.exists():
            self.stop_lane("out-of-band stop file detected")
            raise RuntimeError("evolution lane stopped by out-of-band stop file")


    def evolve_project_tree(
        self,
        project_root: str | Path,
        *,
        evaluate_tree: Callable[[Path], float],
        experiment_id: str,
        max_candidates: int = 4,
        seed: int = 0,
        max_source_bytes: int = 20 * 1024 * 1024,
        minimum_quality_delta: float = 0.0,
        candidate_output_dir: str | Path | None = None,
    ) -> dict[str, Any]:
        """Evolve an isolated whole project tree with Genesis' native strategy.

        The evaluator must be an independent sandbox (normally Aether_Lab); this method never
        executes candidate code itself and never publishes or changes the supplied project.
        """
        from .mutations import DeterministicPythonMutator

        self._assert_lane_running()
        if (
            not experiment_id.strip()
            or not 1 <= max_candidates <= 8
            or seed < 0
            or not math.isfinite(minimum_quality_delta)
        ):
            raise ValueError("invalid project evolution bounds or experiment identity")
        supplied_root = Path(project_root)
        if supplied_root.is_symlink() or not supplied_root.is_dir():
            raise ValueError("project target must be a real directory")
        root = supplied_root.resolve()
        if not root.is_dir():
            raise ValueError("project target must be a real directory")
        repository_root = Path(__file__).resolve().parents[2]
        tracked = subprocess.run(
            ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
            cwd=repository_root,
            capture_output=True,
            check=True,
        ).stdout.decode("utf-8").split("\0")
        main_bytes = sum(
            (repository_root / name).stat().st_size
            for name in tracked
            if name
            and name != "twin"
            and not name.startswith("twin/")
            and (repository_root / name).is_file()
        )

        def pack(directory: Path) -> bytes:
            buffer = io.BytesIO()
            total = 0
            with tarfile.open(fileobj=buffer, mode="w") as archive:
                for file in sorted(directory.rglob("*")):
                    rel = file.relative_to(directory)
                    ignored = {".git", "node_modules", "__pycache__", ".venv"}
                    if any(part in ignored for part in rel.parts):
                        continue
                    if file.is_symlink():
                        raise ValueError(f"project tree contains symlink: {rel.as_posix()}")
                    if file.is_file():
                        total += file.stat().st_size
                        if total > max_source_bytes or main_bytes + total > max_source_bytes:
                            raise ValueError(
                                "project plus agent main source exceeds configured byte limit"
                            )
                        info = archive.gettarinfo(str(file), arcname=rel.as_posix())
                        info.uid = info.gid = 0
                        info.uname = info.gname = ""
                        info.mtime = 0
                        with file.open("rb") as stream:
                            archive.addfile(info, stream)
            return buffer.getvalue()
        def unpack(data: bytes, destination: Path) -> None:
            with tarfile.open(fileobj=io.BytesIO(data), mode="r:") as archive:
                for member in archive.getmembers():
                    target = (destination / member.name).resolve()
                    if (
                        destination.resolve() not in target.parents
                        and target != destination.resolve()
                    ):
                        raise ValueError("candidate archive path escapes project root")
                    if not member.isfile() and not member.isdir():
                        raise ValueError("candidate archive contains a non-regular entry")
                archive.extractall(destination, filter="data")
        baseline_tree = pack(root)
        with tempfile.TemporaryDirectory(prefix="genesis-project-baseline-") as tmp:
            baseline_root = Path(tmp) / "tree"
            baseline_root.mkdir()
            unpack(baseline_tree, baseline_root)
            baseline_quality = float(evaluate_tree(baseline_root))
        if not math.isfinite(baseline_quality):
            raise ValueError("project baseline evaluator returned a non-finite score")
        baseline_digest = hashlib.sha256(baseline_tree).hexdigest()
        records = {record.candidate_sha256: record for record in self.archive.records()}
        parent = records.get(baseline_digest)
        if parent is None:
            parent = self.archive.register(
                baseline_tree, parent_sha256=None, quality=baseline_quality,
                descriptor=(baseline_quality,), experiment_id=experiment_id + ":baseline",
            )
        output_root = (
            Path(candidate_output_dir).resolve()
            if candidate_output_dir is not None else None
        )
        if output_root is not None:
            output_root.mkdir(parents=True, exist_ok=True)
        proposals: list[tuple[bytes, str]] = []
        mutator = DeterministicPythonMutator(max_candidates=max_candidates)
        ordinal = 0
        source_files = list(root.rglob("*.py"))
        source_files.sort(
            key=lambda item: hashlib.sha256(
                f"{seed}:{item.relative_to(root).as_posix()}".encode()
            ).digest()
        )
        for source_file in source_files:
            relative = source_file.relative_to(root)
            ignored = {".git", "node_modules", "__pycache__", ".venv"}
            if any(part in ignored for part in relative.parts):
                continue
            if source_file.is_symlink():
                raise ValueError(f"project tree contains symlink: {relative.as_posix()}")
            source = source_file.read_bytes()
            digest = hashlib.sha256(source).hexdigest()
            per_file_budget = min(2, max_candidates - len(proposals))
            selected_variants: dict[str, Any] = {}
            for attempt in range(16):
                try:
                    generated = mutator.generate(
                        source,
                        parent_sha256=digest,
                        max_candidates=per_file_budget,
                        seed=seed + ordinal * 17 + attempt,
                    )
                except (ValueError, UnicodeDecodeError):
                    generated = ()
                if not generated:
                    break
                for variant in generated:
                    if variant.mutation_id.endswith("plus-one"):
                        selected_variants.setdefault("plus", variant)
                    elif variant.mutation_id.endswith("minus-one"):
                        selected_variants.setdefault("minus", variant)
                if len(selected_variants) >= per_file_budget:
                    break
            variants = tuple(selected_variants.values())
            for variant in variants:
                with tempfile.TemporaryDirectory(prefix="genesis-project-") as tmp:
                    candidate_root = Path(tmp) / "tree"
                    shutil.copytree(root, candidate_root, ignore=shutil.ignore_patterns(
                        ".git", "node_modules", "__pycache__", ".venv"
                    ))
                    candidate_file = candidate_root / relative
                    candidate_file.write_bytes(variant.source)
                    manifest_path = candidate_root / "MANIFEST.json"
                    if manifest_path.is_file():
                        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
                        rows = []
                        for row in manifest.get("files", []):
                            listed = candidate_root / row["path"]
                            if not listed.is_file() or listed.is_symlink():
                                raise ValueError(
                                    "project manifest contains a missing or unsafe file"
                                )
                            data = listed.read_bytes()
                            rows.append({
                                **row,
                                "bytes": len(data),
                                "sha256": hashlib.sha256(data).hexdigest(),
                            })
                        manifest["files"] = rows
                        manifest["total_bytes"] = sum(row["bytes"] for row in rows)
                        manifest_path.write_text(
                            json.dumps(manifest, indent=2, sort_keys=True) + "\n",
                            encoding="utf-8",
                        )
                    candidate_bytes = pack(candidate_root)
                proposals.append((candidate_bytes, f"{relative.as_posix()}:{variant.mutation_id}"))
                if len(proposals) >= max_candidates:
                    break
            ordinal += 1
            if len(proposals) >= max_candidates:
                break
        results = []
        archived_candidates = []
        for index, (candidate_bytes, mutation_id) in enumerate(proposals):
            with tempfile.TemporaryDirectory(prefix="genesis-project-eval-") as tmp:
                candidate_root = Path(tmp) / "tree"
                candidate_root.mkdir()
                unpack(candidate_bytes, candidate_root)
                quality = float(evaluate_tree(candidate_root))
                if output_root is not None:
                    export = output_root / f"candidate-{index:03d}"
                    shutil.copytree(candidate_root, export)
            if not math.isfinite(quality):
                raise ValueError("project candidate evaluator returned a non-finite score")
            digest = hashlib.sha256(candidate_bytes).hexdigest()
            accepted = quality > baseline_quality + minimum_quality_delta
            archived = None
            if accepted and self.archive_writes_enabled:
                archived = self.archive.register(
                    candidate_bytes, parent_sha256=parent.candidate_sha256,
                    quality=quality, descriptor=(quality,),
                    experiment_id=f"{experiment_id}:{index}:{mutation_id}",
                )
                archived_candidates.append(archived)
            results.append({
                "candidate_sha256": digest,
                "target": mutation_id.split(":", 1)[0],
                "mutation": mutation_id,
                "quality": quality,
                "quality_delta": quality - baseline_quality,
                "accepted": accepted,
                "archived": archived is not None,
            })
        selected_parent = ParentSelector().select([parent, *archived_candidates])
        if self._verify_ledger():
            raise ValueError("evidence ledger integrity check failed after project evolution")
        return {
            "status": "completed",
            "strategy": "genesis.deterministic-python-mutator+population-archive",
            "baseline_sha256": baseline_digest, "baseline_quality": baseline_quality,
            "candidate_count": len(results),
            "selected_parent_sha256": selected_parent.candidate_sha256,
            "candidate_output_dir": str(output_root) if output_root is not None else None,
            "results": results,
        }

    def trial(
        self,
        source: bytes,
        *,
        parent: CandidateRecord,
        request: EvaluationRequest,
        suite: TaskSuite,
        baseline: EvaluationReport,
        experiment_id: str,
        descriptor: tuple[float, ...],
        minimum_quality_delta: float = 0.0,
    ) -> EvolutionTrial:
        self._assert_lane_running()
        integrity_problems = self._verify_ledger()
        if integrity_problems:
            raise ValueError(
                f"evidence ledger integrity check failed: {integrity_problems[0]}"
            )
        archive_records = self.archive.records()
        archived_parent = next(
            (record for record in archive_records
             if record.candidate_sha256 == parent.candidate_sha256),
            None,
        )
        if archived_parent is None:
            raise ValueError("parent candidate is not present in the archive")
        self.archive.source(archived_parent)
        candidate_digest = hashlib.sha256(source).hexdigest()
        if request.candidate_sha256 != candidate_digest:
            raise ValueError("evaluation request does not bind the supplied candidate")
        if baseline.request.candidate_sha256 != archived_parent.candidate_sha256:
            raise ValueError("baseline evaluation is not bound to the selected parent")
        baseline_identity = (
            baseline.request.task_set_id, baseline.request.task_set_version,
            baseline.request.protected_suite_version, baseline.request.seed,
            baseline.request.budget_seconds,
        )
        request_identity = (
            request.task_set_id, request.task_set_version,
            request.protected_suite_version, request.seed, request.budget_seconds,
        )
        if baseline_identity != request_identity:
            raise ValueError("baseline and candidate evaluation requests are not paired")
        if suite.holdout:
            raise ValueError("holdout suites cannot be used for candidate evolution")
        if request.task_set_id != suite.suite_id or request.task_set_version != suite.version:
            raise ValueError("evaluation request does not bind the supplied task suite")
        if suite.protected and request.protected_suite_version != suite.version:
            raise ValueError("evaluation request does not bind the protected suite")
        if not experiment_id.strip() or not descriptor or any(
            not math.isfinite(value) for value in descriptor
        ):
            raise ValueError("experiment identity and finite behavior descriptor are required")
        ledger_events = self.ledger.events()
        existing_events = [
            (sequence, event)
            for sequence, event in enumerate(ledger_events, start=1)
            if event.get("event_type") == "evolution.candidate.compared"
            and event.get("payload", {}).get("experiment_id") == experiment_id
        ]
        if existing_events:
            if len(existing_events) != 1:
                raise ValueError("experiment_id has multiple comparison records")
            existing_sequence, existing = existing_events[0]
            payload = existing["payload"]
            expected_identity = {
                "candidate_sha256": candidate_digest,
                "parent_sha256": parent.candidate_sha256,
                "artifact_sha256": candidate_digest,
                "task_set_id": request.task_set_id,
                "task_set_version": request.task_set_version,
                "protected_suite_version": request.protected_suite_version,
                "seed": request.seed,
                "budget_seconds": request.budget_seconds,
            }
            if any(payload.get(key) != value for key, value in expected_identity.items()):
                raise ValueError("existing experiment record does not match the resumed task")
            report = EvaluationReport(
                evaluator_id=str(payload["evaluator_id"]),
                evaluator_version=str(payload["evaluator_version"]),
                request=request,
                status=str(payload["candidate_status"]),
                metrics=dict(payload["candidate_metrics"]),
                failures=tuple(payload["candidate_failures"]),
            )
            comparison = compare_candidate(
                baseline,
                report,
                minimum_quality_delta=minimum_quality_delta,
                policy=self.evaluation_policy,
            )
            if (
                comparison.accepted != payload.get("accepted")
                or list(comparison.reasons) != payload.get("reasons")
            ):
                raise ValueError("resumed comparison no longer matches its recorded decision")
            archived = next(
                (record for record in archive_records
                 if record.candidate_sha256 == candidate_digest),
                None,
            )
            if (
                payload.get("accepted")
                and payload.get("archive_writes_enabled")
                and self.archive_writes_enabled
            ):
                if archived is None:
                    archived = self.archive.register(
                        source,
                        parent_sha256=parent.candidate_sha256,
                        quality=report.metrics["accuracy"],
                        descriptor=descriptor,
                        experiment_id=experiment_id,
                    )
                elif (
                    archived.parent_sha256 != parent.candidate_sha256
                    or archived.experiment_id != experiment_id
                ):
                    raise ValueError("resumed archive record has conflicting lineage")
            observation_sequence = None
            if self.research_orchestrator is not None and self.capability is not None:
                observation_events = [
                    (sequence, event)
                    for sequence, event in enumerate(self.ledger.events(), start=1)
                    if event.get("event_type") == "self_observation.recorded"
                    and event.get("payload", {}).get("source_experiment_id") == experiment_id
                    and event.get("payload", {}).get("context", {}).get(
                        "candidate_sha256"
                    ) == candidate_digest
                ]
                observation_event = observation_events[0] if observation_events else None
                if len(observation_events) > 1:
                    raise ValueError("experiment has multiple research observations")
                if observation_event is None:
                    feedback_report = report
                    if suite.protected and report.failures:
                        feedback_report = EvaluationReport(
                            evaluator_id=report.evaluator_id,
                            evaluator_version=report.evaluator_version,
                            request=report.request,
                            status=report.status,
                            metrics=dict(report.metrics),
                            failures=("protected suite case-level failures withheld",),
                        )
                    observation = self.research_orchestrator.ingest_evaluation(
                        self.capability, experiment_id, feedback_report
                    )
                    observation_sequence = int(observation["seq"])
                else:
                    observation_sequence = observation_event[0]
            integrity_problems = self._verify_ledger()
            if integrity_problems:
                raise ValueError(
                    "evidence ledger integrity check failed after recovery: "
                    f"{integrity_problems[0]}"
                )
            return EvolutionTrial(
                report, comparison, archived, existing_sequence, observation_sequence
            )
        if any(record.candidate_sha256 == candidate_digest for record in archive_records):
            self.ledger.append(ResearchEvent(
                event_type="evolution.candidate.attempt.duplicate_rejected",
                payload={
                    "candidate_sha256": candidate_digest,
                    "experiment_id": experiment_id,
                    "previous_status": "archived",
                },
            ))
            raise ValueError("candidate is already registered; archived source is not reusable")
        self.candidate_attempts.begin(
            source,
            experiment_id=experiment_id,
            parent_sha256=parent.candidate_sha256,
            suite_sha256=suite.digest,
            seed=request.seed,
        )
        artifact = self.archive.artifacts.put(source)
        try:
            report = self.runner.evaluate(request, suite, source)
        except WorkerCleanupError:
            self.stop_lane("worker termination or cleanup could not be verified")
            raise
        if report.request != request or report.request.candidate_sha256 != candidate_digest:
            raise ValueError("evaluator report does not bind the submitted request and candidate")
        comparison = compare_candidate(
            baseline,
            report,
            minimum_quality_delta=minimum_quality_delta,
            policy=self.evaluation_policy,
        )
        event = self.ledger.append(ResearchEvent(
            event_type="evolution.candidate.compared",
            payload={
                "candidate_sha256": report.request.candidate_sha256,
                "parent_sha256": parent.candidate_sha256,
                "experiment_id": experiment_id,
                "artifact_sha256": artifact.sha256,
                "accepted": comparison.accepted,
                "reasons": list(comparison.reasons),
                "quality_delta": comparison.quality_delta
                if math.isfinite(comparison.quality_delta) else None,
                "candidate_status": report.status,
                "candidate_metrics": report.metrics,
                "candidate_failures": list(report.failures),
                "baseline_metrics": baseline.metrics,
                "evaluator_id": report.evaluator_id,
                "evaluator_version": report.evaluator_version,
                "task_set_id": request.task_set_id,
                "task_set_version": request.task_set_version,
                "seed": request.seed,
                "protected_suite_version": request.protected_suite_version,
                "budget_seconds": request.budget_seconds,
                "archive_writes_enabled": self.archive_writes_enabled,
                "evaluation_policy_id": (
                    self.evaluation_policy.policy_id if self.evaluation_policy else None
                ),
                "evaluation_policy_version": (
                    self.evaluation_policy.version if self.evaluation_policy else None
                ),
            },
        ))
        self.candidate_attempts.finish(
            candidate_digest,
            experiment_id=experiment_id,
            status=report.status,
            accepted=comparison.accepted,
            quality_delta=(
                comparison.quality_delta if math.isfinite(comparison.quality_delta) else None
            ),
        )
        archived = None
        if comparison.accepted and self.archive_writes_enabled:
            archived = self.archive.register(
                source,
                parent_sha256=parent.candidate_sha256,
                quality=report.metrics["accuracy"],
                descriptor=descriptor,
                experiment_id=experiment_id,
            )
        observation_sequence = None
        if self.research_orchestrator is not None and self.capability is not None:
            feedback_report = report
            if suite.protected and report.failures:
                feedback_report = EvaluationReport(
                    evaluator_id=report.evaluator_id,
                    evaluator_version=report.evaluator_version,
                    request=report.request,
                    status=report.status,
                    metrics=dict(report.metrics),
                    failures=("protected suite case-level failures withheld",),
                )
            observation = self.research_orchestrator.ingest_evaluation(
                self.capability, experiment_id, feedback_report
            )
            observation_sequence = int(observation["seq"])
        integrity_problems = self._verify_ledger()
        if integrity_problems:
            raise ValueError(
                f"evidence ledger integrity check failed after trial: {integrity_problems[0]}"
            )
        return EvolutionTrial(
            report, comparison, archived, event["seq"], observation_sequence
        )

    def trial_batch_queued(
        self,
        specs: Sequence[CandidateTrialSpec],
        *,
        parent: CandidateRecord,
        suite: TaskSuite,
        baseline: EvaluationReport,
        batch_id: str,
        queue: ExperimentQueue,
        worker_id: str = "evolution-coordinator",
        max_candidates: int = 3,
        max_total_budget_seconds: int = 30,
        max_attempts: int = 3,
        direction_id: str | None = None,
    ) -> tuple[EvolutionTrial, ...]:
        """Run a resumable batch through the evidence-backed lease queue."""
        self._assert_lane_running()
        if direction_id is not None and self.saturation_controller.is_parked(direction_id):
            raise RuntimeError(f"search direction {direction_id} is parked")
        if queue.ledger is not self.ledger:
            raise ValueError("experiment queue must use the evolution evidence ledger")
        if not batch_id.strip() or len(batch_id) > 128:
            raise ValueError("batch_id must contain between one and 128 characters")
        if not worker_id.strip() or len(worker_id) > 128:
            raise ValueError("worker_id must contain between one and 128 characters")
        if max_candidates <= 0 or max_total_budget_seconds <= 0:
            raise ValueError("batch limits must be positive")
        if not 1 <= max_attempts <= 10:
            raise ValueError("max_attempts must be between one and ten")
        if suite.holdout:
            raise ValueError("holdout suites cannot be used for candidate evolution")
        if not specs or len(specs) > max_candidates:
            raise ValueError("candidate batch is empty or exceeds its count limit")
        integrity_problems = self._verify_ledger()
        if integrity_problems:
            raise ValueError(
                "evidence ledger integrity check failed before queued batch: "
                f"{integrity_problems[0]}"
            )
        digests = [hashlib.sha256(spec.source).hexdigest() for spec in specs]
        if len(set(digests)) != len(digests):
            raise ValueError("candidate batch contains duplicate source artifacts")
        total_budget = sum(spec.request.budget_seconds for spec in specs)
        if total_budget > max_total_budget_seconds:
            raise ValueError("candidate batch exceeds its total time budget")
        if max(spec.request.budget_seconds for spec in specs) > 3570:
            raise ValueError("queued trial budget must leave room for a bounded lease")
        if baseline.request.candidate_sha256 != parent.candidate_sha256:
            raise ValueError("queued batch baseline is not bound to the selected parent")
        if any(
            spec.request.candidate_sha256 != digest
            for spec, digest in zip(specs, digests, strict=True)
        ):
            raise ValueError("queued candidate request does not bind its source")
        if any(
            (
                spec.request.task_set_id,
                spec.request.task_set_version,
                spec.request.protected_suite_version,
                spec.request.seed,
                spec.request.budget_seconds,
            )
            != (
                baseline.request.task_set_id,
                baseline.request.task_set_version,
                baseline.request.protected_suite_version,
                baseline.request.seed,
                baseline.request.budget_seconds,
            )
            for spec in specs
        ):
            raise ValueError("queued candidate requests must share the baseline identity")
        if suite.holdout:
            raise ValueError("holdout suites cannot be used for candidate evolution")
        if (
            suite.suite_id != baseline.request.task_set_id
            or suite.version != baseline.request.task_set_version
            or (suite.protected and suite.version != baseline.request.protected_suite_version)
        ):
            raise ValueError("queued batch suite does not match the pinned baseline")
        specs_by_task: dict[str, CandidateTrialSpec] = {}
        task_ids: list[str] = []
        for spec, digest in zip(specs, digests, strict=True):
            if not spec.experiment_id.strip() or not spec.descriptor or any(
                not math.isfinite(value) for value in spec.descriptor
            ):
                raise ValueError("queued trial identity and finite descriptor are required")
            artifact = self.archive.artifacts.put(spec.source)
            task_id = hashlib.sha256(f"{batch_id}:{digest}".encode()).hexdigest()
            payload = {
                "batch_id": batch_id,
                "candidate_sha256": digest,
                "artifact_sha256": artifact.sha256,
                "parent_sha256": parent.candidate_sha256,
                "experiment_id": spec.experiment_id,
                "task_set_id": spec.request.task_set_id,
                "task_set_version": spec.request.task_set_version,
                "seed": spec.request.seed,
                "protected_suite_version": spec.request.protected_suite_version,
                "budget_seconds": spec.request.budget_seconds,
                "descriptor": list(spec.descriptor),
                "minimum_quality_delta": spec.minimum_quality_delta,
            }
            queue.enqueue(task_id, payload, max_attempts=max_attempts)
            specs_by_task[task_id] = spec
            task_ids.append(task_id)
        started = next(
            (
                event for event in self.ledger.events()
                if event.get("event_type") == "evolution.batch.started"
                and event.get("payload", {}).get("batch_id") == batch_id
            ),
            None,
        )
        expected_start = {
            "batch_id": batch_id,
            "parent_sha256": parent.candidate_sha256,
            "candidate_sha256": digests,
            "candidate_count": len(specs),
            "allocated_budget_seconds": total_budget,
        }
        if started is None:
            self.ledger.append(ResearchEvent(
                event_type="evolution.batch.started",
                payload=expected_start,
            ))
        elif any(
            started.get("payload", {}).get(key) != value
            for key, value in expected_start.items()
        ):
            raise ValueError("batch_id already exists with different candidate parameters")
        lease_seconds = max(
            60.0, float(max(spec.request.budget_seconds for spec in specs) + 30)
        )
        while True:
            states = {task_id: queue.get(task_id) for task_id in task_ids}
            dead = [
                task_id for task_id, state in states.items()
                if state.status == "dead_letter"
            ]
            if dead:
                raise RuntimeError(f"queued batch contains dead-letter task {dead[0]}")
            if all(state.status == "completed" for state in states.values()):
                break
            lease = queue.claim(
                worker_id, lease_seconds=lease_seconds, task_ids=task_ids
            )
            if lease is None:
                raise RuntimeError(
                    "queued batch has pending or leased work unavailable to this worker"
                )
            task_id = lease.state.task_id
            claimed_spec = specs_by_task.get(task_id)
            if claimed_spec is None:
                raise ValueError("queue returned a task outside the requested batch")
            payload = lease.state.payload
            source = self.archive.artifacts.get(str(payload["artifact_sha256"]))
            if hashlib.sha256(source).hexdigest() != payload["candidate_sha256"]:
                queue.fail(
                    task_id, worker_id, lease.lease_token,
                    "candidate artifact digest mismatch", retryable=False,
                )
                raise ValueError("queued candidate artifact digest mismatch")
            try:
                trial = self.trial(
                    source,
                    parent=parent,
                    request=claimed_spec.request,
                    suite=suite,
                    baseline=baseline,
                    experiment_id=claimed_spec.experiment_id,
                    descriptor=claimed_spec.descriptor,
                    minimum_quality_delta=claimed_spec.minimum_quality_delta,
                )
                queue.complete(
                    task_id,
                    worker_id,
                    lease.lease_token,
                    {
                        "candidate_sha256": trial.report.request.candidate_sha256,
                        "event_sequence": trial.event_sequence,
                        "status": trial.report.status,
                        "accepted": trial.comparison.accepted,
                        "archived": trial.archived_candidate is not None,
                    },
                )
            except Exception as exc:
                try:
                    queue.fail(
                        task_id,
                        worker_id,
                        lease.lease_token,
                        f"coordinator failure: {type(exc).__name__}",
                        retryable=False,
                    )
                except ValueError:
                    pass
                self.ledger.append(ResearchEvent(
                    event_type="evolution.batch.failed",
                    payload={
                        "batch_id": batch_id,
                        "completed_trials": sum(
                            state.status == "completed"
                            for state in queue.list()
                            if state.task_id in task_ids
                        ),
                        "error_type": type(exc).__name__,
                    },
                ))
                self.stop_lane(f"queued batch {batch_id} stopped after {type(exc).__name__}")
                raise
        results = tuple(
            self.trial(
                spec.source,
                parent=parent,
                request=spec.request,
                suite=suite,
                baseline=baseline,
                experiment_id=spec.experiment_id,
                descriptor=spec.descriptor,
                minimum_quality_delta=spec.minimum_quality_delta,
            )
            for spec in specs
        )
        completed = next(
            (
                event for event in self.ledger.events()
                if event.get("event_type") == "evolution.batch.completed"
                and event.get("payload", {}).get("batch_id") == batch_id
            ),
            None,
        )
        if completed is None:
            self.ledger.append(ResearchEvent(
                event_type="evolution.batch.completed",
                payload={
                    "batch_id": batch_id,
                    "completed_trials": len(results),
                    "accepted_trials": sum(item.comparison.accepted for item in results),
                    "archived_candidates": sum(
                        item.archived_candidate is not None for item in results
                    ),
                    "observation_sequences": [
                        item.observation_sequence for item in results
                    ],
                },
            ))
        if direction_id is not None:
            self.saturation_controller.observe_window(
                direction_id,
                batch_id,
                [item.report.request.candidate_sha256 for item in results],
                sum(item.comparison.accepted for item in results),
                [
                    item.comparison.quality_delta
                    for item in results
                    if math.isfinite(item.comparison.quality_delta)
                ],
            )
        integrity_problems = self._verify_ledger()
        if integrity_problems:
            raise ValueError(
                "evidence ledger integrity check failed after queued batch: "
                f"{integrity_problems[0]}"
            )
        return results

    def trial_batch(
        self,
        specs: Sequence[CandidateTrialSpec],
        *,
        parent: CandidateRecord,
        suite: TaskSuite,
        baseline: EvaluationReport,
        batch_id: str,
        max_candidates: int = 3,
        max_total_budget_seconds: int = 30,
        direction_id: str | None = None,
    ) -> tuple[EvolutionTrial, ...]:
        """Execute a bounded sequential batch with a fresh runner workspace per child."""
        self._assert_lane_running()
        if direction_id is not None and self.saturation_controller.is_parked(direction_id):
            raise RuntimeError(f"search direction {direction_id} is parked")
        if not batch_id.strip():
            raise ValueError("batch_id must not be empty")
        if max_candidates <= 0 or max_total_budget_seconds <= 0:
            raise ValueError("batch limits must be positive")
        if not specs or len(specs) > max_candidates:
            raise ValueError("candidate batch is empty or exceeds its count limit")
        integrity_problems = self._verify_ledger()
        if integrity_problems:
            raise ValueError(
                f"evidence ledger integrity check failed before batch: {integrity_problems[0]}"
            )
        digests = [hashlib.sha256(spec.source).hexdigest() for spec in specs]
        if len(set(digests)) != len(digests):
            raise ValueError("candidate batch contains duplicate source artifacts")
        total_budget = sum(spec.request.budget_seconds for spec in specs)
        if total_budget > max_total_budget_seconds:
            raise ValueError("candidate batch exceeds its total time budget")
        self.ledger.append(ResearchEvent(
            event_type="evolution.batch.started",
            payload={
                "batch_id": batch_id,
                "parent_sha256": parent.candidate_sha256,
                "candidate_sha256": digests,
                "candidate_count": len(specs),
                "allocated_budget_seconds": total_budget,
            },
        ))
        results: list[EvolutionTrial] = []
        try:
            for spec in specs:
                self._assert_lane_running()
                results.append(self.trial(
                    spec.source,
                    parent=parent,
                    request=spec.request,
                    suite=suite,
                    baseline=baseline,
                    experiment_id=spec.experiment_id,
                    descriptor=spec.descriptor,
                    minimum_quality_delta=spec.minimum_quality_delta,
                ))
        except Exception as exc:
            self.ledger.append(ResearchEvent(
                event_type="evolution.batch.failed",
                payload={
                    "batch_id": batch_id,
                    "completed_trials": len(results),
                    "error_type": type(exc).__name__,
                },
            ))
            self.stop_lane(f"batch {batch_id} stopped after {type(exc).__name__}")
            raise
        self.ledger.append(ResearchEvent(
            event_type="evolution.batch.completed",
            payload={
                "batch_id": batch_id,
                "completed_trials": len(results),
                "accepted_trials": sum(item.comparison.accepted for item in results),
                "archived_candidates": sum(
                    item.archived_candidate is not None for item in results
                ),
                "observation_sequences": [
                    item.observation_sequence for item in results
                ],
            },
        ))
        if direction_id is not None:
            self.saturation_controller.observe_window(
                direction_id,
                batch_id,
                [item.report.request.candidate_sha256 for item in results],
                sum(item.comparison.accepted for item in results),
                [
                    item.comparison.quality_delta
                    for item in results
                    if math.isfinite(item.comparison.quality_delta)
                ],
            )
        integrity_problems = self._verify_ledger()
        if integrity_problems:
            raise ValueError(
                f"evidence ledger integrity check failed after batch: {integrity_problems[0]}"
            )
        return tuple(results)
