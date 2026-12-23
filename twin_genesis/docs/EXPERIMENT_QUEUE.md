# Event-Sourced Experiment Queue

## Design

`ExperimentQueue` stores queue state as events in the existing `EvidenceLedger`; there is no separate mutable queue database. Each state transition uses the ledger's expected-head sequence so concurrent workers cannot both claim the same pending task from the same observed state.

## Task lifecycle

`pending → leased → completed`

Failure transitions to `pending` when retryable and attempts remain, otherwise to `dead_letter`. Expired leases are recovered to `pending` or `dead_letter` according to the bounded attempt budget. Pending or leased tasks may be cancelled. Queue state is reconstructed by replaying the verified evidence ledger, so a new queue instance can resume after process restart.

## Worker protocol

1. `enqueue(task_id, payload, priority, max_attempts)` is idempotent for the same task ID and parameters. Reusing an ID with different payload, priority or retry budget is rejected.
2. `claim(worker_id, lease_seconds)` returns a task and a random lease token. The ledger stores only the token's SHA-256 digest.
3. `renew()` extends a live lease. Expired leases cannot be renewed, completed or failed.
4. `complete()` stores a bounded JSON result and its digest.
5. `fail()` records a bounded error and either schedules a retry or dead-letters the task.
6. `recover_expired()` requeues expired work or dead-letters exhausted tasks. `claim()` also invokes recovery automatically.

All transitions verify the ledger chain and use optimistic head checks. Concurrent conflicts are retried a bounded number of times, then surfaced as `QueueConflictError`.

## Limits and safety

- Task IDs: 1–128 characters.
- Priority: -100 to 100.
- Maximum attempts: 1–10.
- Lease duration: 1–3600 seconds.
- Task payload: finite JSON object, at most 1 MB.
- Task result: finite JSON object, at most 64 KB.
- Failure and cancellation messages are bounded to 512 characters.
- The queue does not execute code and does not grant worker permissions.
- Never place API keys, credentials or secrets in task payloads; payloads are persisted in the evidence ledger.

## Delivery semantics

The queue provides **at-least-once** delivery, not exactly-once execution. A worker may continue running after its lease expires; the stale worker cannot acknowledge the task after recovery/reassignment, but duplicate execution may already have occurred. Consumers must be idempotent. Any future integration with external side effects requires its own idempotency key or fencing mechanism.

The current implementation is generic queue infrastructure. It is not yet connected to `EvolutionEngine.trial_batch`, and no candidate worker is launched automatically by this queue.


## Evolution-engine integration

`EvolutionEngine.trial_batch_queued()` stores candidate source as verified content-addressed artifacts and queues only digests plus bounded task metadata. Queue claims can be scoped to the deterministic task IDs for one batch. Each trial's comparison event is an idempotency record: after a coordinator crash between evaluation/archive and queue acknowledgement, a restarted coordinator reconstructs the report and comparison from the verified ledger event, completes any interrupted archive/observation step, and then acknowledges the recovered lease. Candidate execution is therefore at-least-once; the recorded trial decision is recovered idempotently per experiment identity.

The caller must re-submit the same batch specification and protected suite after a restart. The queue never stores secrets or protected-suite contents.


## Readiness and novelty controls

Before enqueueing a new public training direction, call `TaskReadinessGate.require_ready()` with a pinned baseline and a trusted reference solver. The gate rejects protected suites, insufficient case/input diversity, incorrect reference answers, weak baselines and suites without measurable headroom. `EvolutionEngine` also maintains a global source-digest attempt registry, including historical `evolution.candidate.compared` records, so rejected candidates cannot be recycled under a new experiment ID, parent or seed. Duplicate submissions are recorded as evidence rather than silently discarded. See [Research Controls](RESEARCH_CONTROLS.md) for thresholds and recovery behavior.


The queue API can enforce this boundary directly: `TaskReadinessGate.enqueue_if_ready()` requires the same `EvidenceLedger` instance as the queue, evaluates the pinned suite and baseline first, then embeds the readiness proof digest and measured headroom in the queued payload. A failed gate never calls `enqueue()`. For batch execution, pass a stable `direction_id` to `EvolutionEngine.trial_batch()` or `trial_batch_queued()`; each completed batch becomes a replay-safe saturation window. Parked directions are rejected before candidate execution.
