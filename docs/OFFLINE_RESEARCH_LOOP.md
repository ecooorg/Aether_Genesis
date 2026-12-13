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

The research-planning loop still stops after scheduling unless an evaluation report is explicitly ingested. `EvolutionEngine` can now optionally ingest each evaluation report into `ResearchOrchestrator` automatically, preserving experiment and evaluator provenance. `generation.py` defines a bounded provider-neutral candidate-generation contract; no concrete model/provider generator is configured. `sandbox.py` provides a fail-closed rootless Docker adapter, but actual host integration and protected holdouts remain prerequisites. The system therefore has an end-to-end feedback hook and worker adapter, not a fully autonomous or launch-ready evolutionary system.

## Candidate evolution boundary

- Candidate source is supplied as immutable bytes and pinned by SHA-256.
- Each run gets a fresh temporary workspace and a minimal environment. On POSIX, CPU, address-space, file-size, descriptor and wall-clock limits are applied.
- Common network, subprocess, process-creation and outside-workspace file operations are denied by a Python audit hook. This is defense-in-depth, not a complete containment mechanism.
- The runner is disabled by default. Its explicit opt-in is for development experiments only; do not use it for hostile code or on hosts with secrets.
- `PopulationArchive` stores source artifacts content-addressably and records parent/child lineage in the evidence ledger. `ParentSelector`, `NoveltySearch` and `MapElitesArchive` provide a simple reproducible search baseline.
- `EvolutionEngine` compares a child report with a pinned baseline, records acceptance/rejection reasons and archives only accepted candidates. An optional archive-write kill switch allows comparison evidence without population mutation.
- `DockerRootlessRunner` requires an immutable image digest and rootless Docker; it does not pull images or expose host mounts. Its policy contract still requires real target-host verification.
- `RunManifest` records code/configuration, worker, evaluator, suites, seeds, budgets and candidate digests for replay.

The detailed mandatory tasks and launch gates are in `PRE_EVOLUTION_PLAN.md`.
