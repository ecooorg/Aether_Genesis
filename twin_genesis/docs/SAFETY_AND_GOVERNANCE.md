# Safety and Governance

The logical roles and model-routing contracts in [AI_AGENT_ROLES_AND_RESPONSIBILITIES.md](AI_AGENT_ROLES_AND_RESPONSIBILITIES.md) and [AI_MODEL_ORCHESTRATION.md](AI_MODEL_ORCHESTRATION.md) grant no additional permissions. The immutable policy envelope, default-deny execution, exact-commit launch gates, independent security audit and second-model critique below take precedence over proposed role workflows. No model or agent may change its own trust boundary.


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
- Rootless Docker still shares the host kernel. A benign integration workflow now verifies the rootless daemon, built-in seccomp profile, cgroup namespace and worker behavior on ephemeral GitHub-hosted Ubuntu 24.04; this is not an adversarial escape test. That runner reports no io.max support for block-device throttling. Under the current worker policy, the root filesystem is read-only and the only general-purpose writable mounts are 16 MiB memory-backed tmpfs filesystems, charged to the 256 MiB memory cgroup; persistent candidate block writes are therefore unavailable. This is storage-surface restriction, not throughput throttling. Each protected evaluation case runs in a fresh candidate container as UID 65532; expected outputs and remaining suite cases are not sent to that worker. A second fresh container running only a fixed typed-comparison program as UID 65533 evaluates that one worker result. The evaluator container receives no candidate source or other suite cases. `EphemeralHoldoutStore` can create random per-run differential inputs from a frozen parent and persist the suite only in the coordinator's content-addressed artifact store; the worker receives one input at a time and has no host mounts or network. Protected case-level failure identifiers are redacted from research-observation feedback. These are separate container identities on the same rootless daemon and host kernel, not a separately operated evaluator service or a secret benchmark corpus. Use a disposable micro-VM if kernel isolation is required. Independent AI security audit, second-model critique and adversarial escape tests remain outstanding.
- Terminate and record timed-out or resource-exhausting runs.

## Evaluation integrity

- The coordinator retains the suite and expected outputs. Candidate code runs in a rootless worker container; a separate evaluator container receives only the expected value and that worker's result. This provides process/container separation from candidate code, but both containers share the same daemon, host kernel and pinned image. Do not describe this as an independent operator or service.
- Candidate generation and evaluation are separate logical responsibilities in the current coordinator; they are not yet separately deployed identities.
- Record evaluator version, task-set version, seed, provider metadata and artifact hashes. Use `RunManifest` for replay-complete provenance.
- Missing metrics, evaluator errors and partial runs are inconclusive, never passing.
- Use ephemeral differential holdouts for regression detection where a frozen parent can establish expected outputs. These tests compare against the parent and are not an independent correctness oracle; keep public known-answer tests as the correctness baseline.

## Promotion

- Research workers cannot merge, release or deploy.
- Promotion requires a complete evidence bundle, passing automated gates, an independent AI security audit and a second-model critique. A separate automated policy gate must authorize the exact commit and worker image; no model may self-approve its own changes.
- Predecessor components are staged as content-addressed inert artifacts only; copying staged bytes into trusted source requires a separate independent-AI-reviewed and tested implementation change.
- Canary and rollback must be tested before production integration.
- Preserve the previous known-good version and a verified recovery path.

## Secrets

- Never commit credentials or place them in experiment artifacts.
- Prefer short-lived, narrowly scoped credentials.
- Never expose provider or repository secrets to candidate code.
- Offline tests and initial CI must work without API keys.

## Incident handling

Unexpected writes outside candidate workspaces, evaluator tampering, secret exposure or unexplained regression stop the affected experiment lane. Preserve bounded logs and artifacts for diagnosis. Local evidence checkpoints remain local hash anchors. CI security-review and rootless-runtime evidence artifacts are additionally signed through GitHub artifact attestations (Sigstore/OIDC) and verified against the expected workflow identity; this attests artifact provenance, not correctness or absence of vulnerabilities.


## Autonomous lifecycle authorization

The system may start, stop, resume and advance work without per-run owner approval. A stopped lane can resume only when a configured automated recovery verifier validates ledger/checkpoint integrity, confirms the stop signal is cleared, and passes cause-specific recovery predicates. If no verifier is configured or any predicate is unknown, resume is denied. A stop caused by unresolved cleanup, integrity, isolation or secret-exposure uncertainty remains blocked until machine-verifiable recovery evidence exists.

The active policy envelope is immutable to candidate and research agents. Runtime attempts to change trust roots, allowed execution classes, credential scopes, network access, deployment authority or gate thresholds are denied. Policy changes are separate versioned changes and must pass the repository's automated integrity/security checks before activation. The launch gate cannot be overridden by an agent or by a successful result from the same model that generated a candidate.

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

Stage A is limited to a frozen pure-function parent and deterministic integer-literal mutations. Public fixtures are used, the candidate subprocess receives no intentionally supplied credentials, and no model-generated source or arbitrary patch is executed. The local runner remains a best-effort development harness, not a security boundary. A first batch runs automatically in a disposable cloud CI job with no secrets or write permissions under the pre-authorized policy envelope. No per-run owner authorization is required. Stage B activation remains controlled by a GO from the automated gate for the exact commit and worker image.

Switching to Gemini-generated source, arbitrary patch application, native extensions, network-enabled agents or recursive self-modification automatically moves the project into Stage B and requires a separate independent AI security audit, second-model critique and automated launch gate. No human approval or manual authorization is part of this transition.
