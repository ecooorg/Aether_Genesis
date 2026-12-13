# Safety and Governance

## Trust boundaries

Generated hypotheses, plans, patches, tool calls and candidate artifacts are untrusted. They cannot alter evaluator policy, access control, secrets, trusted baselines or promotion rules.

## Default-deny execution

- Candidate execution is disabled by default. The local development runner requires explicit opt-in and explicit acknowledgement of its limitations. The rootless Docker runner also requires explicit opt-in, Linux, a rootless daemon and an immutable image digest.
- The local runner's workspace is a convention enforced by best-effort audit hooks, not a hard host-filesystem boundary.
- No network access by default.
- Candidate processes receive no GitHub write, model-provider or deployment credentials.
- Enforce CPU, memory, wall-clock, disk, output and process-count limits at the OS/container/VM layer. Python audit hooks are defense-in-depth only and do not establish isolation.
- The current POSIX local runner is suitable only for controlled development mutations of a frozen, reviewed, pure-function parent in a disposable environment without secrets. It is not suitable for arbitrary model-generated or hostile code and is not a substitute for a rootless container or disposable VM with syscall, filesystem and network policy.
- The Docker adapter requests `--network=none`, `--read-only`, no host mounts, non-root UID/GID, dropped capabilities, no-new-privileges, Docker's default seccomp profile (no custom profile override), private IPC/cgroup namespaces, bounded PIDs, memory and CPU, 16 MiB /tmp and /dev/shm tmpfs mounts, 1 MiB json-file logs and a parent-side RLIMIT_FSIZE output cap. It verifies container absence after cleanup and stops the evolution lane if cleanup cannot be confirmed. It never pulls an image at runtime.
- Rootless Docker still shares the host kernel. A benign integration workflow now verifies the rootless daemon, built-in seccomp profile, cgroup namespace and worker behavior on ephemeral GitHub-hosted Ubuntu 24.04; this is not an adversarial escape test. That runner reports no io.max support for block-device throttling. Under the current worker policy, the root filesystem is read-only and the only general-purpose writable mounts are 16 MiB memory-backed tmpfs filesystems, charged to the 256 MiB memory cgroup; persistent candidate block writes are therefore unavailable. This is storage-surface restriction, not throughput throttling. Each protected evaluation case runs in a fresh worker container; expected outputs and remaining suite cases are not sent to that worker, and protected case-level failure identifiers are redacted from research-observation feedback. The evaluator remains in the trusted coordinator and no operational secret holdout is configured. Use a disposable micro-VM if kernel isolation is required. Independent human security review and adversarial tests remain mandatory before enabling untrusted candidates.
- Terminate and record timed-out or resource-exhausting runs.

## Evaluation integrity

- The current evaluator runs in the coordinator process and the current fixtures are public. Do not describe this as independent evaluation or hidden-test protection. Before Stage B, evaluator code and protected suites must be moved outside candidate read and write access.
- Candidate generation and evaluation are separate logical responsibilities in the current coordinator; they are not yet separately deployed identities.
- Record evaluator version, task-set version, seed, provider metadata and artifact hashes. Use `RunManifest` for replay-complete provenance.
- Missing metrics, evaluator errors and partial runs are inconclusive, never passing.
- Include protected regression capabilities and held-out tests before Stage B; they are not a Stage A requirement.

## Promotion

- Research workers cannot merge, release or deploy.
- Promotion requires a complete evidence bundle, passing gates and explicit human approval.
- Predecessor components are staged as content-addressed inert artifacts only; copying staged bytes into trusted source requires a separately reviewed and tested implementation change.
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


## Development-stage evolution boundary

Stage A is limited to a frozen pure-function parent and deterministic integer-literal mutations. Public fixtures are used, the candidate subprocess receives no intentionally supplied credentials, and no model-generated source or arbitrary patch is executed. The local runner remains a best-effort development harness, not a security boundary. A first batch must run in a disposable cloud CI job with no secrets or write permissions and requires explicit owner authorization.

Switching to Gemini-generated source, arbitrary patch application, native extensions, network-enabled agents or recursive self-modification automatically moves the project into Stage B and requires a separate launch review.
