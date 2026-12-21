# Autonomous Security and Recovery Controls

## Scope and assurance language

This document describes controls implemented without external credentials or operator participation. It distinguishes implementation evidence from assurance that still requires an independent party. The automated review is not a human audit, the differential holdout is not an independent correctness oracle, and process-level fault injection is not a physical host power-loss drill.

## Automated repository security review

`scripts/security_gate.py` runs in the main CI workflow and emits a versioned JSON report. It checks least-privilege workflow permissions, checkout token persistence, rootless worker policy, absence of privileged/host mounts/network, cleanup fail-closed behavior, per-case evaluation dispatch, protected-feedback redaction, default-off execution, worker secret isolation, proposal-only model workflow, dangerous workflow triggers, and the Stage B governance boundary.

The report includes the source commit, every check result, `candidate_code_executed=false`, and `is_independent_human_review=false`. Negative unit tests verify that host-network, secret-injection and privileged workflow changes fail the gate. CI retains the report.

This is a deterministic policy scanner over repository text plus unit-tested assumptions. It does not prove absence of vulnerabilities, understand all program semantics, test kernel escape paths, or replace independent human review.

## Per-case isolated evaluator

For each protected suite case:

1. A fresh rootless candidate container runs as UID 65532 and receives exactly one input.
2. The candidate source, expected output and other suite cases are not shared with the evaluator container.
3. A second fresh rootless container runs a fixed typed-comparison program as UID 65533.
4. The evaluator receives only the expected value and the candidate worker's result envelope. It returns a boolean decision.
5. Any evaluator timeout, malformed result, policy block or cleanup uncertainty is a failed/inconclusive evaluation, never a pass.

Both containers use the same digest-pinned image, rootless Docker daemon and host kernel. This provides a process/container boundary from candidate code, but it is not an independently operated evaluator service or a separate host trust domain.

## Ephemeral differential holdouts

`EphemeralHoldoutStore` builds additional regression cases from the input types represented in a public suite:

- It uses a cryptographically random seed by default and commits to that seed without persisting the seed itself.
- It generates bounded, unique inputs within the observed JSON type families.
- A frozen parent candidate computes expected outputs inside the configured runner; invalid parent outputs are discarded and insufficient valid cases fail closed.
- The generated suite is marked protected and stored as a content-addressed artifact in the coordinator's artifact store.
- The candidate worker has no host mounts or network and receives one input at a time. It never receives expected outputs or other suite cases.
- The artifact digest, parent digest, public-suite digest and seed commitment allow exact suite restoration after a coordinator restart.

This is a differential regression oracle: it checks that a child preserves or improves on a frozen parent's behavior on new inputs. It does not prove that the parent is correct, that the generated inputs cover the task domain, or that a malicious parent cannot encode incorrect behavior. Keep independent public known-answer fixtures and explicit capability floors.

## Crash and storage recovery

The local durability baseline now includes:

- SQLite WAL with `synchronous=FULL` on every ledger connection.
- File fsync before content-addressed artifact linking and parent-directory fsync after link/replace.
- Digest verification after racing artifact creation and before restore.
- A subprocess test that terminates the coordinator with `os._exit` after the comparison event commits but before queue acknowledgement; a new coordinator recovers the expired lease and completes without rerunning the evaluation.
- A SQLite `max_page_count` disk-full fault injection that verifies the previous ledger checkpoint and hash chain remain unchanged.
- A cold-copy restore test checkpoints the SQLite WAL, copies the database and content-addressed artifacts into a clean directory, then verifies the restored hash chain and artifact digest.
- Existing tests for checkpoint truncation, corrupted artifacts, stale leases, and cleanup uncertainty.

These tests validate process crash and storage error paths on the test host. They do not emulate power loss at the hardware/cache layer, Docker daemon termination, filesystem corruption, or clean-machine restoration.

## Cryptographic evidence anchoring

The main CI security report and rootless runtime evidence are signed with the pinned `actions/attest` action using GitHub OIDC and Sigstore. A separate least-privilege attestation job downloads the evidence artifact, signs its digest, and verifies the signer workflow identity. Rootless runtime evidence is attested in a separate job after the worker job has completed, so the Docker worker job receives no OIDC signing permission.

For this public repository, GitHub artifact attestations provide an externally verifiable provenance record linked to repository, workflow and source commit. They do not assert that the software is secure or that the evidence claims are true. Local development ledger checkpoints remain local anchors; they are not independently signed by this mechanism.

## Remaining limits

- Independent human security review remains outstanding and cannot be truthfully self-issued by the implementation agent.
- No adversarial container escape suite or micro-VM isolation boundary has been independently validated.
- Candidate and evaluator containers share the rootless Docker daemon and host kernel.
- A separately operated evaluator service and durable externally controlled secret benchmark corpus are not configured.
- Differential holdouts test regression against a frozen parent, not correctness against an independent oracle.
- Physical host power-loss, Docker daemon-loss and clean-machine recovery drills remain unverified.
- The hosted runner does not expose cgroup v2 `io.max`; persistent candidate block writes are prevented by read-only root and bounded tmpfs, but I/O throughput throttling is not available.

Stage B remains NO-GO for unrestricted arbitrary/model-generated candidate code until the remaining security and governance conditions are objectively satisfied. None of the controls in this document grants execution or production-promotion authorization.


## Latest verified CI evidence (2026-12-13)

- Main CI run: 49138144327, source commit `3a0abc128796a8427efac82f410b7d69ff82c367`; Ruff and mypy passed; 215 tests passed, 12 cloud-only tests skipped in the general job; coverage 83.78%.
- Rootless Docker run: 49138106738, source commit `366b2ca1cf4be714e55257c3809a93a990724e34`; 30 real rootless integration tests passed, including per-case evaluator separation, differential holdout generation/evaluation, control-plane path probes, cgroup enforcement and cleanup behavior.
- Both the CI security-report attestation and rootless evidence-manifest attestation jobs succeeded; each ran `gh attestation verify` against the expected workflow identity.
- The rootless runtime evidence is from the exact code-bearing commit; the subsequent main commit changed only the automated policy-test fixture.


## Current verification snapshot

- CI run 49139242383 on commit `cfb9e1d4ddfd169aa60c3475e29f88ab2fdd3589`: 216 passed, 12 cloud-only tests skipped, 83.79% coverage; all 16 automated security policy checks passed.
- Rootless run 49138106738 on commit `366b2ca1cf4be714e55257c3809a93a990724e34`: 30 passed, including end-to-end differential holdout generation and isolated evaluation.
- CI security-report and rootless-runtime evidence attestations completed and successfully verified the GitHub workflow identity.
- Stage A matrix run 49140232073 independently re-opened and re-verified all 25 run ledgers, pre/final checkpoints and archived candidate artifacts; it hashed 201 evidence files, then signed the aggregate manifest. The attestation is available in the repository's GitHub attestations.
