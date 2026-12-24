# Threat Model and Security Boundaries

**Status:** development-stage threat model documented. A deterministic automated repository security policy gate runs in CI and its report is Sigstore-attested. Governance is fully automated: deterministic policy gates, independent AI review, reproducible tests and signed evidence control lifecycle transitions. Human review and manual approval are not runtime prerequisites. AI review is not proof of safety; unresolved uncertainty fails closed.

## Scope and development profile

Aether Genesis keeps candidate generation, orchestration and suite custody in a trusted coordinator. Candidate execution and per-case typed comparison now run in separate fresh rootless containers with distinct non-root UIDs. The evaluator container receives only one expected value and one candidate result, never candidate source or other suite cases. Both containers still share the same daemon, host kernel and pinned image; this is not a separately operated evaluator service. Ephemeral differential holdouts can be generated from a frozen parent and stored in coordinator-only content-addressed storage; no long-lived confidential benchmark corpus is configured.

Stage A permits only a frozen, reviewed, pure-function parent and deterministic integer-literal ±1 mutations. Model-generated source, arbitrary patches, native extensions, network-enabled agents and recursive self-modification are outside the current execution envelope of this repository. Twin candidates are evaluated only in Aether_Lab's isolated behavior exam (see [STAGE_B_AUTOMATED_GATE.md](STAGE_B_AUTOMATED_GATE.md)); its containers share a host kernel and are not proof against hostile code. The optional Gemini research workflow generates text-only hypotheses; it does not execute model output or apply source changes. Its adapter enforces a ten-slot key carousel, ordered light/strong model cascades, sanitized errors and cumulative per-cycle call/token budgets.

The local POSIX runner and Python audit hooks are development conveniences, not a security boundary. They must not be used to claim containment of hostile code. A Stage A run is limited to the deterministic mutation envelope in a disposable cloud CI job with no secrets and no write permissions. The separate Gemini proposal job has read-only repository permissions and no candidate-execution step. The optional predecessor adapter is separately constrained to three exact repository names, immutable commit references, bounded text files and unauthenticated GET requests; it has no write API. The experiment queue stores task payloads in the evidence ledger; queue payloads must not contain credentials or secrets, and workers receive only a hashed lease token in the ledger. Reviewed component staging stores verified bytes as inert artifacts and does not modify the trusted checkout.

## Adversaries and failure modes

For future untrusted execution, assume candidate code may be intentionally hostile or accidentally unsafe. Relevant behaviors include:
- arbitrary Python execution, dynamic imports, reflection and native-extension loading;
- infinite loops, memory exhaustion, CPU exhaustion, disk/output flooding and process creation;
- network access, DNS resolution, metadata-service access and data exfiltration;
- reading host files, environment variables, credentials, sockets, SSH agents and CI tokens;
- symlink/path traversal, race conditions, device access and filesystem escape;
- evaluator discovery or tampering, benchmark leakage, output spoofing and result forgery;
- artifact substitution, event replay and evidence-ledger rewriting;
- coordinator crash, worker crash, timeout, partial writes and corrupted artifacts;
- compromised or prompt-injected generators, model output and AI coding agents with repository write access;
- compromised dependencies, base images, GitHub Actions and release automation;
- operator error, including enabling the wrong runner or widening the candidate generator without revisiting isolation.

## Assets and classification

| Asset | Classification | Current treatment |
|---|---|---|
| Frozen Stage A parent and deterministic mutation configuration | Trusted input | Pinned by SHA-256; parent is a reviewed pure function |
| Candidate source and outputs | Untrusted proposal/result | Digest-checked; deterministic mutation only in Stage A |
| Public fixtures and case inputs | Non-secret | Used for development evaluation; individual inputs are visible to the candidate |
| Ephemeral differential holdout artifacts | Regression inputs and frozen-parent outputs | Stored in coordinator-only artifact storage; no candidate mount/network path; not an independent correctness oracle |
| Evaluator code and policy | Trusted critical | Currently in the coordinator process; not independently deployed |
| GitHub, model and cloud credentials | Secret | Must not be placed in candidate environment; Stage A workflow must not expose secrets |
| Host filesystem and sockets | Trusted critical | Local runner audit hooks do not guarantee isolation |
| Evidence ledger and artifact store | Integrity-critical | Coordinator writes; hash chain and artifact digests are verified |
| Local checkpoint file | Integrity anchor for development | Detects truncation relative to the saved prefix; not signed and not protected from an attacker who can replace both files |
| CI/release credentials | Secret | Not available to candidate process; release workflow remains separate |
| Gemini research prompt and response | Untrusted research data | Generated in a separate read-only workflow; stored as proposal artifacts and never executed |

## Trust responsibilities

1. **Coordinator/control plane:** validates proposals and requests, selects candidates, enforces budgets, invokes the runner, compares results and controls archive writes.
2. **Candidate execution:** a local development subprocess in Stage A; a disposable isolated worker is required for Stage B.
3. **Evaluation:** a logical component currently invoked by the coordinator. It uses public deterministic fixtures and is not an independent security domain.
4. **Evidence plane:** SQLite event ledger, content-addressed artifact store, manifests and local checkpoints.
5. **Release plane:** project versioning and release automation; candidate code has no intended authority to write Git refs, releases or deployments.
6. **Model-assisted research:** external Gemini calls occur only in the proposal job; generated text is untrusted, schema-validated and retained as artifacts. It cannot modify trusted files or invoke candidate execution.

## Stage A controls

- Only a frozen pure-function parent and deterministic integer-literal ±1 mutations are allowed.
- Candidate count, source size, inputs, wall time, CPU, memory, file size and output are bounded by the development runner where supported.
- Candidate subprocess receives a minimal environment; no model-provider, GitHub-write or cloud credentials are intentionally passed.
- No candidate network access is intended.
- Candidate and parent digests, suite identity/version/digest, seed, budget and evaluator identity are recorded.
- Baseline is bound to the selected parent; evaluator report is bound to the exact request and candidate digest.
- Result comparison is type-sensitive and accuracy must be normalized to [0, 1].
- Lane stop events persist in the evidence ledger; a stopped lane blocks further trials until an automated recovery verifier confirms the stop cause is resolved.
- Evidence ledger integrity is checked before and after trials; an optional local checkpoint anchor detects truncation of its saved prefix.
- These are development controls, not hostile-code containment or independent evaluation.

## Gemini proposal workflow controls

- The proposal workflow receives the ten named Gemini secrets only in its model-call step. It grants `contents: read`, checks out without persisted credentials and never runs model-produced source.
- API keys are sent in the HTTPS request header, not a URL, prompt, generated artifact or log. Failure reporting is restricted to key-slot labels, model identifiers and generic HTTP/network categories.
- The adapter deduplicates identical key values, allows at most twenty attempts for the primary key × model cascade, and stops trying alternate models for a key after an authentication failure. One malformed-response repair call is capped at four more attempts.
- Output is constrained to three to five bounded JSON proposals with falsifiable fields. Invalid output fails the job and is not treated as evidence.
- Proposal artifacts are untrusted; they cannot authorize experiments, change CI, write refs or alter evaluation policy.
- GitHub Actions logs confirmed that all ten secret environment slots were populated (values remain masked). Live calls have succeeded using the primary slot with both configured model IDs; the nine secondary credentials have not yet each been independently authenticated against Google's API.

## Stage B controls required before arbitrary untrusted code

- Rootless container or disposable VM with a verified immutable worker image and measured runtime posture. The current rootless job verifies read-only root and bounded 16 MiB /tmp and /dev/shm tmpfs mounts.
- No network, host mounts or secrets; OS-enforced CPU, memory, PID, disk, output and wall-clock limits.
- Fresh worker per candidate, Docker json-file logs capped at 1 MiB with one rotated file, parent-side output file-size limits, verified container absence after cleanup, and lane-stop on cleanup uncertainty.
- Per-case evaluator container with a distinct non-root UID and coordinator-only holdout artifact storage are implemented. A separately operated evaluator service/identity and independently controlled secret corpus remain outstanding.
- Authenticated or independently recomputed result handling; worker-supplied telemetry remains untrusted.
- Automated repository policy review is enforced in CI and CI evidence is Sigstore-attested. Independent AI security review and adversarial escape tests remain outstanding; human review is not part of the governance model.
- Externally controlled checkpoint anchoring and complete recovery drills where the deployment model requires them.
- Infrastructure-enforced identities with no repository, release, deployment or predecessor-repository write permissions.

## Stop conditions

Immediately stop the affected experiment lane on:
- unexpected host-visible filesystem or network access;
- credential, evaluator, hidden-suite or control-plane exposure;
- worker policy/image digest mismatch;
- candidate or artifact digest mismatch;
- worker timeout or cleanup uncertainty;
- malformed, oversized or unauthenticated result envelope;
- evaluator integrity failure, missing mandatory metrics or unexplained regression;
- evidence hash-chain or checkpoint-prefix verification failure;
- unexpected exception in a candidate batch or an explicit stop-file signal.

Preserve the run manifest, candidate source, bounded diagnostic output, evaluator report and evidence checkpoint when available. Do not resume until the configured automated recovery verifier classifies the stop cause and confirms the required recovery predicates.

## Residual risks and limitations

The local POSIX runner and Python audit hook do not guarantee containment against native code, interpreter/runtime vulnerabilities, audit-hook bypasses or kernel attacks. The Docker backend has passed benign worker and policy-negative integration tests on an ephemeral GitHub-hosted rootless daemon, but no adversarial escape suite or independent security review has been completed. That host reported no io.max block-device throttling support. The worker root is read-only and its general-purpose writable /tmp and /dev/shm are bounded 16 MiB tmpfs mounts, so candidate writes do not target persistent block-backed filesystems under the current policy. Effective memory, CPU and PID limits are verified from inside the worker container. The Docker evaluator dispatches one case to each fresh candidate container, withholding expected outputs and all other suite cases. A second container with UID 65533 performs only typed comparison of that result against the expected value. `EphemeralHoldoutStore` generates per-run random differential inputs from a frozen parent and stores the suite in the coordinator's content-addressed artifact store; only one input reaches each candidate container. This is regression detection, not an independent correctness oracle. Both containers share a rootless daemon and host kernel; a separately operated evaluator service and durable secret benchmark corpus remain absent. CI enforces a deterministic repository security policy gate and signs its evidence through GitHub artifact attestations. These controls do not constitute an independent human audit or adversarial container-escape certification.

## Operational ownership

The project operates under a pre-authorized, versioned policy envelope. Within that envelope, automation may start Stage A, schedule and resume lanes after successful machine-verified recovery, evaluate candidates, and advance lifecycle states when all required evidence gates pass. No per-run owner authorization or manual approval is required.

The runtime cannot modify its own trust roots, policy limits, credential scopes, network permissions, deployment permissions or allowed execution classes. Any attempt to expand authority is denied by default. Policy changes must arrive as a separately versioned configuration/source change and pass repository integrity and security gates before activation. Candidate and research agents cannot alter policy or promote themselves.
