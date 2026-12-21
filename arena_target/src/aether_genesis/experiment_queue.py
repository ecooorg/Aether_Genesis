"""Event-sourced experiment queue with leases, retries and crash recovery."""
from __future__ import annotations

import hashlib
import json
import math
import secrets
import time
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Any

from .contracts import ResearchEvent
from .evidence import EvidenceLedger

_MAX_PAYLOAD_BYTES = 1_000_000
_MAX_RESULT_BYTES = 64_000
_MAX_TRANSITION_RETRIES = 5


class QueueConflictError(RuntimeError):
    """Raised when concurrent queue writers repeatedly race on the ledger head."""


class _ConcurrentQueueUpdate(Exception):
    pass


@dataclass(frozen=True, slots=True)
class QueueTaskState:
    task_id: str
    payload: dict[str, Any]
    payload_sha256: str
    priority: int
    max_attempts: int
    attempts: int
    status: str
    created_at: float
    available_at: float
    worker_id: str | None
    lease_expires_at: float | None
    result: dict[str, Any] | None
    error: str | None


@dataclass(frozen=True, slots=True)
class LeasedTask:
    state: QueueTaskState
    lease_token: str


@dataclass(slots=True)
class _TaskRecord:
    task_id: str
    payload: dict[str, Any]
    payload_sha256: str
    priority: int
    max_attempts: int
    attempts: int
    status: str
    created_at: float
    available_at: float
    worker_id: str | None = None
    lease_token_sha256: str | None = None
    lease_expires_at: float | None = None
    result: dict[str, Any] | None = None
    result_sha256: str | None = None
    error: str | None = None


def _canonical(value: dict[str, Any]) -> str:
    return json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False
    )


class ExperimentQueue:
    """Durable queue whose only source of truth is the append-only evidence ledger."""

    def __init__(
        self,
        ledger: EvidenceLedger,
        *,
        clock: Callable[[], float] | None = None,
        token_factory: Callable[[], str] | None = None,
    ) -> None:
        self.ledger = ledger
        self.clock = clock or time.time
        self.token_factory = token_factory or (lambda: secrets.token_urlsafe(32))

    def _snapshot(self) -> tuple[dict[str, _TaskRecord], int]:
        problems = self.ledger.verify()
        if problems:
            raise ValueError(f"queue evidence ledger integrity check failed: {problems[0]}")
        events, head_seq = self.ledger.snapshot()
        records: dict[str, _TaskRecord] = {}
        try:
            for event in events:
                event_type = event.get("event_type")
                payload = event.get("payload", {})
                if event_type == "queue.task.enqueued":
                    task_id = str(payload["task_id"])
                    if task_id in records:
                        raise ValueError("duplicate queue enqueue event")
                    task_payload = payload["task_payload"]
                    if not isinstance(task_payload, dict):
                        raise ValueError("queued task payload is not an object")
                    encoded_payload = _canonical(task_payload)
                    payload_digest = hashlib.sha256(
                        encoded_payload.encode("utf-8")
                    ).hexdigest()
                    if payload_digest != payload["payload_sha256"]:
                        raise ValueError("queued task payload digest mismatch")
                    priority = payload["priority"]
                    max_attempts = payload["max_attempts"]
                    if (
                        isinstance(priority, bool)
                        or not isinstance(priority, int)
                        or not -100 <= priority <= 100
                        or isinstance(max_attempts, bool)
                        or not isinstance(max_attempts, int)
                        or not 1 <= max_attempts <= 10
                    ):
                        raise ValueError("queued task limits are malformed")
                    records[task_id] = _TaskRecord(
                        task_id=task_id,
                        payload=task_payload,
                        payload_sha256=payload_digest,
                        priority=priority,
                        max_attempts=max_attempts,
                        attempts=0,
                        status="pending",
                        created_at=self._timestamp(float(payload["created_at"]), "created_at"),
                        available_at=self._timestamp(
                            float(payload["available_at"]), "available_at"
                        ),
                    )
                elif event_type == "queue.task.leased":
                    record = records[str(payload["task_id"])]
                    attempts = int(payload["attempts"])
                    if record.status != "pending" or attempts != record.attempts + 1:
                        raise ValueError("invalid queue lease transition")
                    if attempts > record.max_attempts:
                        raise ValueError("queue lease exceeds the retry budget")
                    record.status = "leased"
                    record.attempts = attempts
                    record.worker_id = str(payload["worker_id"])
                    record.lease_token_sha256 = str(payload["lease_token_sha256"])
                    record.lease_expires_at = float(payload["lease_expires_at"])
                elif event_type == "queue.tasks.recovered":
                    for recovered in payload["tasks"]:
                        record = records[str(recovered["task_id"])]
                        expected_status = (
                            "pending" if record.attempts < record.max_attempts else "dead_letter"
                        )
                        if (
                            record.status != "leased"
                            or recovered.get("status") != expected_status
                            or int(recovered.get("attempts", -1)) != record.attempts
                        ):
                            raise ValueError("invalid expired-lease recovery transition")
                        record.status = expected_status
                        record.available_at = self._timestamp(
                            float(payload["recovered_at"]), "recovered_at"
                        )
                        record.worker_id = None
                        record.lease_token_sha256 = None
                        record.lease_expires_at = None
                        record.error = "worker lease expired"
                elif event_type == "queue.task.lease_renewed":
                    record = records[str(payload["task_id"])]
                    if (
                        record.status != "leased"
                        or payload.get("worker_id") != record.worker_id
                        or payload.get("lease_token_sha256") != record.lease_token_sha256
                    ):
                        raise ValueError("invalid lease renewal transition")
                    renewed_expiry = self._timestamp(
                        float(payload["lease_expires_at"]), "lease_expires_at"
                    )
                    if record.lease_expires_at is None or renewed_expiry <= record.lease_expires_at:
                        raise ValueError("lease renewal must extend the current lease")
                    record.lease_expires_at = renewed_expiry
                elif event_type == "queue.task.completed":
                    record = records[str(payload["task_id"])]
                    result = payload["result"]
                    if (
                        record.status != "leased"
                        or payload.get("worker_id") != record.worker_id
                        or payload.get("lease_token_sha256") != record.lease_token_sha256
                        or not isinstance(result, dict)
                    ):
                        raise ValueError("invalid queue completion transition")
                    result_digest = hashlib.sha256(_canonical(result).encode("utf-8")).hexdigest()
                    if result_digest != payload["result_sha256"]:
                        raise ValueError("queued result digest mismatch")
                    record.status = "completed"
                    record.result = result
                    record.result_sha256 = result_digest
                    record.worker_id = None
                    record.lease_token_sha256 = None
                    record.lease_expires_at = None
                    record.error = None
                elif event_type == "queue.task.failed":
                    record = records[str(payload["task_id"])]
                    status = str(payload["status"])
                    if (
                        record.status != "leased"
                        or payload.get("worker_id") != record.worker_id
                        or payload.get("lease_token_sha256") != record.lease_token_sha256
                        or status not in {"pending", "dead_letter"}
                        or (status == "pending" and record.attempts >= record.max_attempts)
                    ):
                        raise ValueError("invalid queue failure transition")
                    record.status = status
                    record.available_at = self._timestamp(
                        float(payload["available_at"]), "available_at"
                    )
                    record.error = str(payload["error"])
                    record.worker_id = None
                    record.lease_token_sha256 = None
                    record.lease_expires_at = None
                elif event_type == "queue.task.cancelled":
                    record = records[str(payload["task_id"])]
                    if record.status not in {"pending", "leased"}:
                        raise ValueError("invalid queue cancellation transition")
                    record.status = "cancelled"
                    record.error = str(payload["reason"])
                    record.worker_id = None
                    record.lease_token_sha256 = None
                    record.lease_expires_at = None
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"queue event history is malformed: {exc}") from None
        return records, head_seq

    @staticmethod
    def _view(record: _TaskRecord) -> QueueTaskState:
        payload = json.loads(_canonical(record.payload))
        result = json.loads(_canonical(record.result)) if record.result is not None else None
        return QueueTaskState(
            task_id=record.task_id,
            payload=payload,
            payload_sha256=record.payload_sha256,
            priority=record.priority,
            max_attempts=record.max_attempts,
            attempts=record.attempts,
            status=record.status,
            created_at=record.created_at,
            available_at=record.available_at,
            worker_id=record.worker_id,
            lease_expires_at=record.lease_expires_at,
            result=result,
            error=record.error,
        )

    def _append(self, event: ResearchEvent, expected_head_seq: int) -> None:
        try:
            self.ledger.append(event, expected_head_seq=expected_head_seq)
        except ValueError as exc:
            if "ledger head changed" in str(exc):
                raise _ConcurrentQueueUpdate from None
            raise

    @staticmethod
    def _timestamp(value: float, name: str) -> float:
        if (
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not math.isfinite(value)
            or value < 0
        ):
            raise ValueError(f"{name} must be a finite non-negative timestamp")
        return float(value)

    def enqueue(
        self,
        task_id: str,
        payload: dict[str, Any],
        *,
        priority: int = 0,
        max_attempts: int = 3,
        available_at: float | None = None,
        now: float | None = None,
    ) -> QueueTaskState:
        if not isinstance(task_id, str) or not task_id.strip() or len(task_id) > 128:
            raise ValueError("task_id must contain between one and 128 characters")
        if (
            isinstance(priority, bool) or not isinstance(priority, int)
            or not -100 <= priority <= 100
        ):
            raise ValueError("priority must be an integer between -100 and 100")
        if (
            isinstance(max_attempts, bool) or not isinstance(max_attempts, int)
            or not 1 <= max_attempts <= 10
        ):
            raise ValueError("max_attempts must be between one and ten")
        if not isinstance(payload, dict):
            raise ValueError("task payload must be a JSON object")
        current = self._timestamp(self.clock() if now is None else now, "now")
        ready_at = self._timestamp(
            current if available_at is None else available_at, "available_at"
        )
        try:
            encoded = _canonical(payload)
        except (TypeError, ValueError):
            raise ValueError("task payload must be finite JSON") from None
        if len(encoded.encode("utf-8")) > _MAX_PAYLOAD_BYTES:
            raise ValueError("task payload exceeds the one-megabyte limit")
        payload_sha256 = hashlib.sha256(encoded.encode("utf-8")).hexdigest()
        for _ in range(_MAX_TRANSITION_RETRIES):
            records, head_seq = self._snapshot()
            existing = records.get(task_id)
            if existing is not None:
                if (
                    existing.payload_sha256 != payload_sha256
                    or existing.priority != priority
                    or existing.max_attempts != max_attempts
                ):
                    raise ValueError("task_id already exists with different enqueue parameters")
                return self._view(existing)
            event = ResearchEvent(
                event_type="queue.task.enqueued",
                payload={
                    "task_id": task_id,
                    "task_payload": json.loads(encoded),
                    "payload_sha256": payload_sha256,
                    "priority": priority,
                    "max_attempts": max_attempts,
                    "created_at": current,
                    "available_at": ready_at,
                },
                provenance={"task_id": task_id},
            )
            try:
                self._append(event, head_seq)
            except _ConcurrentQueueUpdate:
                continue
            return self.get(task_id)
        raise QueueConflictError("enqueue could not acquire a stable evidence-ledger head")

    def recover_expired(self, *, now: float | None = None) -> tuple[str, ...]:
        current = self._timestamp(self.clock() if now is None else now, "now")
        for _ in range(_MAX_TRANSITION_RETRIES):
            records, head_seq = self._snapshot()
            expired = sorted(
                (
                    record for record in records.values()
                    if record.status == "leased"
                    and record.lease_expires_at is not None
                    and record.lease_expires_at <= current
                ),
                key=lambda record: record.task_id,
            )
            if not expired:
                return ()
            recovered = [
                {
                    "task_id": record.task_id,
                    "status": (
                        "pending" if record.attempts < record.max_attempts else "dead_letter"
                    ),
                    "attempts": record.attempts,
                }
                for record in expired
            ]
            event = ResearchEvent(
                event_type="queue.tasks.recovered",
                payload={"recovered_at": current, "tasks": recovered},
                provenance={"task_ids": [record.task_id for record in expired]},
            )
            try:
                self._append(event, head_seq)
            except _ConcurrentQueueUpdate:
                continue
            return tuple(record.task_id for record in expired)
        raise QueueConflictError("lease recovery could not acquire a stable ledger head")

    def claim(
        self,
        worker_id: str,
        *,
        lease_seconds: float = 60.0,
        now: float | None = None,
        task_ids: Sequence[str] | None = None,
    ) -> LeasedTask | None:
        if not isinstance(worker_id, str) or not worker_id.strip() or len(worker_id) > 128:
            raise ValueError("worker_id must contain between one and 128 characters")
        if (
            isinstance(lease_seconds, bool)
            or not isinstance(lease_seconds, (int, float))
            or not math.isfinite(lease_seconds)
            or not 1.0 <= lease_seconds <= 3600.0
        ):
            raise ValueError("lease_seconds must be between one and 3600")
        current = self._timestamp(self.clock() if now is None else now, "now")
        selected_ids = None if task_ids is None else set(task_ids)
        if selected_ids is not None and (
            not selected_ids
            or any(
                not isinstance(item, str) or not item.strip() or len(item) > 128
                for item in selected_ids
            )
        ):
            raise ValueError("task_ids must contain valid task identifiers")
        for _ in range(_MAX_TRANSITION_RETRIES):
            self.recover_expired(now=current)
            records, head_seq = self._snapshot()
            pending = [
                record for record in records.values()
                if record.status == "pending" and record.available_at <= current
                and (selected_ids is None or record.task_id in selected_ids)
            ]
            if not pending:
                return None
            selected = sorted(
                pending,
                key=lambda record: (-record.priority, record.created_at, record.task_id),
            )[0]
            token = self.token_factory()
            if not token:
                raise RuntimeError("lease token generator returned an empty token")
            lease_expires_at = current + lease_seconds
            event = ResearchEvent(
                event_type="queue.task.leased",
                payload={
                    "task_id": selected.task_id,
                    "worker_id": worker_id,
                    "lease_token_sha256": hashlib.sha256(token.encode("utf-8")).hexdigest(),
                    "lease_expires_at": lease_expires_at,
                    "attempts": selected.attempts + 1,
                },
                provenance={"task_id": selected.task_id, "worker_id": worker_id},
            )
            try:
                self._append(event, head_seq)
            except _ConcurrentQueueUpdate:
                continue
            selected.attempts += 1
            selected.status = "leased"
            selected.worker_id = worker_id
            selected.lease_token_sha256 = hashlib.sha256(token.encode("utf-8")).hexdigest()
            selected.lease_expires_at = lease_expires_at
            return LeasedTask(self._view(selected), token)
        raise QueueConflictError("claim could not acquire a stable evidence-ledger head")

    def renew(
        self,
        task_id: str,
        worker_id: str,
        lease_token: str,
        *,
        lease_seconds: float = 60.0,
        now: float | None = None,
    ) -> QueueTaskState:
        if (
            isinstance(lease_seconds, bool)
            or not isinstance(lease_seconds, (int, float))
            or not math.isfinite(lease_seconds)
            or not 1.0 <= lease_seconds <= 3600.0
        ):
            raise ValueError("lease_seconds must be between one and 3600")
        current = self._timestamp(self.clock() if now is None else now, "now")
        token_sha256 = hashlib.sha256(lease_token.encode("utf-8")).hexdigest()
        for _ in range(_MAX_TRANSITION_RETRIES):
            records, head_seq = self._snapshot()
            record = records.get(task_id)
            if (
                record is None
                or record.status != "leased"
                or record.worker_id != worker_id
                or record.lease_token_sha256 != token_sha256
            ):
                raise ValueError("task lease is not owned by this worker")
            if record.lease_expires_at is None or record.lease_expires_at <= current:
                self.recover_expired(now=current)
                raise ValueError("task lease has expired")
            renewed_expiry = max(record.lease_expires_at, current + lease_seconds)
            event = ResearchEvent(
                event_type="queue.task.lease_renewed",
                payload={
                    "task_id": task_id,
                    "worker_id": worker_id,
                    "lease_token_sha256": token_sha256,
                    "lease_expires_at": renewed_expiry,
                },
                provenance={"task_id": task_id, "worker_id": worker_id},
            )
            try:
                self._append(event, head_seq)
            except _ConcurrentQueueUpdate:
                continue
            return self.get(task_id)
        raise QueueConflictError("lease renewal could not acquire a stable evidence-ledger head")

    def complete(
        self,
        task_id: str,
        worker_id: str,
        lease_token: str,
        result: dict[str, Any],
        *,
        now: float | None = None,
    ) -> QueueTaskState:
        current = self._timestamp(self.clock() if now is None else now, "now")
        if not isinstance(result, dict):
            raise ValueError("task result must be a JSON object")
        try:
            encoded = _canonical(result)
        except (TypeError, ValueError):
            raise ValueError("task result must be finite JSON") from None
        if len(encoded.encode("utf-8")) > _MAX_RESULT_BYTES:
            raise ValueError("task result exceeds the 64-kilobyte limit")
        result_sha256 = hashlib.sha256(encoded.encode("utf-8")).hexdigest()
        token_sha256 = hashlib.sha256(lease_token.encode("utf-8")).hexdigest()
        for _ in range(_MAX_TRANSITION_RETRIES):
            records, head_seq = self._snapshot()
            record = records.get(task_id)
            if (
                record is None
                or record.status != "leased"
                or record.worker_id != worker_id
                or record.lease_token_sha256 != token_sha256
            ):
                raise ValueError("task lease is not owned by this worker")
            if record.lease_expires_at is None or record.lease_expires_at <= current:
                self.recover_expired(now=current)
                raise ValueError("task lease has expired")
            event = ResearchEvent(
                event_type="queue.task.completed",
                payload={
                    "task_id": task_id,
                    "worker_id": worker_id,
                    "lease_token_sha256": token_sha256,
                    "result": json.loads(encoded),
                    "result_sha256": result_sha256,
                },
                provenance={"task_id": task_id, "worker_id": worker_id},
            )
            try:
                self._append(event, head_seq)
            except _ConcurrentQueueUpdate:
                continue
            return self.get(task_id)
        raise QueueConflictError("completion could not acquire a stable evidence-ledger head")

    def fail(
        self,
        task_id: str,
        worker_id: str,
        lease_token: str,
        error: str,
        *,
        retryable: bool,
        retry_delay_seconds: float = 0.0,
        now: float | None = None,
    ) -> QueueTaskState:
        if not error.strip() or len(error) > 512:
            raise ValueError("task error must contain between one and 512 characters")
        if (
            isinstance(retry_delay_seconds, bool)
            or not isinstance(retry_delay_seconds, (int, float))
            or not math.isfinite(retry_delay_seconds)
            or not 0.0 <= retry_delay_seconds <= 86_400.0
        ):
            raise ValueError("retry delay must be between zero and 86400 seconds")
        current = self._timestamp(self.clock() if now is None else now, "now")
        token_sha256 = hashlib.sha256(lease_token.encode("utf-8")).hexdigest()
        for _ in range(_MAX_TRANSITION_RETRIES):
            records, head_seq = self._snapshot()
            record = records.get(task_id)
            if (
                record is None
                or record.status != "leased"
                or record.worker_id != worker_id
                or record.lease_token_sha256 != token_sha256
            ):
                raise ValueError("task lease is not owned by this worker")
            if record.lease_expires_at is None or record.lease_expires_at <= current:
                self.recover_expired(now=current)
                raise ValueError("task lease has expired")
            status = (
                "pending"
                if retryable and record.attempts < record.max_attempts
                else "dead_letter"
            )
            available_at = current + retry_delay_seconds if status == "pending" else current
            event = ResearchEvent(
                event_type="queue.task.failed",
                payload={
                    "task_id": task_id,
                    "worker_id": worker_id,
                    "lease_token_sha256": token_sha256,
                    "status": status,
                    "available_at": available_at,
                    "error": error,
                },
                provenance={"task_id": task_id, "worker_id": worker_id},
            )
            try:
                self._append(event, head_seq)
            except _ConcurrentQueueUpdate:
                continue
            return self.get(task_id)
        raise QueueConflictError("failure transition could not acquire a stable ledger head")

    def cancel(self, task_id: str, reason: str) -> QueueTaskState:
        if not reason.strip() or len(reason) > 512:
            raise ValueError("cancellation reason must contain between one and 512 characters")
        for _ in range(_MAX_TRANSITION_RETRIES):
            records, head_seq = self._snapshot()
            record = records.get(task_id)
            if record is None:
                raise KeyError(task_id)
            if record.status not in {"pending", "leased"}:
                raise ValueError("only pending or leased tasks can be cancelled")
            event = ResearchEvent(
                event_type="queue.task.cancelled",
                payload={"task_id": task_id, "reason": reason},
                provenance={"task_id": task_id},
            )
            try:
                self._append(event, head_seq)
            except _ConcurrentQueueUpdate:
                continue
            return self.get(task_id)
        raise QueueConflictError("cancellation could not acquire a stable evidence-ledger head")

    def get(self, task_id: str) -> QueueTaskState:
        records, _ = self._snapshot()
        record = records.get(task_id)
        if record is None:
            raise KeyError(task_id)
        return self._view(record)

    def list(self, *, status: str | None = None) -> tuple[QueueTaskState, ...]:
        records, _ = self._snapshot()
        selected = [
            record for record in records.values()
            if status is None or record.status == status
        ]
        selected.sort(key=lambda record: (-record.priority, record.created_at, record.task_id))
        return tuple(self._view(record) for record in selected)
