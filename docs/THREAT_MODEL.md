# Threat Model and Security Boundaries

**Status:** P0 baseline documented; independent security review remains outstanding.

## Scope

The threat model covers generated candidate source, candidate inputs and outputs, experiment generators, worker processes, evaluation services, evidence storage, artifacts, CI, and the trusted Aether Genesis control plane.

## Adversaries and failure modes

Assume candidate code may be intentionally hostile or accidentally unsafe. Relevant behaviors include:
- arbitrary Python execution, dynamic imports, reflection and native-extension loading;
- infinite loops, memory exhaustion, CPU exhaustion, disk/output flooding and process creation;
- network access, DNS resolution, metadata-service access and data exfiltration;
- reading host files, environment variables, credentials, sockets, SSH agents and CI tokens;
- symlink/path traversal, race conditions, device access and filesystem escape;
- evaluator discovery or tampering, benchmark leakage, output spoofing and result forgery;
- artifact substitution, digest collision attempts, event replay and evidence-ledger rewriting;
- coordinator crash, worker crash, timeout, partial writes and corrupted artifacts.

The worker must be treated as compromised whenever candidate code is executing.

## Assets and classification

| Asset | Classification | Required boundary |
|---|---|---|
| Candidate source and inputs | Untrusted | Per-run isolated workspace only |
| Public fixtures | Non-secret | Read-only evaluation input |
| Protected/held-out suites | Confidential evaluation assets | Evaluator-only; never mounted or serialized to candidate |
| Evaluator code and policy | Trusted critical | Separate process/image and write-protected |
| GitHub, model and cloud credentials | Secret | Never passed to candidate worker |
| Host filesystem and sockets | Trusted critical | Not mounted or exposed |
| Evidence ledger and artifact store | Integrity-critical | Coordinator-only writes; content hashes verified |
| Known-good baseline | Trusted | Immutable digest and recoverable copy |
| CI signing/release credentials | Secret | Release workflow only; never worker environment |

## Trust zones

1. **Control plane:** validates requests, selects workers, enforces budgets, owns credentials and controls archive writes.
2. **Candidate worker:** executes one candidate in a disposable environment. Assume full compromise of this zone.
3. **Evaluator:** owns protected test data, validates result schema and computes metrics independently of candidate claims.
4. **Evidence plane:** stores immutable artifacts, provenance, event chain and run manifests.
5. **Release plane:** creates project versions from completed change-cycle markers; it has no candidate-execution responsibility.

## Mandatory controls

- Rootless container or disposable VM; immutable worker image digest.
- No network, no host mounts, no secrets, read-only root filesystem, non-root UID, dropped capabilities and no-new-privileges.
- Private PID/IPC/user/mount/network namespaces or equivalent VM controls.
- OS-enforced CPU, memory, PID, disk, file-size, output and wall-clock limits.
- Separate evaluator and hidden-suite storage; candidate output is untrusted and schema-validated.
- Fresh worker per candidate; destroy the worker and writable state after each run.
- SHA-256 verification for candidate and artifact identity; append-only evidence events.
- Explicit kill switches for worker creation, candidate execution and archive writes.
- No candidate permissions to write Git refs, releases, deployments or predecessor repositories.

## Stop conditions

Immediately stop the affected experiment lane on:
- unexpected host-visible filesystem or network access;
- credential, evaluator, hidden-suite or control-plane exposure;
- worker policy/image digest mismatch;
- candidate or artifact digest mismatch;
- worker timeout that does not terminate the complete worker;
- malformed or oversized result envelope;
- evaluator integrity failure, missing mandatory metrics or unexplained protected regression;
- evidence hash-chain verification failure.

Preserve worker metadata, bounded logs, candidate digest and artifacts. Do not retry automatically until the cause is classified.

## Residual risks and limitations

The current local POSIX runner and Python audit hook are not a security sandbox. They do not guarantee containment against native code, interpreter/runtime vulnerabilities or kernel attacks. The Docker backend is only acceptable after rootless-mode verification and real integration/adversarial tests on the target host. A container is not a substitute for a micro-VM when the threat model requires a stronger kernel boundary.

## Operational ownership

The project owner controls the first live isolated batch and any expansion of trust scope or resource budgets. Automation may prepare and validate a batch, but cannot authorize production promotion or grant itself additional privileges.
