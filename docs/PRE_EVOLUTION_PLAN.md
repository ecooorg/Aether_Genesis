# Plan for Development-Stage Evolution and Later Untrusted Execution

**Status:** development-stage P0–P6 work is active. The project is not yet approved for arbitrary model-generated candidate code or production self-modification. This plan separates the inexpensive development experiment from the substantially stronger controls needed later.

## Project operating profile

- Region: Zurich, Switzerland.
- Canonical time zone: `Europe/Zurich`.
- Application, source, documentation, comments, logs and generated artifacts: English.
- Chat communication: Russian or English.
- Version completed code-and-documentation cycles through root `VERSION_CYCLE`.

## Two distinct operating stages

### Stage A — bounded development evolution (current scope)

The first experiment is deliberately narrow:

- Start from one frozen, reviewed, pure-function Python parent.
- Generate no more than three children using only `DeterministicPythonMutator` integer-literal ±1 mutations.
- Do not accept model-written source, arbitrary patches, native extensions, plugins or dynamically downloaded code.
- Use only public deterministic fixtures. There is no claim of hidden-test secrecy or independent evaluator deployment.
- No API keys, GitHub write credentials, cloud credentials or other secrets are intentionally passed to the candidate process. Network denial is best-effort through the development harness, not OS-enforced isolation.
- Run only in a disposable cloud CI job with no secrets and no write permissions, automatically under the pre-authorized policy envelope. The local POSIX runner remains a development convenience, not a security sandbox.
- Record parent/candidate digests, generator configuration, seed, suite digest, evaluator identity, budgets, results, artifacts and a local evidence checkpoint.
- Archive accepted research candidates only. Never patch the trusted Genesis runtime, predecessor repositories or deployment.

No per-run owner authorization is required; the workflow is triggered by schedule and repository events within its pre-authorized scope.

This stage tests whether the core observe → generate → execute → evaluate → compare → retain/reject → feedback loop works. It does not establish containment for hostile code.

### Stage B — model-generated or otherwise untrusted candidate execution (deferred)

Before switching to Gemini-generated source, arbitrary patch application, native code, network-enabled agents or a wider trust scope, revisit the threat model and complete the applicable controls: verified cloud isolation (rootless container or disposable micro-VM), per-case evaluator/holdout separation, stronger result-channel integrity, output and cleanup enforcement, automated security policy review, independent AI security audit and second-model critique, host-level recovery drills and externally anchored CI evidence. These are later-stage controls, not prerequisites for Stage A.

An optional Gemini research-proposal adapter is now implemented with ten API-key slots and configurable light/strong model cascades. It generates validated text hypotheses in a separate read-only workflow; keys never enter candidate execution, and model output is not applied or executed. Live runs confirmed both configured model IDs, key-first fallback and artifact retention. The latest successful call used `gemini-3.5-flash-lite` in one attempt and produced four validated proposals. One malformed JSON response caused a fail-closed artifact; a single repair request capped at four attempts is now implemented and covered by offline tests. This does not authorize Gemini-generated candidate source or arbitrary patches.

## Current implementation summary

- Provider-neutral candidate proposal contract and deterministic integer-literal mutator.
- Content-addressed parent/child archive, novelty scoring, MAP-Elites and bounded sequential batches.
- Candidate evaluation requests bind candidate, suite, seed, protected-suite version and budget.
- Candidate comparison now binds the baseline to the selected parent and the evaluator report to the submitted request; accuracy is constrained to [0, 1].
- JSON output comparison preserves types: booleans, integers and floating-point values are not interchangeable.
- Local and container harnesses deny additional destructive filesystem audit events and inspect write flags for `open`. These checks are defense-in-depth, not a sandbox boundary.
- Evolution lane stop/resume events are persisted in the evidence ledger; resuming requires a configured automated recovery-verifier result.
- Local evidence checkpoints can be verified against the ledger prefix to detect truncation; they are not signed or independently protected.
- CI runs Ruff, mypy, pytest and coverage. The deterministic end-to-end batch has an integration test.
- The Stage A seed matrix now spans five domain profiles × five deterministic seeds, adds eight generated fixtures per scenario, and runs fifty candidate trials. The verified matrix retained twenty-five improvements and rejected twenty-five alternatives; all twenty-five evidence ledgers verified.
- The Gemini proposal workflow uses ten key slots and configured model cascades; live calls have succeeded with the configured model IDs. The adapter enforces a 20-attempt per-request ceiling and cumulative 40-call/20,000-token research-cycle budgets. CI run 49140232209 on commit 478d5ed694493181f7fe6b5b8d052d2c1cdb43a4 passed 219 tests with 12 cloud-only rootless tests skipped in the general job (83.86% coverage); all 17 automated security policy checks passed. Rootless cloud run 49138106738 on commit 366b2ca1cf4be714e55257c3809a93a990724e34 passed all 30 integration tests. Stage A matrix run 49140232073 verified 25 ledgers across 50 candidate trials (25 accepted) and signed a 201-file evidence manifest; its Sigstore attestation was verified. CI security-report and rootless runtime evidence attestations also verified.
- The Docker adapter remains default-disabled. A benign worker integration has been verified against a real rootless Docker daemon on GitHub-hosted Ubuntu 24.04; the daemon reported built-in seccomp and cgroup namespace support, effective cgroup v2 limits, read-only root, and bounded 16 MiB /tmp and /dev/shm tmpfs mounts. The daemon does not expose io.max block-device throttling.
- The optional Gemini adapter rotates across ten deduplicated key slots, tries each key's complete model cascade, enforces a twenty-attempt per-request ceiling plus cumulative research-cycle call/token budgets, and emits sanitized errors. The scheduled research job stores only validated proposal artifacts; it has no repository write permission and does not execute source.
- The M4 learning baseline now includes digest-pinned declarative skills, a six-operation trusted interpreter, public-suite checker-backed acquisition, append-only accept/reject evidence, bounded counterexample-guided constant-offset refinement, evidence-ranked curriculum proposals, and cross-task transfer/retention measurement. It does not accept arbitrary code or protected suites.
- The M5 meta-learning baseline now records competing strategy outcomes, retrieves prior experiences from the verified evidence ledger, allocates bounded budgets with cost-normalized UCB, proposes parameter-only strategy variants, and compares strategies through matched-seed ablations. It does not rewrite trusted strategy source.
- The M6 integration baseline provides commit-pinned read-only access to the three allowlisted predecessor repositories and review-gated, digest-verified component staging into the content-addressed artifact store. It does not copy code into the trusted tree or modify predecessor repositories.
- The resumable queue is event-sourced in the evidence ledger, uses optimistic head checks and hashed leases, supports retries/renewal/recovery/dead-lettering, and fails closed on ledger corruption. EvolutionEngine.trial_batch_queued now uses it for resumable candidate batches; a crash-after-evaluation-before-ack test verifies ledger-backed idempotent recovery. Host-level power-loss and disk-full drills remain open.
- The first live Gemini workflow completed successfully, used the primary key slot, fell back to the second configured model, and retained four schema-validated proposals. A later run exposed a model response with blank optional prerequisites; the validator now normalizes that field while keeping falsification and measurement fields mandatory. The subsequent live Gemini run succeeded after this normalization. A later call returned malformed JSON despite the JSON response mode; validation failed closed and retained a failure artifact. The adapter now permits one JSON-only repair request capped at four additional provider attempts. This correction is covered offline; a new live run is required to verify its operational success.

## P0 — Scope, threat model and trust boundaries

- [x] Document candidate execution, resource exhaustion, process abuse, network and filesystem risks, evaluator tampering and evidence forgery.
- [x] Classify candidate inputs, public fixtures, evaluator code, secrets, host files, evidence store, baseline and release credentials.
- [x] Document control-plane, candidate-execution, evidence and release responsibilities.
- [x] Define no-network, no-secrets, no-production-write and no-self-granted-permissions principles.
- [x] Define stop conditions and evidence-preservation expectations.
- [x] Record ADR 0002 for the future rootless-worker boundary.
- [x] Archive the preliminary AI-assisted static review at `archive/Aether_Genesis_Security_Audit_2026-12-13.md`.
- [ ] Independent automated security governance is required before Stage B: AI audit, second-model critique, adversarial evidence and automated launch gate. Human review is not a prerequisite.

**Stage A exit:** threat model and limitations are explicit; the preliminary audit findings relevant to the development loop are tracked. This is not an independent security certification.

## P1 — Execution worker

- [x] Keep candidate execution disabled by default.
- [x] Keep the local POSIX runner explicitly development-only and require acknowledgement of its limitations.
- [x] Add a fail-closed rootless Docker adapter with digest-pinned image, no-network, read-only-root, non-root and resource-limit launch policy.
- [x] Add worker harness negative checks for destructive filesystem operations and `os.open` write flags.
- [x] Provision an ephemeral digest-pinned worker image and verify benign execution on a real GitHub-hosted rootless Docker daemon; retain attestation and runtime artifacts.
- [x] Capture rootless mode, built-in seccomp, cgroup namespace, Docker version and image digests; a container-side probe verifies effective memory, CPU and PID cgroup v2 limits. The runner reports no io.max support, so block-device throughput throttling is unavailable. The worker probe now verifies a read-only root and 16 MiB memory-backed /tmp and /dev/shm mounts; candidate writes therefore remain bounded in tmpfs charged to the 256 MiB memory cgroup, without claiming I/O throughput throttling.
- [ ] Adversarial escape tests, complete kernel/cgroup resource-enforcement review and independent launch review — deferred to Stage B.
- [ ] Disposable micro-VM decision — revisit if Stage B threat model requires a stronger kernel boundary.

**Stage A exit:** only the frozen pure-function parent and deterministic literal mutations are eligible; the local runner is never represented as hostile-code containment.

## P2 — Candidate and experiment contracts

- [x] Define a provider-neutral bounded candidate-generation protocol.
- [x] Pin parent and candidate source by SHA-256 and validate proposal size, count, seed, generator configuration and mutation identity.
- [x] Pin evaluation requests to candidate, suite, seed, protected-suite version and budget.
- [x] Reject malformed, non-finite and oversized worker envelopes.
- [x] Add replay-oriented run manifests and schema-versioned evidence storage.
- [x] Bind the baseline report to the selected parent and the candidate report to the exact submitted request.
- [ ] Separately deployed generator, worker and evaluator identities — deferred to Stage B.

**Stage A exit:** provenance and comparison identities are checked by the coordinator and covered by negative tests.

## P3 — Evaluation gates

- [x] Maintain public deterministic development fixtures and known-answer tests.
- [x] Validate evaluator, candidate, suite, seed, budget and protected-suite identities.
- [x] Reject incomplete outcomes, missing metrics and new regression failures.
- [x] Enforce normalized accuracy and type-sensitive JSON output equality.
- [x] Provide repeated-seed aggregation and versioned capability floors.
- [x] Dispatch one protected evaluation case per fresh worker and redact case-level failure identifiers from research-observation feedback.
- [x] Generate per-run ephemeral differential holdout suites from a frozen parent; persist suite data only in coordinator-only content-addressed artifacts.
- [x] Evaluate each candidate case in UID 65532 worker container, then compare in a separate UID 65533 evaluator container that receives only expected value and worker result.
- [ ] Separately operated evaluator service and durable confidential benchmark corpus — still requires external infrastructure; ephemeral differential tests are regression oracles, not independent correctness oracles.
- [ ] Fully automated repeated-seed scheduling and resource-efficiency aggregation — later enhancement; not required for the first deterministic smoke batch.

**Stage A exit:** the public baseline and deterministic child candidates are compared against the same versioned fixture suite; no claim of hidden-test independence is made.

## P4 — Bounded population loop

- [x] Define and validate bounded candidate proposals.
- [x] Preserve candidate artifacts, parent lineage and rejected candidates.
- [x] Implement deterministic parent selection, novelty and MAP-Elites statistics.
- [x] Implement bounded sequential candidate batches and per-trial fresh workspaces.
- [x] Add optional evaluation-to-observation feedback.
- [x] Add deterministic integer-literal mutation.
- [x] Add an end-to-end test for parent → mutation batch → evaluation → comparison → archive/reject → ledger verification.
- [x] Add an optional Gemini research-proposal adapter with ten-key rotation, configurable model cascades, bounded retries and sanitized errors; source generation and execution remain out of scope.
- [x] Add deterministic proposal quality triage and bounded cross-cycle near-duplicate detection with persisted Actions cache history.
- [x] Durable event-sourced queue with scoped leases, bounded retries and restart-resumable queued batches; crash-after-evaluation-before-ack recovery is covered by an integration test.
- [ ] Selection ablations against quality-only and random baselines — follow-up research task, not a launch blocker for the smoke batch.
- [ ] Outcome-calibrated proposal scoring and semantic critique — requires linking selected proposal IDs to later measured experiment outcomes.

**Stage A exit:** the bounded deterministic loop completes in CI tests and retains evidence for accepted and rejected candidates.

## P5 — Governance, evidence and recovery

- [x] Verify the evidence ledger hash chain and content-addressed artifact digests.
- [x] Export local immutable checkpoints and refuse overwrites.
- [x] Verify the ledger against a previously exported checkpoint to detect prefix truncation.
- [x] Keep execution default-off and retain the archive-write kill switch.
- [x] Persist evolution lane stop/resume events and block subsequent trials while stopped.
- [x] Require a configured machine recovery verifier to resume a stopped lane; verify ledger/checkpoint integrity and stop-signal clearance before cause-specific recovery checks.
- [x] Test ledger reopen, chain continuation, checkpoint verification and digest-verified artifact restore.
- [x] Sign CI security-review and rootless-runtime evidence artifacts with GitHub artifact attestations using OIDC/Sigstore; verify signer workflow identity.
- [x] Use SQLite synchronous=FULL and fsync artifact-store directory entries after durable links/replaces.
- [x] Verify cold-copy restore of a checkpointed evidence database and content-addressed artifacts into a clean directory.
- [x] Exercise actual coordinator process death between comparison commit and queue acknowledgement; recover without rerunning the trial.
- [x] Simulate SQLite disk-full and verify the existing ledger checkpoint remains unchanged.
- [ ] Physical host power-loss, Docker daemon-loss and restore onto a separate clean machine remain unverified on the ephemeral hosted runner; the clean-directory copy/restore simulation is covered.
- [ ] External local-ledger checkpoint anchoring outside GitHub Actions remains a residual limitation.
- [ ] Infrastructure-enforced worker identities — deferred until separate workers and credentials exist.

**Stage A exit:** local evidence and stop-state checks pass; the limitations of local anchors and runtime state are documented.

## P6 — CI, adversarial tests and launch decision

- [x] Run Ruff, mypy, pytest and coverage in GitHub Actions.
- [x] Test local-runner timeout, network denial, host-file read denial, subprocess denial and symlink escape.
- [x] Test destructive filesystem operation denial and typed result comparison.
- [x] Test Docker launch policy construction and fail-closed behavior without Docker.
- [x] Test candidate provenance, baseline binding, evaluation report binding and normalized metrics.
- [x] Test persisted lane stop, missing/rejecting recovery verifier, and successful machine-verified resume.
- [x] Test evidence checkpoint anchors and deterministic bounded end-to-end evolution.
- [x] Add a manual cloud CI workflow that runs the fixed Stage A script without persisted checkout credentials and retains run artifacts for 30 days. The workflow is configured for owner-triggered, push-triggered and scheduled runs every six hours.
- [x] Expand the Stage A matrix to five input-domain profiles × five deterministic random seeds, with eight additional generated fixtures per profile/seed (50 candidate trials per matrix run).
- [x] Add a deterministic automated repository security policy gate to CI; report explicitly disclaims human-audit status.
- [x] Retain and Sigstore-attest security review and rootless runtime evidence with workflow/source identity.
- [ ] Real Docker adversarial escape suite and independent human launch review — deferred to Stage B.

**Stage A exit:** exact commit passes CI, the development batch is fixed and reproducible, run artifacts are retained, and the owner explicitly authorizes execution.

## First development batch envelope

- One frozen, reviewed parent implementing a pure arithmetic function, evaluated against five separate input-domain profiles (small positive, negative/zero, wide range, sparse extremes, mixed regression).
- No more than three children; deterministic integer-literal ±1 mutation only.
- Public, deterministic known-answer fixtures.
- No external model or secrets are intentionally passed to the candidate process; network denial is best-effort, not OS-enforced; no repository writes or deployment permissions are granted.
- One fresh local runner workspace per candidate in a disposable cloud CI job.
- Stop on digest mismatch, malformed result, evaluation exception, ledger/checkpoint failure, unexpected filesystem operation or explicit stop signal.
- Preserve the manifest, candidate artifacts, baseline and child reports, evidence ledger and checkpoint.

## Launch decision boundary

**Approved operating envelope:** recurring Stage A deterministic research batches within the envelope above. These runs test public fixtures only and do not authorize arbitrary model-generated code or trusted-runtime changes.

**Not approved:** arbitrary model-generated Python, arbitrary patches, native extensions, network-enabled agents, self-modification of Genesis, production promotion or unrestricted recursive evolution. Those require Stage B controls and a separate launch decision.
