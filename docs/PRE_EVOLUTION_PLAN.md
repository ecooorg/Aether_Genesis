# Plan to First Controlled Evolution Run

**Status:** active P0–P6 implementation plan. Repository foundations are in place,
but the first untrusted-candidate run remains blocked by external runtime provisioning,
protected evaluation assets and operational verification. Checkboxes describe work
committed to this repository; they are not independent security certification.

## Project operating profile

- Region: Zurich, Switzerland.
- Canonical time zone: `Europe/Zurich`.
- Application, source, documentation, comments, logs and generated artifacts: English.
- Chat communication: Russian or English.
- Version each completed code-and-documentation cycle by updating root
  `VERSION_CYCLE`; the release workflow updates package versions, changelog and tag.

## Definition of the first evolution run

One frozen parent candidate produces at most three child candidates. Each child runs
in a fresh disposable worker, is evaluated against identical versioned suites and
budgets, and is compared with the parent and protected baseline. Only candidates
passing all hard gates may enter the research population archive.

This is a research experiment, not self-modification of the trusted Aether Genesis
runtime, predecessor repositories, production deployment or unrestricted recursive
agent execution.

## Current implementation

- Local POSIX runner: default-disabled, resource-limited, Python audit restrictions;
  development-only and not a security boundary.
- Rootless Docker adapter: Linux-only, requires a rootless daemon and digest-pinned
  image; no network, read-only root, no host mounts, non-root UID, dropped
  capabilities, seccomp, private IPC/cgroup namespaces, bounded CPU/memory/PIDs,
  tmpfs, file descriptors, input/output and wall-clock time.
- Population archive: content-addressed candidate artifacts, immutable lineage,
  deterministic parent selection, novelty scoring and MAP-Elites.
- Candidate contracts: provider-neutral bounded proposal interface, parent/source
  digest validation and duplicate/size limits; deterministic integer-literal mutation
  and path-allowlisted multi-file patch validation with protected critical paths.
- Evaluation: pinned candidate/suite/seed/budget, fail-closed comparison, regression
  reasons, capability floors, minimum repeated samples and confidence lower-bound gates;
  preserve rejected candidate artifacts.
- Feedback: optional automatic report ingestion into SelfObservation.
- Governance: archive-write kill switch, immutable run manifest, versioned SQLite
  ledger schema and local evidence checkpoints; digest-verified atomic artifact restore.
- Versioning: semantic version update and annotated tag workflow, triggered only by
  the completed-cycle marker.

The repository editing environment cannot provision a trusted image, configure a
real rootless daemon, create private protected evaluation storage or perform an
independent security review. These tasks are explicitly skipped here and remain
launch blockers; they are not simulated with weaker substitutes.

## P0 — Scope, threat model and trust boundaries

- [x] Document arbitrary code execution, resource exhaustion, process abuse,
  network exfiltration, filesystem reads, evaluator tampering and artifact forgery.
- [x] Classify candidate inputs, public fixtures, protected suites, evaluator code,
  secrets, host files, evidence store, baseline and release credentials.
- [x] Define control-plane, candidate-worker, evaluator, evidence and release zones.
- [x] Define no-network/no-secrets/no-production-write/no-self-granted-permissions
  non-goals.
- [x] Define immediate stop conditions and evidence preservation procedure.
- [x] Record ADR 0002 selecting rootless Docker initially and micro-VM as the
  stronger-kernel-isolation alternative.
- [ ] Obtain independent security review of the threat model and trust boundaries.

**Exit:** threat model, asset inventory, trust zones, stop conditions and architecture
decision are version-controlled. Independent review remains pending.

## P1 — Harden the execution worker

- [x] Implement a rootless Docker adapter; fail closed on non-Linux hosts, missing
  Docker CLI, non-rootless daemon or mutable image references.
- [x] Require immutable SHA-256 image pinning and disable image pulls at runtime.
- [x] Request no network, read-only root, no host mounts, non-root UID/GID,
  capability drop, no-new-privileges and default seccomp.
- [x] Request private IPC/cgroup namespaces and enforce PID, memory, CPU-time,
  tmpfs, file-descriptor, input, output and wall-clock limits.
- [x] Kill the named container on timeout and attempt cleanup after every run.
- [x] Keep the worker environment allowlisted and provide no candidate credentials.
- [x] Add a minimal non-root worker Dockerfile requiring a digest-pinned Python base image, plus a provisioning and target-host verification guide.
- [x] Emit a worker attestation containing image digest, policy version, platform
  and resource limits when rootless daemon verification succeeds.
- [x] Keep local and container candidate execution disabled by default.
- [ ] Provision and pin a trusted Python worker image on the target rootless host.
- [ ] Run real integration tests on that host, including network, host filesystem,
  credential, process escape, resource exhaustion and cleanup tests.
- [ ] Verify container runtime version, seccomp profile and host kernel posture.
- [ ] Use a disposable micro-VM if the accepted threat model requires a stronger
  isolation boundary than a shared host kernel.

**Exit:** real target-host evidence demonstrates normal execution, denied operations,
resource enforcement and complete cleanup. Adapter unit tests alone do not satisfy
this exit.

## P2 — Candidate and experiment contracts

- [x] Define a provider-neutral candidate-generation protocol and bounded proposal
  schema.
- [x] Pin parent and candidate source with SHA-256; validate generator identity,
  configuration digest, seed, mutation identity, size and duplicate candidates.
- [x] Pin evaluation request to candidate digest, task suite identity/version,
  protected-suite version, seed and time budget.
- [x] Reject non-finite JSON and malformed/oversized worker result envelopes.
- [x] Add schema-versioned immutable replay manifests binding code revision, configuration digest,
  parent/candidate digests, worker image/policy, evaluator, suites, seeds and budgets.
- [x] Define and test SQLite evidence-ledger schema versioning: migrate legacy version 0 without data loss and reject newer unsupported schemas before mutation.
- [ ] Split candidate generation, worker execution and evaluation into separately
  deployed identities and trust domains.

**Exit:** manifests and immutable artifacts reconstruct experiment inputs; digest
mismatch and malformed result tests fail closed.

## P3 — Independent evaluation gates

- [x] Maintain public deterministic development fixtures and known-answer tests.
- [x] Require candidate identity, suite identity/version, non-negative seed, budget and
  evaluator identity/version to match before comparison.
- [x] Seed Python candidate randomness from the pinned evaluation seed and aggregate
  repeated-seed reports with sample variance and an approximate 95% confidence interval; promotion policy can require minimum samples and a minimum confidence lower bound.
- [x] Reject incomplete execution, missing accuracy metrics and newly introduced
  failure cases; preserve failure identifiers.
- [ ] Store protected regression and held-out suites outside this public repository
  and outside candidate-readable paths.
- [ ] Add separately versioned task families that are not used in candidate
  generation or parent selection.
- [ ] Freeze and verify baseline candidate artifact digests.
- [x] Define versioned per-capability hard metric floors and fail-closed missing-metric handling.
- [x] Add configurable minimum repeated-sample counts and an optional minimum 95% confidence lower-bound promotion threshold to the versioned evaluation policy.
- [ ] Automate repeated-seed scheduling, confidence-based promotion thresholds and
  resource-efficiency aggregation across full candidate batches.
- [ ] Sign evaluator binaries and suite manifests or anchor their digests in
  independently controlled storage.
- [ ] Validate evaluator independence and benchmark secrecy through an operational
  review.

**Exit:** baseline passes public and protected gates; regression, timeout, malformed
and incomplete candidates are rejected; candidate workers cannot read holdouts.

## P4 — Complete the population loop

- [x] Define provider-neutral bounded candidate-generation interface.
- [x] Validate proposals against pinned parent, generator configuration, seed,
  mutation identity, SHA-256 and byte/count limits.
- [x] Preserve candidate lineage and rejected candidate artifacts.
- [x] Implement deterministic quality/novelty parent selection, novelty scoring and
  MAP-Elites archive primitives.
- [x] Compare candidate reports with pinned baseline and record acceptance reasons.
- [x] Optionally feed every completed evaluation report into SelfObservation
  automatically through EvolutionEngine.
- [x] Add bounded sequential candidate batches with per-child trial isolation,
  total-budget checks, batch events and population/elite occupancy statistics.
- [ ] Connect a concrete model/provider generator; no generator credentials or
  provider integration are configured in this repository-only environment.
- [x] Add a deterministic bounded Python integer-literal mutator with pinned parent/configuration digests, reproducible seeds, candidate-count and byte limits; preserve source comments and reject invalid proposals.
- [x] Add a path-allowlisted, digest-verified multi-file candidate patch contract with file/count/byte limits and protected evaluator, governance, evidence and worker-policy paths; validation only, no trusted-checkout patch application.
- [ ] Add bounded batch execution, one fresh worker per candidate and coordinator
  queue orchestration.
- [ ] Add population/archive retention, occupancy/diversity reports and ablations
  against quality-only and random parent-selection baselines.
- [ ] Make batch execution resumable after coordinator or worker restart.

**Exit:** offline integration test completes parent → child batch → isolated worker →
independent evaluation → compare → archive/reject → automatic observation feedback.

## P5 — Governance, recovery and reproducibility

- [x] Verify evidence ledger hash chain and content-addressed artifact digests before
  and after each evolution trial and batch.
- [x] Export immutable local evidence checkpoints; refuse invalid ledger and
  overwrite of an existing checkpoint.
- [x] Add default-off execution controls and an archive-write kill switch.
- [x] Add replay-complete immutable run manifests.
- [ ] Sign checkpoints and export them to an independently controlled destination.
- [ ] Enforce worker identities with no Git, release, deployment or predecessor-repo
  write permissions at the infrastructure layer.
- [x] Test evidence-ledger reopen and hash-chain continuation after a coordinator restart; corrupted artifact refusal and digest-verified artifact restore have unit coverage.
- [ ] Test worker/host crash, timeout, disk-full and partial archive-write recovery.
- [x] Add digest-verified, atomic artifact restoration into a clean recovery workspace; overwrite is refused by default.
- [ ] Run full host/coordinator recovery drills and restore a complete known-good runtime baseline in a clean environment.
- [ ] Require explicit human authorization for the first live isolated batch and
  any later expansion of trust scope or resource limits.

**Exit:** recovery drills pass, decisions replay from manifests and artifacts, and
workers cannot promote or deploy candidates.

## P6 — CI, adversarial testing and launch review

- [x] Run Ruff, mypy, pytest and coverage in CI with a 75% minimum coverage gate.
- [x] Test local runner timeout, network denial, host-file read denial and subprocess
  denial.
- [x] Test Docker policy construction, immutable image requirement and fail-closed
  behavior when Docker is unavailable.
- [x] Test run manifest, candidate proposal validation, automatic feedback and
  archive kill switch.
- [ ] Run integration tests against a real rootless Docker daemon and pinned image.
- [x] Add unit checks for rootless-daemon detection, non-Linux fail-closed behavior, no privileged/host-mounted/host-network worker flags, minimal environment, noexec tmpfs and local-runner symlink escape denial.
- [ ] Add real worker adversarial tests for path traversal, process-tree escape, privilege escalation, output flooding, disk exhaustion and kernel/runtime faults.
- [ ] Run a synthetic end-to-end dry run and preserve all evidence artifacts.
- [ ] Review worker image digest, policy digest, protected suite versions, budgets,
  stop thresholds and rollback evidence.
- [ ] Obtain independent launch review and authorize the first controlled batch.

**Exit:** automated checks and target-host dry run pass; all mandatory gates have
linked evidence; a human explicitly authorizes the first batch.

## First-run envelope and stop conditions

- One frozen parent and no more than three children.
- One fresh disposable worker per child; no shared writable state.
- No network, credentials, host mounts, repository writes or deployment permissions.
- Strict CPU, memory, PID, wall-clock, disk/tmpfs, input and output limits.
- Public tests during development; protected and held-out evaluation only in the
  independent evaluator.
- Stop immediately on escape signal, secret exposure, evaluator tampering, digest
  mismatch, unexpected write, worker cleanup failure or unexplained regression.
- Preserve the run manifest, bounded logs, worker attestation, source artifacts,
  evaluator report and evidence checkpoint.

## Definition of ready to start evolution

P0–P6 exit criteria must all be met. The rootless adapter and unit tests are
implementation foundations, not proof of safe containment. Until P1, P3, P5 and P6
external gates are completed and reviewed, candidate execution remains disabled
and no untrusted evolutionary batch may start.
