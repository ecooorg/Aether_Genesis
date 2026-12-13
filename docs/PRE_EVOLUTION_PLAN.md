# Plan to First Controlled Evolution Run

**Status:** implementation plan and readiness gate. The first evolutionary run is not
authorized by this document alone. It may begin only after every mandatory gate below
has evidence attached to the repository.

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
Do not enable it on a host with secrets or valuable writable data. A separately
maintained OS/container/VM sandbox is a mandatory prerequisite for the first
untrusted-candidate evolution run.

## Work packages

### P0 — Freeze scope and threat model

- [ ] Write down the candidate threat model: arbitrary code execution, infinite loops,
  memory exhaustion, disk exhaustion, fork/process abuse, network exfiltration,
  filesystem reads, evaluator tampering and artifact substitution.
- [ ] Classify assets: evaluator source, hidden test data, signing keys, model/API
  credentials, GitHub credentials, host files, trusted source tree and archive.
- [ ] Define trust zones and document which process owns each asset.
- [ ] Specify explicit non-goals: no production writes, no network, no secrets,
  no self-granted permissions, no candidate-controlled evaluator configuration.
- [ ] Define stop conditions and incident handling for escape attempts, hash
  mismatches, evaluator faults and unexplained regressions.
- [ ] Record an architecture decision for the selected isolation backend and its
  supported host platforms.

**Acceptance:** reviewed threat model, asset inventory, trust-boundary diagram and
written stop/rollback procedure exist in version control.

### P1 — Harden the execution worker

- [ ] Select a rootless container or disposable micro-VM backend with a maintained
  runtime; pin the base image by immutable digest.
- [ ] Run as a dedicated unprivileged UID/GID; drop all Linux capabilities.
- [ ] Use user, mount, PID, IPC and network namespaces (or equivalent VM controls).
- [ ] Disable network interfaces and deny socket creation at the OS policy layer.
- [ ] Mount the worker root read-only; expose only a fresh per-run workspace as
  writable temporary storage.
- [ ] Keep evaluator code and hidden suites outside candidate mounts and outside
  candidate-readable paths.
- [ ] Apply seccomp/AppArmor/SELinux or equivalent syscall policy; deny ptrace,
  namespace changes, mount operations, privilege escalation and device access.
- [ ] Enforce cgroup CPU, memory, PID and I/O limits; enforce wall-clock timeout,
  workspace byte quota, output quota and file-count quota.
- [ ] Bound stdout/stderr and structured result size; terminate the complete process
  tree on timeout or budget exhaustion.
- [ ] Pass only an allowlisted environment; verify that no tokens, home directories,
  SSH agents, cloud metadata or host sockets are visible.
- [ ] Produce a worker attestation containing image digest, policy version, resource
  limits, platform and runner version.
- [ ] Keep the local runner disabled by default; make production worker selection
  explicit in configuration.

**Acceptance:** automated negative tests prove that network, host filesystem,
credentials, process escape, privilege escalation and evaluator paths are
inaccessible. Resource-limit tests demonstrate reliable termination and cleanup.
A successful normal run and each denied operation are recorded as evidence.

### P2 — Freeze candidate and experiment contracts

- [ ] Specify the candidate interface and serialization format; reject unsupported
  language/runtime versions and non-deterministic input/output encodings.
- [ ] Bind each candidate to a SHA-256 digest and immutable artifact reference.
- [ ] Bind each experiment to parent digest, generator/configuration digest, seed,
  objective, budget, worker image/policy, evaluator ID/version and suite versions.
- [ ] Validate candidate output against a strict schema; reject NaN, infinity,
  oversized payloads, missing fields and extra unrecognized fields.
- [ ] Define deterministic replay inputs and preserve exact input artifacts.
- [ ] Separate candidate generation, execution and evaluation into different trust
  domains and process identities.
- [ ] Add schema-version migration rules for persisted lineage and experiment events.

**Acceptance:** round-trip/replay tests reconstruct an experiment from its ledger
events and immutable artifacts; digest tampering and malformed outputs are rejected.

### P3 — Establish trustworthy evaluation gates

- [ ] Create a public development suite for fast iteration.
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
- [ ] Add explicit evaluator self-tests and known-answer fixtures.

**Acceptance:** the baseline passes all protected gates; deliberately regressive,
incomplete, malformed and timed-out candidates are reliably rejected. Held-out
suite identity and content remain unavailable to candidate processes.

### P4 — Complete the evolutionary population loop

- [ ] Implement candidate generation as a replaceable provider-neutral interface.
- [ ] Generate a bounded batch of candidates from one selected parent and record
  generator provenance, prompts/configuration digest and random seeds.
- [ ] Add mutation operators with strict limits on patch size, file count and
  allowed paths; prohibit edits to evaluator, governance and worker policy.
- [ ] Run each candidate in a fresh worker workspace; never reuse writable state
  between candidates.
- [ ] Collect structured results and immutable logs from the worker.
- [ ] Automatically feed complete reports into SelfObservation and the research
  orchestrator with full provenance.
- [ ] Implement parent selection baselines: quality-only, novelty-aware and random
  selection for ablation.
- [ ] Keep novelty descriptors normalized, versioned and independently computed;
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

- [ ] Verify the evidence hash chain and all artifact hashes before and after every
  run.
- [ ] Export signed or independently stored ledger checkpoints.
- [ ] Add kill-switches for worker creation, candidate execution and archive writes.
- [ ] Ensure worker identities cannot write Git branches, releases, deployments or
  predecessor repositories.
- [ ] Exercise worker crash, host restart, timeout, disk-full and corrupt-artifact
  recovery.
- [ ] Preserve the known-good baseline and test restore from immutable artifacts.
- [ ] Add a run manifest that records code revision, configuration, worker image,
  evaluator version, suites, seeds, budgets and all candidate digests.
- [ ] Require explicit human authorization for the first live isolated batch and
  every later expansion of resource limits or trust scope.

**Acceptance:** recovery drills complete successfully; every decision can be
reproduced from a run manifest and artifacts; no candidate can promote or deploy
itself.

### P6 — CI, operational rehearsal and launch review

- [ ] Add unit tests for runner limits, malformed inputs/outputs, timeout cleanup,
  process-tree termination, audit records and platform gating.
- [ ] Add integration tests against the real isolation backend, not just mocks.
- [ ] Add adversarial tests for filesystem traversal, symlinks, network attempts,
  subprocess/fork attempts, resource exhaustion and output flooding.
- [ ] Run Ruff, mypy, pytest and coverage in CI; set a documented coverage floor.
- [ ] Add a scheduled sandbox image/dependency update and vulnerability review.
- [ ] Perform a dry run using only synthetic candidates and non-secret fixtures.
- [ ] Review all run artifacts, worker policy, evaluator independence and recovery
  evidence with a human reviewer.
- [ ] Publish a launch checklist with exact image digest, policy digest, suite
  versions, batch size, budgets and stop thresholds.

**Acceptance:** all automated checks pass; the dry run completes end-to-end; every
mandatory gate in P0–P6 has linked evidence; a human explicitly approves the
first controlled batch.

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
