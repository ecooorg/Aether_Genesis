# Roadmap

A feature is complete only when tests, operational limits, failure behavior and documentation are present.

## M0 — Repository foundation
- [x] Establish project identity and trust boundaries.
- [x] Define initial architecture and governance principles.
- [x] Add package, configuration and typed event contracts.
- [x] Add CI, linting, typing and unit-test gates.
- [x] Add architecture decision record process.

Exit: clean install and deterministic offline tests.

## M1 — Evidence and evaluation foundation
- [x] Versioned event envelope and experiment lifecycle contracts.
- [x] Append-only SQLite evidence ledger with SHA-256 hash-linked records and optimistic transition checks.
- [x] Content-addressed artifact store and verified artifact references.
- [x] Provider-neutral evaluator interface and deterministic offline fixture evaluator.
- [ ] Held-out evaluation and regression reports.

Exit: experiments are reproducible and independently auditable.

## M2 — Closed research loop (offline)
- [x] Evidence-backed observation ingestion and summaries.
- [x] Repeated-evidence capability-gap detector.
- [x] Measurable goal and competing-hypothesis generators.
- [x] Deterministic budgeted proposal scheduler.
- [x] Synthetic deterministic task fixtures and offline evaluator.
- [ ] Trusted isolated worker with automatic experiment execution and report feedback.

Exit: detect a seeded limitation, execute a bounded offline experiment, evaluate it and feed the result back into the next cycle. Planning, scheduling and explicit report ingestion are implemented; the complete worker hand-off remains open.

## M3 — Candidate evolution foundations (implemented, launch-gated)
- [x] Default-disabled local candidate runner with per-run temporary workspace, POSIX resource limits, bounded output, minimal environment and Python audit restrictions.
- [x] Content-addressed candidate artifacts and append-only parent/child lineage.
- [x] Deterministic quality/novelty parent-selection baseline.
- [x] Novelty scoring and MAP-Elites quality-diversity archive interface.
- [x] Candidate-vs-baseline comparison with fail-closed rejection reasons.
- [x] Evidence record for every candidate comparison; accepted candidates only are archived.
- [ ] Production-grade OS/container/VM isolation with independently tested network, filesystem, credential and syscall denial.
- [ ] Protected hidden holdouts, repeated-seed statistical evaluation and signed evaluator/suite manifests.
- [ ] End-to-end candidate generation, worker execution, evaluation and automatic observation feedback.
- [ ] Adversarial isolation tests, recovery drills and human launch review.

Exit: a controlled disposable-worker batch completes parent → child → isolated execution → independent protected evaluation → comparison → archive/reject → evidence feedback. The local runner is not a security sandbox and does not satisfy this exit condition.

## M4 — Learning and transfer
- [ ] Verifiable skill representation.
- [ ] Checker/oracle-backed skill acquisition.
- [ ] Counterexample-guided refinement.
- [ ] Autonomous curriculum proposal.
- [ ] Cross-task transfer and retention benchmarks.

Exit: skills pass held-out tests and transfer to a separately defined task family.

## M5 — Meta-learning and meta-evolution
- [ ] Competing learning-strategy experiments.
- [ ] Evolution-experience retrieval.
- [ ] Adaptive experiment allocation.
- [ ] Experiments that modify research strategy itself.
- [ ] Ablations against fixed-strategy baselines.

Exit: credible improvement in learning/evolution efficiency without protected-capability regression.

## M6 — Governed integrations
- [ ] Read-only adapters for predecessor repositories.
- [ ] Reproducible import of selected, reviewed components.
- [ ] Sandbox hardening and rollback drills.
- [ ] Optional canary integration with explicit human approval.

Exit: candidate promotion and rollback demonstrated outside production.

## Standing gates
- No promotion on incomplete or failed evaluation.
- No research-worker writes to protected branches.
- No secret required for offline development or CI.
- Every external integration is optional and least-privilege.
- Performance claims require repeatable benchmark evidence.

## Detailed pre-evolution launch plan

See [PRE_EVOLUTION_PLAN.md](PRE_EVOLUTION_PLAN.md) for the complete P0–P6 task breakdown, acceptance criteria, first-run envelope and launch stop conditions. No untrusted candidate evolution run is authorized until all mandatory gates pass and a human explicitly approves the first isolated batch.
