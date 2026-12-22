# Roadmap

A feature is complete only when implementation, tests, failure behavior and operational documentation exist. A check mark means implemented in this repository; it does not imply external deployment or security certification. The target architecture for model orchestration and evidence-driven self-improvement is specified in [SELF_IMPROVEMENT_SYSTEM_SPECIFICATION.md](SELF_IMPROVEMENT_SYSTEM_SPECIFICATION.md); the specification is not a claim that planned mechanisms are implemented.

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
- [x] Shared fail-closed outcome classification is integrated into EvaluationReport; callers must explicitly bind candidate identity and authorization before a pass can be reported.
- [x] Local checkpoint prefix verification detects ledger-tail truncation.
- [x] GitHub Sigstore attestations bind CI security-review, rootless-runtime and full Stage A ledger/artifact evidence bundles to workflow identity and source commit.
- [ ] Signed checkpoints in independently controlled storage — local ledger checkpoints are still not externally anchored.
- [x] Per-run ephemeral differential holdouts generated from a frozen parent and stored in coordinator-only content-addressed artifacts.
- [x] Per-case evaluator container (UID 65533) separated from the candidate worker (UID 65532).
- [ ] Separately operated evaluator service and independently controlled confidential benchmark corpus — not available without external infrastructure.

Exit: experiments are reproducible and independently auditable.

## M2 — Offline research loop
- [x] Evidence-backed observation ingestion and summaries.
- [x] Repeated-evidence capability-gap detector.
- [x] Measurable goal and competing-hypothesis generators.
- [x] Deterministic budgeted proposal scheduler.
- [x] Synthetic deterministic task fixtures.
- [x] Explicit evaluation-report ingestion.
- [x] Optional automatic report-to-observation feedback from an evolution trial.
- [x] Durable worker queue, bounded retries and coordinator restart recovery are integrated through EvolutionEngine.trial_batch_queued; execution is at-least-once with ledger-backed idempotent recovery.
- [x] Optional Gemini research-proposal adapter with ten-key rotation, configurable model cascades, per-request and cumulative research-cycle call/token budgets, bounded retries and sanitized errors.
- [x] Scheduled proposal-only research workflow with retained artifacts; model output is not executed or applied.
- [x] Bound malformed JSON repair to one additional request with a four-attempt cap and schema revalidation.
- [x] Deterministic proposal quality triage and cross-cycle near-duplicate detection with a bounded history cache; scores are heuristic, not evidence of correctness.
- [x] Event-sourced Gemini proposal registry with independent AI review, approved-proposal → experiment linkage, measured terminal-outcome capture and heuristic score-bucket summaries; empirical calibration remains pending sufficient reviewed experiments.
- [ ] AI-reviewed conversion of selected proposals into candidate patch experiments — gated by Stage B controls.

Exit: offline research planning remains deterministic; optional model proposals add hypotheses without changing execution trust.

## M3 — Candidate evolution (development loop implemented; Stage A matrix scheduled and push-triggered)
- [x] Default-disabled local POSIX runner with resource limits and audit restrictions.
- [x] Rootless Docker worker adapter requiring Linux, a rootless daemon and immutable image digest.
- [x] No-network, read-only-root, no-host-mount, non-root, capability-drop, seccomp, PID, memory, CPU and output controls in the Docker launch contract.
- [x] Content-addressed candidate artifacts and parent/child lineage.
- [x] Provider-neutral bounded candidate-generation contract and proposal validation.
- [x] Deterministic quality/novelty parent selection, novelty scoring and MAP-Elites archive; selector is isolated in `parent_selection.py` so cross-evolution can target it within the unchanged 50 KB candidate-file cap.
- [x] Candidate-vs-baseline comparison with fail-closed rejection reasons and optional versioned capability floors.
- [x] Bounded sequential candidate batches with ledger integrity checks and batch events.
- [x] Population statistics and MAP-Elites occupancy reporting.
- [x] Automatic optional report feedback into SelfObservation.
- [x] Archive-write kill switch.
- [x] Add a minimal non-root worker image build recipe and provisioning guide.
- [x] Build an ephemeral worker image from a digest-pinned Python base on GitHub-hosted rootless Docker; retain worker digest and runtime attestation artifacts.
- [x] Verify effective memory, CPU and PID cgroup v2 limits, read-only root filesystem, and 16 MiB /tmp and /dev/shm tmpfs limits from inside the real worker container; io.max throughput throttling remains unavailable, but candidate writable storage is memory-backed and bounded.
- [x] Run benign end-to-end container integration and worker-policy negative checks on the real rootless cloud runtime.
- [x] Dispatch one evaluation case per fresh worker container; never send expected outputs or the remaining suite cases to a candidate worker.
- [ ] Adversarial container-escape tests and independent AI security audit — deferred to Stage B; policy checks and benign integrations are not hostile-code containment evidence.
- [x] Implement a concrete Gemini candidate-source generator with AST allowlisting, digest-pinned inert artifacts and independent AI review provenance; generated source is not executed or applied.
- [x] Add a separate automated static-review workflow that verifies candidate and parent digests and repeats AST screening without execution; static pass is not an execution authorization.
- [x] Add deterministic bounded Python source mutation operators with pinned provenance and limits.
- [x] Add path-allowlisted, digest-verified multi-file candidate patch contracts that exclude evaluator, governance, evidence and worker-policy paths (validation only).
- [x] Add a bounded deterministic end-to-end mutation → execution → evaluation → comparison → archive/reject test.
- [x] Add a scheduled and push-triggered Stage A multi-suite GitHub Actions workflow with no persisted checkout credentials and retained run artifacts.
- [x] Expand Stage A to five data profiles × five deterministic fixture seeds, adding eight seeded inputs per scenario for 50 candidate trials per matrix run; latest verified result: 25 accepted, 25 rejected, all 25 ledgers verified.
- [x] Add persisted lane stop/resume events and checkpoint-prefix verification.
- [x] Add an append-only, lease-based experiment queue with idempotent enqueue, bounded retries, lease renewal, stale-lease recovery and optimistic concurrency.
- [x] Integrate the queue with EvolutionEngine.trial_batch_queued for resumable candidate execution, digest-backed task payloads and crash-after-evaluation-before-ack recovery. Execution remains at-least-once; the ledger comparison event makes trial decision recovery idempotent.
- [x] Add ephemeral differential holdouts and a separate per-case evaluator container; expected outputs remain outside candidate containers.
- [x] Add the C5.0 stable-flow cycle: an observation-only 24-hour sampler shared with Aether_Reverse (`docs/C5_STABLE_FLOW.md`); a running cycle is not evidence of Stage B readiness.
- [ ] Add a separately operated evaluator service and externally controlled secret benchmark corpus — residual Stage B limitation.
- [x] Add abrupt coordinator-process termination recovery, SQLite FULL synchronous mode, artifact-directory fsync and disk-full fault-injection tests.
- [x] Verify cold-copy restoration of the checkpointed ledger and content-addressed artifacts into a clean directory.
- [x] Sign CI security and rootless-runtime evidence with GitHub artifact attestations.
- [ ] Physical host power-loss/daemon-loss drills, restoration onto a separate clean machine and an independently controlled checkpoint store remain unverified.
- [x] Add an automated repository security policy review gate with retained, signed CI evidence; this is not an independent AI security audit.
- [ ] Independent AI security re-audit — handoff brief prepared in docs/SECURITY_REVIEW_BRIEF.md; remains an external prerequisite for unrestricted Stage B.

Stage A exit: frozen pure-function parent → deterministic literal mutations → bounded development runner → public-fixture evaluation → parent-bound comparison → archive/reject → evidence feedback. The additional rootless controls provide per-case isolated evaluation and ephemeral differential regression holdouts, but Stage B remains NO-GO until adversarial escape testing and the remaining independent assurance gates are complete.

## M4 — Learning and transfer (bounded declarative baseline implemented)
- [x] Verifiable skill representation — immutable digest-pinned declarative skills with a finite allowlist of core and six ACE list operators; no source execution.
- [x] Checker/oracle-backed skill acquisition — public deterministic suites, exact typed output comparison and append-only evidence.
- [x] Counterexample-guided refinement — bounded constant-offset CEGIS with a five-iteration maximum and explicit stalled/unresolved outcomes.
- [x] Autonomous curriculum proposal — deterministic evidence-ranked proposals for weak or unmeasured public task families.
- [x] Cross-task transfer and retention benchmarks — verified source skill, distinct target suite and source re-evaluation after transfer.

The M4 baseline is intentionally a small trusted DSL, not general program learning or model-generated executable skills. The ACE interchange imports six verified predecessor task records at an immutable commit, checks training-example reproduction and runs 600 seeded generated Genesis transfer cases (100 per task family); generated public cases are not ACE's hidden holdout. The workflow preserves full suites, provenance, transfer reports and evidence checkpoints as an artifact.

## M5 — Meta-learning and meta-evolution (bounded strategy-parameter baseline implemented)
- [x] Competing learning-strategy experiments — versioned outcomes with evaluator, seed, task-family and cost provenance.
- [x] Evolution-experience retrieval — deterministic filters over the verified evidence ledger.
- [x] Adaptive experiment allocation — cost-normalized UCB under explicit time and experiment-count budgets.
- [x] Experiments that modify research strategy itself — bounded exploration-weight variants; trusted strategy source is not modified.
- [x] Ablations against fixed-strategy baselines — paired-seed comparison with evaluator and suite-version matching.

This baseline changes strategy parameters and allocations only. It does not autonomously rewrite the research orchestrator or claim statistical significance from small samples.

## M6 — Governed integrations
- [x] Read-only adapters for predecessor repositories — exact repository allowlist, immutable commit pins, bounded text files and no credentials or write methods.
- [x] Reproducible import manifests and content-addressed staging for explicitly reviewed components — staged artifacts are not copied into trusted source.
- [x] Fail closed and stop the evolution lane when Docker worker termination or container absence cannot be verified; cleanup checks use docker inspect after removal.
- [x] Bound Docker daemon json-file logs to 1 MiB per worker and parent-side captured output with RLIMIT_FSIZE.
- [x] Automated repository policy review, per-case evaluator container, ephemeral differential holdout, process-crash and disk-full fault injection, and Sigstore evidence attestation.
- [ ] Adversarial escape tests, physical host power-loss/daemon-loss drills and independent independent AI review remain open.
- [ ] Optional canary integration with independent AI approval — no canary or deployment is authorized by this implementation.

## Project-wide operating rules
- Region: Zurich, Switzerland; time zone: `Europe/Zurich`.
- Application, source, documentation, comments, logs and generated artifact language: English.
- Chat language: Russian or English.
- No promotion on incomplete or failed evaluation.
- No research-worker writes to protected branches, releases or deployments.
- No secrets in candidate workers; offline CI requires no API keys.
- Every external integration is optional and least-privilege.
- Performance claims require repeatable benchmark evidence.
- Candidate execution remains disabled by default. Stage A execution is limited to an explicitly authorized deterministic mutation batch; arbitrary model-generated candidate evolution remains separately gated.
- Completed code-and-documentation cycles are versioned through `VERSION_CYCLE`; the release workflow updates semantic versions and creates annotated tags.

## Self-improvement lifecycle and launch boundary

The normative target architecture, roles, model requirements, evaluation and knowledge rules are defined only by the synchronized [self-improvement specification](SELF_IMPROVEMENT_SYSTEM_SPECIFICATION.md) and [lifecycle](SELF_IMPROVEMENT_LIFECYCLE.md). Repository implementation status and P0–P6 acceptance evidence are maintained in this roadmap and exact-SHA CI/evidence records. Stage B remains NO-GO unless the current lifecycle and explicit Stage B gates are satisfied. Do not use archived planning snapshots as current status or authorization.
