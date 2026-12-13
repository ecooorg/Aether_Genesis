# Plan to First Controlled Evolution Run

**Status:** active implementation plan. Foundations are implemented across P0–P6, but
the first untrusted-candidate run remains blocked by external runtime provisioning,
protected evaluation assets, and operational verification. A check mark means a
repository implementation or document exists; it is not a claim of independent
security certification.

## Project operating profile

- Region: Zurich, Switzerland.
- Time zone: `Europe/Zurich`.
- Application, source, documentation, comments, logs and generated artifacts: English.
- Chat communication: Russian or English.
- Version each completed code-and-documentation cycle by updating root
  `VERSION_CYCLE`; GitHub Actions then updates package versions, changelog and tag.

## Definition: what "start of evolution" means

The first run is a controlled research experiment in a disposable, isolated worker:
one immutable parent candidate is used to generate a small bounded set of child
candidates; every child is evaluated against the same versioned public and protected
suites; only candidates that pass all hard gates and meet the declared comparison
rule can enter the research population archive.

It does **not** mean self-modification of Aether Genesis, changes to predecessor
repositories, production deployment, autonomous credential access, or unrestricted
recursive agent execution.

## Current implementation baseline

The repository now contains:
- a default-disabled local candidate runner with wall-clock, CPU, address-space,
  file-size and descriptor limits on POSIX, a temporary per-run workspace, a minimal
  environment, and Python audit restrictions on common network/process/filesystem
  operations;
- content-addressed candidate artifacts and append-only lineage events;
- deterministic quality/novelty parent selection, novelty scoring and a MAP-Elites
  grid over normalized behavior descriptors;
- candidate-vs-baseline comparison and evidence records; only accepted candidates
  are archived by the evolution engine.

The local runner is a development adapter, **not a security sandbox**. Python audit
hooks and resource limits do not prove containment against hostile or native code.
Do not enable it on a host with secrets or valuable writable data.

A rootless Docker adapter now exists in `src/aether_genesis/sandbox.py`. It fails
closed unless the host is Linux, the Docker daemon reports rootless mode and the
worker image is pinned by SHA-256. It requests no network, a read-only root, no host
mounts, a non-root UID, dropped capabilities, seccomp, private namespaces, bounded
CPU/memory/PIDs/tmpfs and bounded I/O. The repository-editing environment cannot
provision a trusted image or prove that a real target host is rootless; host
integration and adversarial verification therefore remain launch blockers.

## Work packages

### P0 — Freeze scope and threat model

- [x] Write down the candidate threat model: arbitrary code execution, infinite loops,
  memory exhaustion, disk exhaustion, fork/process abuse, network exfiltration,
  filesystem reads, evaluator tampering and artifact substitution.
- [x] Classify assets: evaluator source, hidden test data, signing keys, model/API
  credentials, GitHub credentials, host files, trusted source tree and archive.
- [x] Define trust zones and document which process owns each asset.
- [x] Specify explicit non-goals: no production writes, no network, no secrets,
  no self-granted permissions, no candidate-controlled evaluator configuration.
- [x] Define stop conditions and incident handling for escape attempts, hash
  mismatches, evaluator faults and unexplained regressions.
- [x] Record an architecture decision for the selected isolation backend and its
  supported host platforms.

**Acceptance:** threat model, asset inventory, trust-boundary description and stop
conditions are in version control. Independent security review is pending and cannot
be self-certified by implementation work.

### P1 — Harden the execution worker

- [x] Select rootless Docker as the initial backend and document the alternative
  micro-VM boundary. or disposable micro-VM backend with a maintained
  runtime; pin the base image by immutable digest.
- [x] Run as a dedicated unprivileged UID/GID; drop all Linux capabilities.
- [x] Request user, mount, PID, IPC and network isolation through rootless Docker (or equivalent VM controls).
- [x] Disable network interfaces and deny socket creation at the worker policy layer at the OS policy layer.
- [x] Mount the worker root read-only with a bounded temporary filesystem; expose only a fresh per-run workspace as
  writable temporary storage.
- [ ] Keep evaluator code and hidden suites outside candidate mounts and outside
  candidate-readable paths.
- [x] Apply Docker's default seccomp policy and no-new-privileges or equivalent syscall policy; deny ptrace,
  namespace changes, mount operations, privilege escalation and device access.
- [x] Enforce cgroup CPU, memory and PID limits, CPU-time ulimit, tmpfs and output limits; enforce wall-clock timeout,
  workspace byte quota, output quota and file-count quota.
- [x] Bound stdout/stderr and structured result size; kill the named container on timeout; terminate the complete process
  tree on timeout or budget exhaustion.
- [x] Pass only an allowlisted container environment; verify that no tokens, home directories,
  SSH agents, cloud metadata or host sockets are visible.
- [x] Produce a worker attestation when rootless daemon verification succeeds containing image digest, policy version, resource
  limits, platform and runner version.
- [x] Keep both candidate runners disabled by default; make production worker selection
  explicit in configuration.

**Acceptance:** launch contract and unit tests exist. **Blocked:** no trusted digest-pinned
worker image or target rootless Docker daemon is provisioned in this environment;
real integration, credential-exposure checks, kernel escape tests and complete
resource cleanup must be run on the target host before enabling execution.

### P2 — Freeze candidate and experiment contracts

- [x] Specify the candidate interface and serialization format; reject unsupported
  language/runtime versions and non-deterministic input/output encodings.
- [x] Bind each candidate to a SHA-256 digest and immutable artifact reference.
- [x] Bind run manifests to code revision, configuration, parent/candidate digests, seed, budget, worker image/policy, evaluator and suite versions, generator/configuration digest, seed,
  objective, budget, worker image/policy, evaluator ID/version and suite versions.
- [x] Validate finite JSON inputs and bounded result envelopes; malformed output fails closed; reject NaN, infinity,
  oversized payloads, missing fields and extra unrecognized fields.
- [x] Define deterministic replay inputs and immutable run manifests and preserve exact input artifacts.
- [ ] Separate candidate generation, execution and evaluation into different trust
  domains and process identities.
- [ ] Add schema-version migration rules for persisted lineage and experiment events.

**Acceptance:** round-trip/replay tests reconstruct an experiment from its ledger
events and immutable artifacts; digest tampering and malformed outputs are rejected.

### P3 — Establish trustworthy evaluation gates

- [x] Create a public development suite for fast iteration.
- [ ] Create a separately stored protected regression suite with access denied to
  candidate workers and candidate-generation prompts.
- [ ] Add held-out task families that are not used for candidate generation or
  parent selection.
- [ ] Add baseline candidate snapshots and verify their artifact digests.
- [ ] Define per-capability hard floors, not just one aggregate score.
- [ ] Define quality-improvement thresholds, confidence intervals and minimum sample
  counts for stochastic task families.
- [ ] Add repeated-seed evaluation and report variance, not only a single score.
- [ ] Add resource-efficiency metrics: CPU time, peak memory, wall time, output size
  and timeout rate.
- [ ] Ensure missing metrics, evaluator errors, incomplete runs and timeouts are
  inconclusive or rejected, never passing.
- [ ] Sign or independently checkpoint evaluator versions and protected-suite
  manifests; ensure candidates cannot modify either.
- [x] Add explicit evaluator self-tests and known-answer fixtures.

- [ ] Create protected hidden holdouts, repeated-seed statistical gates, confidence
  intervals and signed evaluator/suite manifests. (Requires private evaluation
  asset storage and independent evaluator operations not available in this repo
  editing environment.)

**Acceptance:** the baseline passes all protected gates; deliberately regressive,
incomplete, malformed and timed-out candidates are reliably rejected. Held-out
suite identity and content remain unavailable to candidate processes.

### P4 — Complete the evolutionary population loop

- [x] Implement candidate generation as a replaceable provider-neutral interface and
  strict bounded proposal validation.
- [ ] Generate a bounded batch of candidates from one selected parent and record
  generator provenance, prompts/configuration digest and random seeds.
- [ ] Add mutation operators with strict limits on patch size, file count and
  allowed paths; prohibit edits to evaluator, governance and worker policy.
- [ ] Run each candidate in a fresh worker workspace; never reuse writable state
  between candidates.
- [ ] Collect structured results and immutable logs from the worker.
- [x] Automatically feed evaluation reports into SelfObservation when the
  EvolutionEngine is configured with a ResearchOrchestrator. and the research
  orchestrator with full provenance.
- [x] Implement deterministic quality/novelty parent selection and a MAP-Elites archive
  baseline., novelty-aware and random
  selection for ablation.
- [x] Keep MAP-Elites descriptors normalized and deterministic, versioned and independently computed;
  compare novelty-aware selection with a quality-only baseline.
- [ ] Add MAP-Elites cell definitions and archive occupancy/diversity reports.
- [ ] Record accepted and rejected comparisons, including explicit rejection
  reasons, parent/child digests and protected-suite version.
- [ ] Prevent duplicate candidates and cycles in lineage; validate every parent
  reference against the archive.
- [ ] Add bounded population size, archive retention and deterministic tie-breaking.
- [ ] Make the entire cycle resumable after worker or coordinator restart.

**Acceptance:** an offline integration test executes a full parent → generated
children → isolated worker → independent evaluation → comparison → archive/reject
→ observation-ingestion cycle without manual database edits.

### P5 — Governance, recovery and reproducibility

- [x] Provide explicit evidence hash-chain verification and content-addressed artifact verification and all artifact hashes before and after every
  run.
- [ ] Export signed or independently stored ledger checkpoints.
- [x] Add default-off candidate execution and an archive-write kill switch, candidate execution and archive writes.
- [ ] Ensure worker identities cannot write Git branches, releases, deployments or
  predecessor repositories.
- [ ] Exercise worker crash, host restart, timeout, disk-full and corrupt-artifact
  recovery.
- [ ] Preserve the known-good baseline and test restore from immutable artifacts.
- [x] Add immutable run manifests that record code revision, configuration, worker image,
  evaluator version, suites, seeds, budgets and all candidate digests.
- [ ] Require explicit human authorization for the first live isolated batch and
  every later expansion of resource limits or trust scope.

**Acceptance:** recovery drills complete successfully; every decision can be
reproduced from a run manifest and artifacts; no candidate can promote or deploy
itself.

### P6 — CI, operational rehearsal and launch review

- [x] Add unit tests for runner limits, malformed inputs/outputs, timeout cleanup,
  process-tree termination, audit records and platform gating.
- [ ] Add integration tests against the real isolation backend, not just mocks.
- [ ] Add adversarial tests for filesystem traversal, symlinks, network attempts,
  subprocess/fork attempts, resource exhaustion and output flooding.
- [x] Run Ruff, mypy, pytest and coverage in CI with a 75% minimum coverage gate.
- [ ] Add a scheduled sandbox image/dependency update and vulnerability review.
- [ ] Perform a dry run using only synthetic candidates and non-secret fixtures.
- [ ] Review all run artifacts, worker policy, evaluator independence and recovery
  evidence with a human reviewer.
- [ ] Publish a launch checklist with exact image digest, policy digest, suite
  versions, batch size, budgets and stop thresholds.

**Acceptance:** CI and dry-run checks pass; all P0–P6 mandatory gates have linked
evidence; a human explicitly approves the first controlled batch. **Blocked:** no
target rootless host, trusted image digest, private holdout store or independent
security reviewer is available through repository editing alone.

## First-run envelope

The first run should be intentionally small:
- one frozen baseline parent;
- at most three child candidates;
- one fresh disposable worker per child;
- no network and no credentials;
- strict CPU, memory, wall-clock, disk and output quotas;
- public tests during development and protected/held-out evaluation outside the
  candidate trust domain;
- no automatic deployment, merge, production mutation or predecessor-repository
  writes.

The batch is stopped immediately on a sandbox escape signal, evaluator integrity
failure, artifact digest mismatch, unexpected write, secret exposure or unexplained
protected-capability regression.

## Definition of done before evolution starts

Evolution may start only when P0–P6 acceptance criteria are satisfied and reviewed.
The current local runner and archive implementation are useful foundations, but
they do not satisfy the OS-isolation, protected holdout, complete worker feedback
and operational rehearsal gates by themselves.


## Implementation status and blockers

| Package | Implemented in repository | External or deferred work |
|---|---|---|
| P0 | Threat model, asset classification, trust zones, stop conditions, ADR 0002 | Independent security review |
| P1 | Rootless Docker adapter, fail-closed checks, resource and network policy, attestation contract | Provision pinned image; verify rootless daemon; real integration and escape testing |
| P2 | Candidate/generator contracts, SHA-256 pins, bounded JSON, immutable run manifests | Schema migration policy and full multi-process trust separation |
| P3 | Public deterministic fixtures, known-answer tests, fail-closed candidate comparison | Private hidden holdouts, repeated stochastic seeds, confidence intervals, signed evaluator manifests |
| P4 | Bounded generation interface, lineage archive, parent selection, novelty/MAP-Elites, automatic observation feedback | Actual model/provider generator, patch mutation operators, batch queue and restart recovery |
| P5 | Evidence verification, local checkpoint export, archive kill switch, immutable run manifest | External signed checkpoint anchoring, crash/disk-full recovery drills, independent rollback verification |
| P6 | Ruff, mypy, pytest, coverage floor, local adversarial tests and Docker policy tests | Real rootless-host integration and independent launch review |

The remaining external tasks are deliberately not represented as complete. They are
skipped in the current repository-only implementation cycle and remain explicit
launch blockers rather than being simulated with unsafe local substitutes.
