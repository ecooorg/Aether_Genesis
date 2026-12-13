# Safety and Governance

## Trust boundaries

Generated hypotheses, plans, patches, tool calls and candidate artifacts are untrusted. They cannot alter evaluator policy, access control, secrets, trusted baselines or promotion rules.

## Default-deny execution

- Candidate execution is disabled by default. The local development runner requires explicit opt-in and explicit acknowledgement of its limitations. The rootless Docker runner also requires explicit opt-in, Linux, a rootless daemon and an immutable image digest.
- No host filesystem access beyond a per-run workspace.
- No network access by default.
- Candidate processes receive no GitHub write, model-provider or deployment credentials.
- Enforce CPU, memory, wall-clock, disk, output and process-count limits at the OS/container/VM layer. Python audit hooks are defense-in-depth only and do not establish isolation.
- The current POSIX local runner is not suitable for hostile code or hosts containing secrets. It is not a substitute for a rootless container or disposable VM with syscall, filesystem and network policy.
- The Docker adapter requests `--network=none`, `--read-only`, no host mounts, non-root UID/GID, dropped capabilities, no-new-privileges, default seccomp, private IPC/cgroup namespaces, bounded PIDs, memory, CPU, tmpfs and output. It never pulls an image at runtime.
- Rootless Docker still shares the host kernel. Use a disposable micro-VM if kernel isolation is required. Real target-host tests are mandatory before enabling untrusted candidates.
- Terminate and record timed-out or resource-exhausting runs.

## Evaluation integrity

- Evaluator code and hidden test data must be outside candidate read and write access; the current fixture suite is not a hidden holdout.
- Candidate generation and evaluation are separate.
- Record evaluator version, task-set version, seed, provider metadata and artifact hashes. Use `RunManifest` for replay-complete provenance.
- Missing metrics, evaluator errors and partial runs are inconclusive, never passing.
- Include protected regression capabilities and held-out tests.

## Promotion

- Research workers cannot merge, release or deploy.
- Promotion requires a complete evidence bundle, passing gates and explicit human approval.
- Canary and rollback must be tested before production integration.
- Preserve the previous known-good version and a verified recovery path.

## Secrets

- Never commit credentials or place them in experiment artifacts.
- Prefer short-lived, narrowly scoped credentials.
- Never expose provider or repository secrets to candidate code.
- Offline tests and initial CI must work without API keys.

## Incident handling

Unexpected writes outside candidate workspaces, evaluator tampering, secret exposure or unexplained regression stop the affected experiment lane. Preserve bounded logs and artifacts for diagnosis. Evidence checkpoints are immutable local files but are not external signatures.


## Evaluation policy

Candidate comparisons may use a versioned `EvaluationPolicy` with normalized
per-capability hard floors and an explicit allowance for new failure cases.
Missing metrics or values below a configured floor reject the candidate. Candidate
runtime randomness is initialized from the pinned evaluation seed. Repeated reports
must share candidate, suite, evaluator, protected-suite and budget identities and
must use unique seeds before statistical aggregation. The current 95% interval is a
normal approximation for reporting; it is not, by itself, sufficient evidence for
promotion or a substitute for adequate sample counts and held-out evaluation.
