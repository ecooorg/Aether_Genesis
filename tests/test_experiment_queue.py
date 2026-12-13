from __future__ import annotations

import json

import pytest

from aether_genesis.evidence import EvidenceLedger
from aether_genesis.experiment_queue import ExperimentQueue


def _queue(tmp_path, *, token: str = "lease-token") -> tuple[ExperimentQueue, EvidenceLedger]:
    ledger = EvidenceLedger(tmp_path / "queue.sqlite3")
    return ExperimentQueue(ledger, token_factory=lambda: token), ledger


def test_enqueue_is_idempotent_and_rejects_conflicting_task_ids(tmp_path) -> None:
    queue, ledger = _queue(tmp_path)
    first = queue.enqueue("task-1", {"suite": "arithmetic"}, priority=4, max_attempts=2, now=10)
    second = queue.enqueue("task-1", {"suite": "arithmetic"}, priority=4, max_attempts=2, now=20)
    assert first == second
    with pytest.raises(ValueError, match="different enqueue parameters"):
        queue.enqueue("task-1", {"suite": "text"}, priority=4, max_attempts=2, now=20)
    assert ledger.verify() == []


def test_claim_complete_and_restart_replay_are_durable(tmp_path) -> None:
    queue, ledger = _queue(tmp_path)
    queue.enqueue("task-1", {"input": [1, 2]}, now=10)
    lease = queue.claim("worker-a", lease_seconds=30, now=11)
    assert lease is not None
    restarted = ExperimentQueue(ledger, token_factory=lambda: "unused")
    completed = restarted.complete(
        "task-1", "worker-a", lease.lease_token, {"accuracy": 1.0}, now=12
    )
    assert completed.status == "completed"
    assert completed.result == {"accuracy": 1.0}
    assert ledger.verify() == []


def test_plaintext_lease_token_is_never_written_to_the_ledger(tmp_path) -> None:
    queue, ledger = _queue(tmp_path, token="private-lease-token")
    queue.enqueue("task-1", {"work": "test"}, now=0)
    lease = queue.claim("worker-a", now=1)
    assert lease is not None
    serialized = json.dumps(ledger.events())
    assert lease.lease_token == "private-lease-token"
    assert lease.lease_token not in serialized
    assert queue.get("task-1").status == "leased"



def test_worker_can_renew_a_live_lease_before_expiry(tmp_path) -> None:
    queue, _ = _queue(tmp_path, token="renew-token")
    queue.enqueue("task-1", {"work": "long-running"}, max_attempts=2, now=0)
    lease = queue.claim("worker-a", lease_seconds=5, now=1)
    assert lease is not None
    renewed = queue.renew(
        "task-1", "worker-a", lease.lease_token, lease_seconds=20, now=4
    )
    assert renewed.lease_expires_at == 24
    assert queue.recover_expired(now=6) == ()
    completed = queue.complete(
        "task-1", "worker-a", lease.lease_token, {"ok": True}, now=23
    )
    assert completed.status == "completed"


def test_stale_worker_cannot_complete_after_lease_recovery(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "queue.sqlite3")
    tokens = iter(("first-token", "second-token"))
    queue = ExperimentQueue(ledger, token_factory=lambda: next(tokens))
    queue.enqueue("task-1", {"work": "test"}, max_attempts=2, now=0)
    first = queue.claim("worker-a", lease_seconds=5, now=1)
    assert first is not None
    assert queue.recover_expired(now=7) == ("task-1",)
    second = queue.claim("worker-b", lease_seconds=5, now=8)
    assert second is not None
    with pytest.raises(ValueError, match="not owned"):
        queue.complete("task-1", "worker-a", first.lease_token, {"ok": True})
    completed = queue.complete(
        "task-1", "worker-b", second.lease_token, {"ok": True}, now=9
    )
    assert completed.status == "completed"



def test_expired_worker_lease_cannot_complete(tmp_path) -> None:
    queue, _ = _queue(tmp_path)
    queue.enqueue("task-1", {"work": "lease-expiry"}, max_attempts=2, now=0)
    lease = queue.claim("worker-a", lease_seconds=3, now=1)
    assert lease is not None
    with pytest.raises(ValueError, match="lease has expired"):
        queue.complete("task-1", "worker-a", lease.lease_token, {"ok": True}, now=5)
    assert queue.get("task-1").status == "pending"


def test_retryable_failure_respects_delay_and_dead_letter_budget(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "queue.sqlite3")
    tokens = iter(("retry-token-1", "retry-token-2"))
    queue = ExperimentQueue(ledger, token_factory=lambda: next(tokens))
    queue.enqueue("task-1", {"work": "retry"}, max_attempts=2, now=0)
    first = queue.claim("worker-a", now=0)
    assert first is not None
    failed = queue.fail(
        "task-1", "worker-a", first.lease_token, "temporary", retryable=True,
        retry_delay_seconds=3, now=1,
    )
    assert failed.status == "pending"
    assert queue.claim("worker-b", now=2) is None
    second = queue.claim("worker-b", now=4)
    assert second is not None
    dead = queue.fail(
        "task-1", "worker-b", second.lease_token, "still failing", retryable=True, now=5
    )
    assert dead.status == "dead_letter"
    assert dead.attempts == 2


def test_expired_last_attempt_moves_directly_to_dead_letter(tmp_path) -> None:
    queue, _ = _queue(tmp_path)
    queue.enqueue("task-1", {"work": "one-shot"}, max_attempts=1, now=0)
    lease = queue.claim("worker-a", lease_seconds=2, now=1)
    assert lease is not None
    assert queue.recover_expired(now=4) == ("task-1",)
    state = queue.get("task-1")
    assert state.status == "dead_letter"
    assert queue.claim("worker-b", now=5) is None


def test_two_queue_instances_cannot_claim_the_same_task(tmp_path) -> None:
    first, ledger = _queue(tmp_path, token="worker-one-token")
    second = ExperimentQueue(ledger, token_factory=lambda: "worker-two-token")
    first.enqueue("task-1", {"work": "exclusive"}, now=0)
    lease = first.claim("worker-a", now=1)
    assert lease is not None
    assert second.claim("worker-b", now=1) is None


def test_queue_rejects_non_json_payloads_and_oversized_results(tmp_path) -> None:
    queue, _ = _queue(tmp_path)
    with pytest.raises(ValueError, match="finite JSON"):
        queue.enqueue("bad", {"value": float("nan")}, now=0)
    queue.enqueue("task-1", {"work": "bounded"}, now=0)
    lease = queue.claim("worker-a", now=1)
    assert lease is not None
    with pytest.raises(ValueError, match="64-kilobyte"):
        queue.complete("task-1", "worker-a", lease.lease_token, {"blob": "x" * 70_000})


def test_cancelled_tasks_are_not_claimable(tmp_path) -> None:
    queue, _ = _queue(tmp_path)
    queue.enqueue("task-1", {"work": "cancel"}, now=0)
    cancelled = queue.cancel("task-1", "owner stopped the lane")
    assert cancelled.status == "cancelled"
    assert queue.claim("worker-a", now=1) is None


def test_queue_fails_closed_if_evidence_chain_is_corrupted(tmp_path) -> None:
    queue, ledger = _queue(tmp_path)
    queue.enqueue("task-1", {"work": "integrity"}, now=0)
    connection = ledger._connect()
    try:
        connection.execute("DROP TRIGGER evidence_events_no_update")
        connection.execute("UPDATE evidence_events SET event_json = '{}' WHERE seq = 1")
        connection.commit()
    finally:
        connection.close()
    with pytest.raises(ValueError, match="integrity check"):
        queue.claim("worker-a", now=1)



def test_claim_can_be_scoped_to_a_selected_task_set(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "events.db")
    queue = ExperimentQueue(ledger, clock=lambda: 10.0)
    queue.enqueue("other", {"kind": "other"}, priority=100)
    queue.enqueue("wanted", {"kind": "wanted"}, priority=0)

    lease = queue.claim("worker", task_ids=["wanted"], now=10.0)

    assert lease is not None
    assert lease.state.task_id == "wanted"
    assert queue.get("other").status == "pending"
