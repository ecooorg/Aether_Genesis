# Independent AI Security Re-Audit Brief — Aether Genesis

**Status:** Stage B remains NO-GO pending remediation verification and a fresh independent AI audit. This brief is a test plan, not a security certification.

## 1. Project operating principle

Aether Genesis uses an autonomous development and verification model governed by a pre-authorized machine-enforced policy.

- Development, testing, security review and technical decisions are performed by AI models and automated controls.
- Human review, human signatures, external human specialists and per-run owner authorization are not prerequisites.
- Security independence is pursued through model separation, isolated execution, reproducible tests, signed evidence and cross-model critique.
- An AI review is not proof of safety; disagreement and uncertainty must fail closed.

## 2. Audit target

Repository: https://github.com/ecooorg/Aether_Genesis

The auditor must resolve and record the actual main HEAD before testing. The earlier audit targeted:

- Audited HEAD: 8f7864ad5ae099dc97ed8aefd19cf26871b77610
- Last previously verified code revision: de4316f952d0bc30474ef2467088fab6beb2492e

The remediation commits after that revision must be audited as a new target. Do not carry forward an earlier GO/NO-GO result to a new commit.

Record:
- exact commit SHA;
- worker image digest;
- workflow run IDs;
- artifact SHA-256 values;
- Python, Docker and kernel versions;
- reviewer model and provider provenance.

## 3. Components in scope

Read the full contents of:

- src/aether_genesis/sandbox.py
- src/aether_genesis/evidence.py
- src/aether_genesis/holdout.py
- src/aether_genesis/proposal_registry.py
- src/aether_genesis/artifacts.py
- src/aether_genesis/evaluation.py
- src/aether_genesis/experiment_queue.py
- src/aether_genesis/research_controls.py
- src/aether_genesis/evolution.py
- scripts/validate_gemini_candidate.py
- scripts/review_gemini_proposal.py
- scripts/probe_rootless_runtime.py
- all files under .github/workflows/
- all files under sandbox/
- the associated tests and threat-model documentation.

Do not treat this list as exhaustive. Inspect any additional code reached by the candidate, evaluator, evidence, queue or workflow execution paths.

## 4. Prior audit findings to re-test

The attached audit identified the following:

| Finding | Severity | Required re-test |
|---|---:|---|
| F-01 | HIGH | Candidate cannot forge the harness result envelope or modify supervisor state; import-time exit and forged stdout PoCs fail closed. |
| F-02 | HIGH | Candidate language allowlist rejects imports, attributes, generator frames, subprocess access and dynamic execution; container boundary is tested independently. |
| F-03 | MEDIUM | AST validator rejects every non-allowlisted node, including generator/frame introspection and arbitrary attributes. |
| F-04 | HIGH | Rewritten SQLite history and forged local checkpoints cannot pass signed-checkpoint or externally attested artifact verification. |
| F-05 | MEDIUM | Cache restoration cannot inject an unauthenticated evidence ledger or branch-wide cache prefix. |
| F-06 | MEDIUM | Every GitHub Action is pinned to an immutable commit SHA. |
| F-07 | LOW | Candidate-controlled source, result and exception text cannot inject into logs, reports or later model prompts. |
| F-08 | LOW | Release write credentials are scoped to the publication job and publication is gated on tests. |
| F-09 | LOW | Docker repository signing key is checked against its pinned fingerprint before trust. |
| F-10 | MEDIUM | Proposal review events bind to an AI model identity and SHA-256 review-report reference; report provenance is attested. |
| F-11 | MEDIUM | Differential holdouts include deterministic boundary cases around numeric literals in the frozen parent. |
| F-12 | MEDIUM | Attestation records observed daemon security options and observed image identity, and distinguishes requested limits from runtime-probed limits. |
| F-13 | MEDIUM | Dockerfile and worker build use an immutable base-image digest. |

A code change is not proof that a finding is fixed. Re-run the original PoCs where safe, add regressions, and inspect actual runtime evidence.

## 5. Mandatory runtime adversarial tests

Use a disposable rootless Docker environment. Do not run destructive tests against a persistent host or trusted workspace.

Test:
- forged result envelope and early process exit;
- attempts to inspect or mutate supervisor state;
- filesystem traversal, symlink and descriptor abuse;
- Docker socket and host filesystem access;
- environment and secret visibility;
- network access;
- process, CPU, memory, output and disk exhaustion;
- access to other containers;
- candidate/evaluator interference;
- malformed JSON, NaN, oversized outputs and deeply nested values;
- timeout, worker death and orphan cleanup;
- daemon restart and worker relaunch;
- corrupted SQLite, disk-full and artifact-store damage;
- replay or replacement of old checkpoints and attestations.

Record the exact attack, expected control, actual result and evidence digest. A test not run is NOT TESTED, never PASS.

## 6. Evidence integrity

Verify both local and external integrity layers:

1. SQLite event-chain verification.
2. HMAC-signed checkpoint verification when strict signing is enabled.
3. GitHub artifact attestation for CI-produced proposal, ledger, Stage A and runtime evidence.
4. Attestation signer workflow and source commit identity.
5. Cache contents and cache key scope.
6. Replay, rollback and replacement attempts.

Important limitation: HMAC signing is only effective when the key is stored outside the ledger and artifact store. Unsigned local checkpoints are not independent trust anchors. Do not claim that local SHA-256 alone prevents a coordinated rewrite.

## 7. Evaluator and holdout independence

The candidate and evaluator currently use separate rootless containers and distinct UIDs but share a Docker daemon and host kernel.

Verify:
- candidate receives one input only;
- expected values and other protected cases are withheld;
- candidate output cannot control evaluator code or decision logic;
- candidate errors and result text are not forwarded as trusted instructions;
- holdout generation covers boundaries, not only random values;
- holdout artifacts are inaccessible to candidate and proposal-generation workers;
- the evaluator does not claim correctness beyond the evidence actually available.

A differential holdout generated from the frozen parent is a regression oracle, not an independent correctness oracle. Explicitly report this limitation.

## 8. CI/CD and supply chain

Check:
- every Action is pinned by immutable commit SHA;
- base and worker images are pinned by digest;
- Docker repository key fingerprint is verified;
- workflow permissions follow least privilege;
- secrets are exposed only to the model/API step that requires them;
- candidate code never runs in a job with secrets or repository write permissions;
- proposal evidence is externally attested and verified before review;
- cache restoration cannot restore an unauthenticated ledger;
- release publication occurs only after verification and in a job-scoped write context.

## 9. Independent AI review protocol

The primary auditor must be a model that did not implement the remediation.

The auditor must:
- construct its own threat model;
- inspect source rather than relying on this brief;
- run or independently reproduce the PoCs;
- inspect the exact commit and artifact digests;
- distinguish confirmed, probable and untested findings;
- produce a machine-readable evidence manifest;
- state residual risk and confidence for every finding.

A second, different AI model must critique the report, identify missing attack paths and challenge any GO recommendation. If models disagree, preserve the disagreement and default to the more conservative outcome until resolved by further tests.

Model independence is not the same as provider independence. If both models use the same provider or closely related model families, state that limitation.

## 10. Required deliverables

Create:

- docs/INDEPENDENT_AI_SECURITY_AUDIT_REPORT.md
- artifacts/security-audit/evidence.json
- a reproducible test command list;
- a remediation list linked to finding IDs;
- a residual-risk register;
- a final decision: GO, CONDITIONAL GO or NO-GO.

Every finding must include severity, confidence, affected commit, component, prerequisites, attack path, impact, reproduction evidence and remediation.

## 11. Stage B acceptance gate

Stage B remains NO-GO until:

- F-01, F-02 and F-04 are fixed and independently re-tested;
- no unresolved Critical or High findings remain;
- all Medium findings are fixed or have documented automated compensating controls;
- real rootless runtime adversarial tests pass;
- recovery drills pass;
- evaluator and holdout limitations are explicitly accounted for;
- the exact worker image digest and commit are bound to evidence;
- a second AI model has critiqued the primary audit;
- the resulting decision is tied to the exact audited commit.

This gate requires reproducible evidence and independent AI verification. It does not require human approval or manual launch authorization.
