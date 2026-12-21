# Aether Genesis — Implementation and Security Remediation Status

**Updated:** 2026-12-13  
**Governance:** human-free development and verification; independent AI models and automated controls only.  
**Stage B:** NO-GO pending a fresh independent AI security re-audit.

## 1. Verified baseline

The earlier implementation completed:
- ACE curriculum import with six bounded skills and 600 generated public Genesis transfer cases;
- Stage A deterministic matrix with 25 scenarios, 50 candidate trials, 25 accepted and 25 rejected;
- event-sourced ProposalRegistry with cycle-scoped proposal references and experiment linkage;
- inert Gemini candidate generation and static validation;
- CI with test, lint, type-check and signed security-policy evidence;
- rootless Docker integration and signed runtime evidence.

These historical results are tied to their original commit and must not be treated as verification of later changes.

## 2. Security remediation implemented

### F-01 — Candidate execution can forge the harness result

Implemented:
- candidate code now executes in a separate child process, not in the supervisor process;
- the child receives only serialized candidate input;
- the child runs isolated Python with a restricted builtin set;
- candidate source must contain exactly one undecorated solve(value) function;
- the evaluator uses a separate worker and a pure-function comparison protocol;
- candidate-controlled stderr/source fragments are not relayed into trusted logs.

### F-02 — Python audit-hook bypass

Implemented:
- the Python audit hook is no longer treated as a security boundary;
- the runtime candidate language is restricted by a positive AST allowlist;
- imports, attributes, generator expressions, frame access, dynamic execution and arbitrary builtin calls are rejected;
- process isolation and container resource limits provide additional containment.

Residual limitation: the restricted language reduces the candidate programming surface. It does not prove the host/container boundary is unbreakable.

### F-03 — AST validator bypass

Implemented:
- the Gemini candidate validator uses a strict allowlist rather than a denylist;
- static and runtime language policies are aligned;
- generator-frame, attribute and dynamic-call regression cases were added.

### F-04 — SQLite ledger and local checkpoint rewrite

Implemented:
- EvidenceLedger supports HMAC-SHA256 signed checkpoints;
- strict mode rejects missing signatures when AETHER_REQUIRE_SIGNED_CHECKPOINTS=1;
- signature verification requires the external AETHER_EVIDENCE_HMAC_KEY;
- research proposal ledgers and source proposal documents are attested by GitHub Actions;
- the proposal evidence ledger is run-scoped and is no longer restored from the cross-run cache.

Important limitation: the HMAC secret is not currently configured by this repository change. Local checkpoints remain unsigned unless the secret and strict-mode flag are supplied. CI-produced evidence is separately anchored by GitHub artifact attestations.

### F-05 — Cache poisoning

Implemented:
- only bounded proposal fingerprint history is cached;
- the evidence SQLite database is not cached or restored;
- cache keys are exact commit-SHA keys;
- broad restore-key prefixes were removed.

### F-06 — Mutable GitHub Actions references

Implemented:
- external GitHub Actions references were pinned to immutable 40-character commit SHAs in the modified workflows.

### F-07 — Candidate-controlled diagnostics

Implemented:
- worker failure diagnostics are fixed trusted strings;
- raw candidate source fragments and exception text are not propagated into the trusted worker error channel.

### F-08 — Automated release write scope

Implemented:
- release verification is a separate read-only job;
- Ruff, mypy and pytest must pass before publication;
- contents:write is scoped to the release job.

### F-09 — Docker repository key trust

Implemented:
- Docker repository key is checked against the pinned fingerprint before the key is installed and trusted.

### F-10 — Proposal review identity and provenance

Implemented:
- proposal review is performed by an independent AI model, not a human;
- the review model cascade excludes the proposal-generation model;
- review output must have exact schema, confidence >= 0.80 and no risk flags to approve;
- reviewer identity is recorded as ai-model:<model>;
- review references are SHA-256 digests of the report;
- the review report is attested by the review workflow;
- the review workflow automatically starts after a successful research workflow;
- source proposal and ledger attestations are verified before review;
- the workflow passes all configured Gemini key slots for bounded provider failover.

Limitation: reviewer and generator may use the same provider, although they use different models. This is model-level separation, not provider-level independence.

### F-11 — Holdout boundary coverage

Implemented:
- deterministic differential holdouts now include values adjacent to numeric literals extracted from the frozen parent source;
- common integer, float, string, list, tuple and dictionary edge values are included.

Limitation: these remain differential regression oracles, not a durable secret benchmark corpus or an independent correctness oracle.

### F-12 — Runtime attestation echoes configuration

Implemented:
- worker attestation records observed Docker security options;
- rootless and seccomp presence are checked from the daemon;
- the configured worker image is inspected and its observed immutable image identity is verified;
- the attestation explicitly marks configured resource limits as requested, not runtime-verified;
- the dedicated runtime probe separately checks actual cgroup v2 limits.

### F-13 — Mutable Docker base image

Implemented:
- sandbox/Dockerfile and the rootless integration workflow use the same immutable Python base-image digest;
- the workflow verifies the pulled repository digest before building.

## 3. CI and runtime evidence

The following runs completed successfully on code revision b9a33433b4341449bf3021034de253f6f05f87e2:

| Validation | Run ID | Result | Artifact |
|---|---:|---|---|
| CI: English check, expanded automated policy gate, Ruff, mypy, pytest, signed policy evidence | 49168700944 | SUCCESS | 16699285567 |
| Rootless Docker runtime integration, cgroup v2 probe, real worker tests, signed provenance | 49168700969 | IN PROGRESS at last check | pending |
| Stage A development evolution matrix and signed evidence | 49168701093 | SUCCESS | 16699415901 |

Artifact SHA-256:
- CI policy artifact SHA-256: 5401cf6478968fab4d5fada46d31e31b7757d79154e1584dd70950e935b3923c.
- Stage A artifact SHA-256: fc3351d6bbd88736dcb8b8b762806bb8109e7e17cf09cbeb4535d04fd5c37c41.
- Rootless worker integration tests passed; signed provenance generation/verification was still running at the last check.

The general CI job skips rootless-only tests when no rootless image is configured. The dedicated Rootless Docker Cloud Integration workflow ran those tests against the real rootless worker and completed successfully.

The current HEAD includes later documentation and audit-task updates after the tested code revision. Re-run CI on the final HEAD before treating every repository file as verified. The latest dedicated rootless run is still in progress.

### Independent AI proposal-review evidence

- Source research run: 49168645618 (SUCCESS; proposal and source-ledger attestations verified).
- AI review run: 49168705806 (SUCCESS).
- Reviewer model: gemini-3.5-flash-lite; generator model: gemini-3.1-flash-lite.
- Four proposals reviewed; one approved for bounded experiment planning and three rejected. Approval does not authorize candidate-code execution.
- Review report SHA-256: 76fc889721a940ff2006bf7628f056668318578a7447c703fcc89a3ca3bcd5eb.
- Artifact ID: 16699505036; artifact SHA-256: 9d5be98cf86b04af93aa3c65ae27eadfaf976e43ab9035eec50b210d8df8c6e2.
- Both the post-review SQLite ledger and the review report were signed and verified through GitHub artifact attestations.
- This is a model-level proposal review, not a security audit or authorization to execute candidate code.

## 4. Outstanding security risks

These items are not represented as fixed:

1. Candidate and evaluator still share the same Docker daemon and host kernel, despite separate containers and UIDs.
2. No independently validated disposable micro-VM boundary or adversarial host-kernel escape suite has been completed.
3. Hosted runner does not expose cgroup v2 io.max; read-only root and bounded tmpfs remain compensating controls.
4. Physical host power-loss, daemon-restart and clean-machine recovery drills remain outstanding.
5. No durable external secret benchmark corpus exists. Differential holdouts remain regression oracles only.
6. HMAC-signed local checkpoints are available but not enabled by repository secret configuration; unsigned local checkpoints are not independent trust anchors.
7. The first automatic AI proposal review attempt failed with HTTP 429 when only one reviewer key was passed. After adding all configured Gemini key slots, review run 49167948191 succeeded. It reviewed four proposals with gemini-3.5-flash-lite, distinct from the generator gemini-3.1-flash-lite. All four were rejected because the model reported risk flags; no candidate code was executed and no experiment was authorized.
8. The new AI review model uses the same provider as the generator by default. Provider-level independence has not been established.
9. The remediation has not yet received a fresh adversarial review from a different AI model.
10. Direct-main development remains enabled by project policy; no branch-protection or mandatory cross-model status gate has been established.


## 5. Automated independent AI security audit

Implemented:
- The audit workflow triggers after a successful Rootless Docker Cloud Integration run on main.
- It resolves a successful CI run for the same source commit.
- It downloads and verifies the signed rootless runtime manifest and CI security-policy report.
- It checks the runtime evidence file digests, worker image identity, observed rootless/seccomp options and CI policy results before sending evidence to a model.
- A primary Gemini 3.5 Flash Lite model reviews source groups and runtime/CI evidence.
- A second, different Gemini 3.1 Flash Lite model critiques the primary findings and decision.
- Both model identities, source hashes, evidence hashes, findings and critique are recorded.
- The report and machine-readable evidence are attested and verified.
- The workflow is read-only: it cannot modify source, execute candidate code or authorize Stage B.

Limitations:
- The two audit models use the same Google Gemini provider; provider-level independence is not established.
- This is source-level review plus supplied CI/runtime evidence. It does not independently reproduce every PoC from the original audit archive.
- The audit report is a first-pass model assessment. A further model from a different provider should critique the resulting report.
- The first run of this workflow is pending completion of matching CI and rootless runtime evidence for the exact audited commit.



## 6. Deterministic Stage B launch gate

Implemented in scripts/evaluate_stage_b_gate.py and integrated into the independent AI security audit workflow.

The gate binds audit, CI and runtime evidence to one exact commit and worker image. It requires:
- a completed primary AI audit and distinct second-model critique;
- no unresolved Critical or High findings;
- no unresolved Medium findings without an automated compensating control;
- 21 required adversarial containment test IDs;
- six recovery drills, including daemon restart, clean-machine restore, power loss and corruption;
- a durable, externally attested secret correctness benchmark;
- an evaluator boundary that does not share the candidate's host kernel.

The gate emits a signed GO/NO-GO artifact with blockers and input digests. It does not require human approval. It currently returns NO-GO because the full adversarial suite, recovery evidence, secret benchmark and independent evaluator boundary are not yet available. This is the intended fail-closed state.


## 7. Current decision

**Stage B: NO-GO.**

The first implementation and regression layer is in place, and CI, Stage A and real rootless integration passed on the stated code revision. This is not sufficient to authorize autonomous execution or promotion of arbitrary candidate code.

Stage B can be reconsidered only after:
- current-HEAD CI and runtime evidence are successful;
- the automatic independent AI proposal-review workflow completes successfully;
- the original audit PoCs are re-run against the new commit;
- outstanding adversarial and recovery tests are completed;
- a second, different AI model audits the exact new commit and challenges the findings.

No human reviewer, human signature, external human specialist or per-run owner authorization is required. Runtime authority remains bounded by the pre-authorized, versioned policy envelope.
