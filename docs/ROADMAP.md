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
- [x] Versioned event and experiment schemas (initial ResearchEvent contract).
- [x] Append-only SQLite evidence ledger with SHA-256 hash-linked records.
- [x] Content-addressed artifact store and artifact references.
- [x] Provider-neutral independent evaluator interface; baseline task suite remains open.
- [ ] Held-out evaluation and regression reports.

Exit: experiments are reproducible and independently auditable.

## M2 — Closed research loop (offline)
- [x] Evidence-backed observation ingestion and summaries.
- [x] Repeated-evidence capability-gap detector.
- [x] Measurable goal and competing-hypothesis generators.
- [x] Deterministic budgeted proposal scheduler.
- [x] Synthetic deterministic task fixtures and offline evaluator.

Exit: detect a seeded limitation, execute a bounded offline experiment, evaluate it and feed the result back into the next cycle. Proposal scheduling is implemented; trusted offline execution and feedback remain open.

## M3 — Candidate evolution
- [ ] Isolated candidate workspace and execution adapter.
- [ ] Candidate lineage and population archive.
- [ ] Parent-selection baseline.
- [ ] Novelty / quality-diversity interface.
- [ ] Candidate comparison and rejection evidence.

Exit: explore multiple lineages without touching trusted source or runtime.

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
