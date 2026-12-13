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

The following runs completed successfully on code revision 0b430c5192a3b84798a6ac6006a8607bd52db370:

| Validation | Run ID | Result | Artifact |
|---|---:|---|---|
| CI: English check, automated policy gate, Ruff, mypy, pytest, signed policy evidence | 49167498295 | SUCCESS | 16697624397 |
| Rootless Docker runtime integration, cgroup v2 probe, real worker tests, signed provenance | 49167498261 | SUCCESS | 16697878314 |
| Stage A development evolution matrix and signed evidence | 49167498189 | SUCCESS | 16698463231 |

Artifact SHA-256:
- CI policy evidence: cc2d2285c61d0bc652026f5dbfa5cd4362dcd879c0588b3a0bcc2c33738187ef
- Rootless runtime evidence: 9ff6412860b23564e78d4d3e70452872afa8ba34f88e48721b0a3c96f0ddac0b
- Stage A evidence: 1806c6e9978940a23e2066374fea0940cb419a53b44b3764ebdc35bf85714968

The general CI job skips rootless-only tests when no rootless image is configured. The dedicated Rootless Docker Cloud Integration workflow ran those tests against the real rootless worker and completed successfully.

The latest documentation/workflow-only updates are later than the tested code revision. Re-run CI on the current HEAD before treating the current HEAD as fully verified.

### Independent AI proposal-review evidence

- Source research run: 49167878864.
- AI review run: 49167948191 (SUCCESS).
- Reviewer model: gemini-3.5-flash-lite; generator model: gemini-3.1-flash-lite.
- Four proposals reviewed; four rejected under the fail-closed rule because each had one or more risk flags.
- Report SHA-256: 6da96bb9caba90d35bde52443fff1dee7e9827e6c7ed35a42cd08c6e8fc4ba64.
- Artifact ID: 16699115202; artifact SHA-256: 5dd7cfdff83346a95a78c02e8a955ad87b0b185788b38b28f757d77bbdf3c9a3.
- Source proposal and ledger attestations were verified before review; the resulting review report attestation was generated and verified.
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

## 5. Current decision

**Stage B: NO-GO.**

The first implementation and regression layer is in place, and CI, Stage A and real rootless integration passed on the stated code revision. This is not sufficient to authorize autonomous execution or promotion of arbitrary candidate code.

Stage B can be reconsidered only after:
- current-HEAD CI and runtime evidence are successful;
- the automatic independent AI proposal-review workflow completes successfully;
- the original audit PoCs are re-run against the new commit;
- outstanding adversarial and recovery tests are completed;
- a second, different AI model audits the exact new commit and challenges the findings.

No human reviewer, human signature or external human specialist is required by this process.
