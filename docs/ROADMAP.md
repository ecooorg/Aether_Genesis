# Roadmap

A feature is complete only when implementation, tests, failure behavior and operational documentation exist. A check mark means implemented in this repository; it does not imply external deployment or security certification.

## M0 — Repository foundation
- [x] Establish project identity and trust boundaries.
- [x] Define architecture and governance principles.
- [x] Add package, configuration and typed event contracts.
- [x] Add CI, linting, typing and unit-test gates.
- [x] Add architecture decision records.
- [x] Define project region, time zone and artifact language.

Exit: clean install and deterministic offline tests.

## M1 — Evidence and evaluation foundation
- [x] Versioned event envelope and experiment lifecycle contracts.
- [x] Append-only SQLite evidence ledger with SHA-256 hash-linked records.
- [x] Content-addressed artifact store, verified artifact references and atomic restore into a clean recovery workspace.
- [x] Provider-neutral evaluator interface and deterministic offline fixture evaluator.
- [x] Versioned capability hard-floor policies and repeated-seed summary statistics.
- [x] Local evidence checkpoint export with tamper refusal.
- [x] Schema-versioned replay manifests and configurable per-capability evaluation hard floors.
- [x] SQLite evidence-ledger schema migration policy with legacy preservation and forward-version refusal.
- [x] Statistical promotion policy with configurable minimum samples and confidence lower-bound requirements.
- [ ] Signed checkpoints in independently controlled storage.
- [ ] Protected hidden evaluation suites and independent statistical evaluation.

Exit: experiments are reproducible and independently auditable.

## M2 — Offline research loop
- [x] Evidence-backed observation ingestion and summaries.
- [x] Repeated-evidence capability-gap detector.
- [x] Measurable goal and competing-hypothesis generators.
- [x] Deterministic budgeted proposal scheduler.
- [x] Synthetic deterministic task fixtures.
- [x] Explicit evaluation-report ingestion.
- [x] Optional automatic report-to-observation feedback from an evolution trial.
- [ ] Fully managed worker queue, retries and coordinator restart recovery.

Exit: a bounded experiment executes, is independently evaluated and feeds evidence into the next cycle.

## M3 — Candidate evolution (foundations implemented; launch blocked)
- [x] Default-disabled local POSIX runner with resource limits and audit restrictions.
- [x] Rootless Docker worker adapter requiring Linux, a rootless daemon and immutable image digest.
- [x] No-network, read-only-root, no-host-mount, non-root, capability-drop, seccomp, PID, memory, CPU and output controls in the Docker launch contract.
- [x] Content-addressed candidate artifacts and parent/child lineage.
- [x] Provider-neutral bounded candidate-generation contract and proposal validation.
- [x] Deterministic quality/novelty parent selection, novelty scoring and MAP-Elites archive.
- [x] Candidate-vs-baseline comparison with fail-closed rejection reasons and optional versioned capability floors.
- [x] Bounded sequential candidate batches with ledger integrity checks and batch events.
- [x] Population statistics and MAP-Elites occupancy reporting.
- [x] Automatic optional report feedback into SelfObservation.
- [x] Archive-write kill switch.
- [x] Add a minimal non-root worker image build recipe and provisioning guide.
- [ ] Provision and verify a trusted immutable worker image on the actual target rootless Docker host.
- [ ] Run real container integration and adversarial escape tests on that host; policy unit tests are not containment evidence.
- [ ] Implement a concrete model/provider candidate generator.
- [x] Add deterministic bounded Python source mutation operators with pinned provenance and limits.
- [x] Add path-allowlisted, digest-verified multi-file candidate patch contracts that exclude evaluator, governance, evidence and worker-policy paths (validation only).
- [ ] Implement resumable multi-candidate batch execution and worker queue recovery.
- [ ] Add protected hidden holdouts, repeated-seed statistics and independently signed evaluator manifests.
- [ ] Complete host/coordinator crash recovery drills, external checkpoint signing and independent launch review.

Exit: parent → generated children → isolated execution → independent protected evaluation → comparison → archive/reject → automatic evidence feedback, with recovery and audit evidence.

## M4 — Learning and transfer
- [ ] Verifiable skill representation.
- [ ] Checker/oracle-backed skill acquisition.
- [ ] Counterexample-guided refinement.
- [ ] Autonomous curriculum proposal.
- [ ] Cross-task transfer and retention benchmarks.

## M5 — Meta-learning and meta-evolution
- [ ] Competing learning-strategy experiments.
- [ ] Evolution-experience retrieval.
- [ ] Adaptive experiment allocation.
- [ ] Experiments that modify research strategy itself.
- [ ] Ablations against fixed-strategy baselines.

## M6 — Governed integrations
- [ ] Read-only adapters for predecessor repositories.
- [ ] Reproducible import of selected, reviewed components.
- [ ] Sandbox hardening and rollback drills.
- [ ] Optional canary integration with explicit human approval.

## Project-wide operating rules
- Region: Zurich, Switzerland; time zone: `Europe/Zurich`.
- Application, source, documentation, comments, logs and generated artifact language: English.
- Chat language: Russian or English.
- No promotion on incomplete or failed evaluation.
- No research-worker writes to protected branches, releases or deployments.
- No secrets in candidate workers; offline CI requires no API keys.
- Every external integration is optional and least-privilege.
- Performance claims require repeatable benchmark evidence.
- Candidate execution remains disabled by default.
- Completed code-and-documentation cycles are versioned through `VERSION_CYCLE`; the release workflow updates semantic versions and creates annotated tags.

## Detailed pre-evolution launch plan

See [PRE_EVOLUTION_PLAN.md](PRE_EVOLUTION_PLAN.md) for P0–P6 tasks, acceptance criteria, current completion state, blockers, first-run envelope and stop conditions. No untrusted candidate evolution run is authorized until all mandatory launch gates pass.
