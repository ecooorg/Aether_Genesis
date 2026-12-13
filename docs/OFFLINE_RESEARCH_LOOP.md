# Offline Research Loop

## Scope

The first research loop is deliberately proposal-autonomous, not self-modifying. It consumes evidence-backed observations, detects repeated capability gaps, creates measurable goals and competing hypotheses, proposes bounded offline experiments, and schedules a subset under a total budget. It cannot execute generated source code, access the network, change evaluator policy or write to predecessor repositories.

## Components

- `SelfObservation` records outcomes tied to experiment identifiers in the append-only ledger. Inconclusive observations are retained but excluded from the completed-sample denominator.
- `CapabilityGapDetector` requires repeated evidence and configurable failure-rate / score thresholds. A single failure cannot trigger an evolution goal. It fingerprints the underlying observation set so identical evidence yields a stable goal identity.
- `GoalGenerator` produces a measurable target and bounded budget.
- `HypothesisGenerator` proposes three competing intervention families. They are proposals, not asserted causal explanations.
- `BudgetScheduler` deterministically selects proposals under total time and count limits and records its allocation.
- `ResearchOrchestrator` links these stages and persists every goal, hypothesis, proposal and cycle summary. Re-running on unchanged evidence is idempotent; new evidence creates a new goal identity.
- Evaluation reports can be ingested back into SelfObservation with evaluator identity, candidate digest, task-suite version and seed provenance.

## Benchmark boundary

`TaskSuite` and `DeterministicEvaluator` provide reproducible offline fixtures. The evaluator accepts an in-process callable supplied by trusted test code. It is not a sandbox and must never load or execute candidate-generated Python. Protected fixture suites are versioned and digestible, but are not secret benchmark data.

The evaluator currently measures exact-output accuracy on deterministic fixtures. It does not yet provide statistical confidence intervals, hidden holdouts, process isolation, hard wall-clock interruption, cross-platform reproducibility or evaluator signing. Those are required before accepting arbitrary generated candidates.

## Current autonomous cycle

1. Record at least the configured minimum number of completed observations.
2. Detect gaps only when the measured failure rate or mean score crosses a threshold.
3. Generate one goal and competing hypotheses for each gap.
4. Persist candidate experiments as offline-only proposals.
5. Allocate a subset under the cycle's total time budget.
6. Persist a cycle summary for audit and later feedback.

The current loop stops after scheduling. Evaluation reports can be ingested explicitly through the orchestrator, but a trusted offline worker, candidate representation and isolated execution adapter are still required to execute proposals and automate the feedback hand-off. Therefore this milestone demonstrates autonomous research planning, bounded allocation and evidence ingestion, not autonomous code evolution.
