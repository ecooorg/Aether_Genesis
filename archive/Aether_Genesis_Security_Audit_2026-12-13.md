# Aether Genesis — Independent Security Audit of the P0 Threat Model and Trust Boundaries

| Field | Value |
|---|---|
| Target | `ecooorg/Aether_Genesis`, branch `main` |
| Commit reviewed | `d79fdf83e0a5029bd81c0443c36d2d7715e8fc3a` (`chore(release): v0.1.5`, 2026-12-13T10:44:24Z) |
| Plan item | `docs/PRE_EVOLUTION_PLAN.md` → P0 → last item: *"Obtain independent security review of the threat model and trust boundaries."* |
| Review date | 2026-12-13 (Europe/Zurich) |
| Reviewer | Claude (Anthropic AI assistant), fresh context, read-only access to the repository |
| Type | Static design and code review, plus small proof-of-concept runs on verbatim copies of two worker harnesses |
| Repository changes made | None |

---

## 1. Executive summary

**Overall assessment.** The P0 documentation is unusually honest for a project at this stage. It correctly says that the local runner is not a sandbox, that the Docker adapter is unproven, that launch is blocked, and that checkpoints are not signed. The *defaults* are fail-closed. However, **defined is not enforced**. Several controls that the threat model lists as mandatory exist only as prose or as unit-tested string construction. Several invariants that `AGENTS.md` declares non-negotiable are not enforced by the trusted comparator itself.

**Findings: 23 total — 4 High, 10 Medium, 9 Low.** Two issues are reproduced by proof of concept (AG-01, AG-16). The rest are from code and document reading and are labelled with a confidence level.

**The four High findings**

| ID | Summary |
|---|---|
| AG-01 | The Python audit-hook denylist (used by the local runner and copied into the Docker harness) allows destructive operations outside the workspace — `os.remove`, `os.rename`, `os.truncate` — and a write-bypass via `os.open` flags under `sys.prefix`. **Reproduced.** |
| AG-02 | Isolation posture is not verified at runtime. The "worker attestation" echoes configuration; it is not observed evidence. Rootless cgroup-v2 delegation (needed for memory/CPU/PID limits) is never checked. |
| AG-03 | Governance is advisory. `main` is unprotected, agents push directly to it, there is no `CODEOWNERS` or ruleset, the release workflow runs repository code with a write token, and "explicit human authorization" is not cryptographically bound to a run manifest. |
| AG-04 | The trusted comparator does not enforce its own invariants. The baseline is not bound to the parent. The evaluation report is not bound to the request or candidate digest. The runner is typed `Any`. The suite content digest is not pinned. The statistical promotion gates have no call site in the decision path. |

**Recommendation on the P0 checkbox.** This report is an *AI-assisted, static, independent-context* review. It is not a substitute for a review by an independent human security professional or organization. In addition, the implementation history suggests AI-agent-driven development, so independence from the implementing model lineage cannot be assumed. **I recommend leaving the P0 item unchecked.** Record this report as a *preliminary review* and close the item after a human reviewer has examined AG-01 to AG-06 and the threat-model gaps in section 5. See section 8.

**Launch posture.** I agree with the repository's own conclusion: no untrusted candidate execution should start. Even for the lowest-risk first-run envelope (deterministic ±1 integer-literal mutations of a frozen parent), AG-02, AG-04, AG-07, AG-08 and AG-10 should be closed first.

---

## 2. Scope, method and limitations

### 2.1 What was reviewed

Read in full at the commit above:

- Instructions and plans: `AGENTS.md`, `docs/PRE_EVOLUTION_PLAN.md`, `docs/ROADMAP.md`
- Security documents: `docs/THREAT_MODEL.md`, `docs/SAFETY_AND_GOVERNANCE.md`, `docs/ARCHITECTURE.md`, `docs/EVIDENCE_AND_EVALUATION.md`, `docs/decisions/0002-rootless-worker.md`
- Worker image: `sandbox/Dockerfile`, `sandbox/README.md`
- Source: `sandbox.py`, `evolution.py`, `evidence.py`, `artifacts.py`, `evaluation.py`, `generation.py`, `mutations.py`, `patches.py`, `manifests.py`, `benchmark.py`, `contracts.py`, `config.py`, `research.py`, `observation.py`, `fixtures.py`
- Tooling and CI: `scripts/release_version.py`, `.github/workflows/ci.yml`, `.github/workflows/version-cycle.yml`, `.gitignore`, `pyproject.toml`, `README.md`
- Tests: `tests/test_sandbox.py`
- Repository metadata: the recent commit log (15 commits) and the branch list

### 2.2 What was not reviewed or not possible

- Not read (listing only): `capability.py`, `goals.py`, `scheduler.py`, `experiments.py`, `scripts/check_english_artifacts.py`, `docs/OFFLINE_RESEARCH_LOOP.md`, `docs/PROJECT_PROFILE.md`, `docs/RELEASE_PROCESS.md`, `docs/REUSE_MAP.md`, `docs/decisions/0001-*.md`, `archive/`, and all tests except `test_sandbox.py`. Statements such as "no test found" are therefore *not exhaustive* (code search also returned incomplete results).
- GitHub repository settings (branch protection, rulesets, secret scanning, Actions policies, collaborator permissions, visibility) are not visible to me. I only saw that branch `main` reports `protected: false`.
- No real rootless Docker daemon was available. All Docker-related findings are from code reading, and their confidence is stated.
- PoC runs used Python 3.13.18; the project targets 3.12+. The audit-event semantics involved are the same, but this is a stated caveat.
- No dependency or CVE scan was performed (the project has zero runtime dependencies; dev tools are unpinned, see AG-13).
- No penetration test of a live system, no fuzzing, no formal verification.

### 2.3 Severity and confidence

| Severity | Meaning |
|---|---|
| High | Breaks a stated mandatory invariant or a gate the project relies on to claim safety; or enables a bypass that is cheap and verified. |
| Medium | Weakens a control, leaves an invariant unenforced, or creates an availability or evidence-integrity risk that must be fixed before launch. |
| Low | Hardening, hygiene or latent issues. |

Confidence: **Verified** (reproduced), **High** (clear from code or documentation), **Medium** (depends on environment behaviour I could not run).

---

## 3. System model used for the review

### 3.1 Trust zones: documented vs. implemented

| Zone (THREAT_MODEL.md) | Documented responsibility | What the code does today |
|---|---|---|
| 1. Control plane | Validates, selects workers, budgets, owns credentials, controls archive writes | `EvolutionEngine`, `PopulationArchive`, `EvidenceLedger`, Docker CLI access — one Python process, one OS user |
| 2. Candidate worker | Executes one candidate in a disposable environment; assume full compromise | `DockerRootlessRunner` container (or the local runner on the host) |
| 3. Evaluator | Owns protected data; separate process/image | **In the coordinator process.** `DockerRootlessRunner.evaluate()` launches the worker and judges its output. ADR 0002 says so explicitly: *"The evaluator remains in the trusted coordinator."* |
| 4. Evidence plane | Immutable artifacts, provenance, event chain | SQLite file and artifact directory on the coordinator's filesystem |
| 5. Release plane | Versioning only | GitHub Actions `version-cycle.yml` with `contents: write` |

`ARCHITECTURE.md` uses **three** zones (control, research, evidence); `THREAT_MODEL.md` uses **five**. The documents should reconcile these. See AG-06 and AG-14.

### 3.2 Data flows and the validations at each crossing

```
 [Generator]  --proposal(bytes, ids, digests)-->  [Control plane]            (F1)
 [Control plane] --stdin JSON{source_b64, ALL case inputs, seed}--> [Worker] (F2)
 [Worker] --stdout+stderr (merged), exit code-->  [Control plane]            (F3)
 [Control plane] --events, artifacts-->           [Ledger / ArtifactStore]   (F4)
 [Control plane] --failures, metrics-->           [SelfObservation -> goals] (F5)
 [Owner / agents] --git push to main-->           [CI / version-cycle]       (F6)
 [Image registry] --digest-pinned image-->        [Local Docker store]       (F7)
```

| Flow | Validation present | Principal gap |
|---|---|---|
| F1 | Digest/size/duplicate/parent checks (`validate_batch`) | Identity fields are self-asserted (AG-17) |
| F2 | Finite JSON, size cap | Protected-suite *inputs* are sent to the worker (AG-05) |
| F3 | Marker line + count + JSON parse + size cap (post hoc) | Unauthenticated envelope (AG-16); cap enforced after the fact (AG-07) |
| F4 | Hash chain; digest-verified reads | Unanchored (AG-11) |
| F5 | None specific to protected data | Per-case held-out failure IDs leak (AG-05) |
| F6 | CI on push; version workflow | No branch protection or required review (AG-03, AG-13) |
| F7 | `--pull=never`, digest-shaped reference | Build and registry trust not verified (AG-15) |

---

## 4. Positive observations

These matter because several are non-trivial and should be preserved through refactoring.

1. **Fail-closed defaults.** Execution disabled, `sandbox_backend="disabled"`, network flag cannot be enabled while execution is disabled (`Settings.__post_init__`).
2. **Image handling.** Regex-enforced `@sha256:` reference, `--pull=never`, and no registry credentials in the worker.
3. **Docker launch policy.** `--network=none`, `--read-only`, `--cap-drop=ALL`, `no-new-privileges`, non-root UID, noexec/nosuid/nodev tmpfs, PID/memory/swap limits, `--ipc=private`, no volume or env-file flags, and a minimal environment (one `--env`).
4. **Result semantics.** Missing, malformed, timed-out and incomplete outcomes are never "passed"; the research loop maps `timed_out` and `inconclusive` to non-denominator outcomes.
5. **Atomic write-once patterns.** Temp file + `fsync` + `os.link` (no overwrite) for checkpoints, manifests and artifacts; digest-verified reads.
6. **Ledger discipline.** Immediate transactions, hash chain, schema-version refusal for newer databases, optimistic head check available, integrity verified before and after each trial and batch.
7. **Patch contract design.** Normalized-path validation, explicit allowlist **and** a protected denylist that callers can extend but not shrink.
8. **Honest documentation.** Every document states that the local runner is not a boundary and that checkboxes are not certification. `AGENTS.md` forbids claiming unobserved checks.
9. **Minimal supply chain.** Zero runtime dependencies; CI token is `contents: read`.

---

## 5. Review of the P0 deliverables (the actual review target)

### 5.1 Verdict per P0 item

| P0 item | Verdict | Comment |
|---|---|---|
| Document arbitrary code execution, resource exhaustion, process abuse, network exfiltration, filesystem reads, evaluator tampering, artifact forgery | **Partial** | The *candidate-code* adversary is well covered. Other adversaries are absent (see 5.2). |
| Classify candidate inputs, fixtures, protected suites, evaluator, secrets, host files, evidence store, baseline, release credentials | **Partial** | The table is good but lacks owner/custodian, storage location, who may read, and several assets (see 5.3). |
| Define control-plane, worker, evaluator, evidence, release zones | **Defined, not enforced; inconsistent** | Five zones in `THREAT_MODEL.md` vs three in `ARCHITECTURE.md`; evaluator zone contradicts ADR 0002 (AG-06). |
| Define no-network / no-secrets / no-production-write / no-self-granted-permissions non-goals | **Partial** | Non-goals are spread across `ARCHITECTURE.md §11`, `SAFETY_AND_GOVERNANCE.md` and `AGENTS.md`. `THREAT_MODEL.md` has no non-goals section. |
| Define immediate stop conditions and evidence preservation procedure | **Stop conditions: defined. Procedure: thin.** | There are two sentences of preservation guidance and no detector, authority, chain of custody or tooling (AG-08, AG-09, AG-10). |
| ADR 0002 rootless Docker, micro-VM alternative | **Present, decision deferred** | The ADR leaves the micro-VM decision to "where the threat model demands" and the threat model never states that demand. A decision rule is proposed in 5.5. |
| Independent security review | **Open** | This report is preliminary only (section 8). |

### 5.2 Missing or under-specified adversaries

The model assumes one adversary: hostile candidate code. The following are credible for this project and should be added, each with capabilities, goals and entry points:

| ID | Adversary | Why it matters here |
|---|---|---|
| A1 | Hostile candidate code (covered) | Primary. |
| A2 | Malicious or compromised **generator** (model output, prompt injection through observation text, poisoned context) | The loop feeds ledger-derived text back into hypothesis/goal generation (F5). A generator is a trust-boundary crossing in its own right. |
| A3 | **AI coding agent with repository write access** (hijacked by prompt injection, error, or compromised token) | `AGENTS.md` instructs agents to commit directly to `main` and to continue "without asking". Agents can edit evaluator code, policy, workflows, `VERSION_CYCLE` and `AGENTS.md` itself (see AG-03). |
| A4 | Supply chain: base image, registry, PyPI dev tools, GitHub Actions | The `contents: write` job executes repository code (AG-13, AG-15). |
| A5 | Insider or compromised coordinator host/user | The coordinator can reach the rootless Docker daemon; it holds the ledger and artifacts. |
| A6 | Co-resident process or user on the target host | Local runner, shared kernel, shared filesystem permissions. |
| A7 | Operator error (enabling the local runner, wrong image reference, reusing a checkpoint path) | Cheapest realistic failure. |

Missing attack classes for A1: kernel and runtime CVEs and escape chains (acknowledged only as a residual-risk sentence), covert and side channels through result values, timing and resource use, `/proc` and `/sys` information leakage, native-extension loading under a shared kernel, and DoS on the coordinator via output volume (AG-07).

### 5.3 Asset inventory gaps

Add: the Docker daemon socket / daemon user (whoever controls it controls arbitrary containers); registry push credentials (mentioned in `sandbox/README.md`, absent from the table); the SelfObservation store and goal/hypothesis state (poisoning target); `AGENTS.md` and `docs/*` as agent-instruction inputs (tampering = agent hijack); `VERSION_CYCLE` (triggers a write-capable workflow); the CI token; future checkpoint-signing keys; the worker image build pipeline; and the run-approval record. Add owner, storage location, permitted readers and writers, and retention for every asset.

### 5.4 Document inconsistencies to resolve

1. **Evaluator placement** — `THREAT_MODEL.md` (separate process/image) vs ADR 0002 and code (in the coordinator).
2. **"Mandatory controls"** — lists private PID/IPC/user/mount/network namespaces, OS-enforced disk limits and kill switches for *worker creation, candidate execution and archive writes*. The adapter requests only IPC and cgroup namespaces explicitly (PID, mount, network and user namespaces rely on Docker defaults), and nothing verifies them. There are two static boolean flags, not three kill switches, and no runtime kill (AG-10).
3. **"Protected suites … never mounted or serialized to candidate"** — impossible as stated, since the candidate must receive inputs in order to compute outputs (AG-05).
4. **"No candidate permissions to write Git refs/releases"** — currently achieved only by not handing credentials to the worker; there is no infrastructure control (planned in P5, unchecked).
5. **Zone count** — three vs five (above).
6. **`PRE_EVOLUTION_PLAN.md`** says checkpoints are "local evidence checkpoints", while `ROADMAP.md` marks "Local evidence checkpoint export with tamper refusal" complete. No function *verifies the ledger against* a checkpoint (AG-11).

### 5.5 Proposed decision rule for the isolation boundary (closes the ADR 0002 ambiguity)

| Generator class | Candidate hostility | Minimum isolation |
|---|---|---|
| Deterministic, bounded mutation of a *frozen trusted* parent (e.g. `DeterministicPythonMutator`, ±1 integer literals, compile-checked) | Very low. Candidates are one-token edits of reviewed code. | Rootless Docker **with the verification in AG-02 closed** and adversarial tests passing. |
| Path-allowlisted multi-file patches written by a model | Medium. Arbitrary logic inside allowed files. | Rootless Docker is a floor, not a ceiling; add gVisor or a micro-VM before running more than the first batch. |
| Model-generated whole programs, native-extension access, or any generator with web access | High | Disposable micro-VM (Firecracker, Kata or equivalent) with no shared kernel. No exceptions. |

The first-run envelope in `PRE_EVOLUTION_PLAN.md` (one frozen parent, at most three children) fits the first row **only if** the generator is the deterministic mutator. Switching the generator should *automatically* re-trigger the isolation decision.

---

## 6. Findings

### 6.0 Summary table

| ID | Sev. | Conf. | Title |
|---|---|---|---|
| AG-01 | High | Verified | Audit-hook denylist permits destructive FS operations and `os.open`-flag write bypass |
| AG-02 | High | Medium | Isolation posture and limits are not verified at runtime; attestation is a config echo |
| AG-03 | High | High | Governance controls are advisory (unprotected `main`, agent direct push, no CODEOWNERS, write-token workflow, unbound human approval) |
| AG-04 | High | High | The trusted comparator does not enforce its own invariants |
| AG-05 | Med | High | Protected-suite confidentiality model is inconsistent; per-case failures leak held-out results |
| AG-06 | Med | High | Trust zones are collapsed in the implementation; documents contradict each other |
| AG-07 | Med | High | Output cap is enforced after the fact (Docker path); coordinator disk and daemon logs can be flooded |
| AG-08 | Med | High | Kill and cleanup are not verified; possible hang; stop condition undetectable |
| AG-09 | Med | High | Evidence-preservation procedure contradicts immediate container removal |
| AG-10 | Med | High | Stop conditions and kill switches are not operational |
| AG-11 | Med | High | Ledger integrity is unanchored; checkpoints are never verified against |
| AG-12 | Med | High | Candidate patch contract: protected-path set is incomplete (latent High) |
| AG-13 | Med | High | CI/CD supply chain and workflow hardening gaps |
| AG-14 | Med | High | Threat-model document gaps (methodology, adversaries, flows, approval, risk tiering) |
| AG-15 | Low | High | Worker image: broad base, no build-time digest enforcement, no scan/SBOM/signature |
| AG-16 | Low | Verified | Unauthenticated result envelope; output parsing merges stdout and stderr |
| AG-17 | Low | High | Provenance fields are self-asserted; proposals unbounded in string fields; `compile()` on untrusted text in the control plane |
| AG-18 | Low | Medium | Docker invocation environment and flag hardening gaps (incl. `seccomp=default` to verify) |
| AG-19 | Low | High | `.gitignore` and secret-hygiene gaps |
| AG-20 | Low | High | Control-plane scalability / DoS: full-ledger scans per trial |
| AG-21 | Low | High | Concurrency: duplicate registration race; optimistic head check unused on trial/register |
| AG-22 | Low | High | `ArtifactStore.restore` destination is unconfined; hard-link portability; permissions unspecified |
| AG-23 | Low | High | Loose Python equality in case comparison (`True == 1`, `1 == 1.0`) |

---

### AG-01 — Audit-hook denylist permits destructive filesystem operations (High, Verified)

**Component:** `evolution.py::_HARNESS` (local runner) and `sandbox.py::_CONTAINER_HARNESS` (worker; same denylist).

**What the code does.** The hook denies events with these prefixes: `socket.`, `subprocess.`, `os.system`, `os.exec`, `os.fork`, `os.posix_spawn`, `os.kill`, `os.chdir`, `os.chroot`, `os.setuid`, `os.setgid`, `os.listdir`, `os.scandir`, `os.readlink`, `ctypes.dlopen`. The only path check is on the `open` event. Mutation APIs that raise their own audit events — `os.remove`, `os.rename`, `os.truncate`, `os.mkdir`, `os.rmdir`, `os.chmod`, `os.chown`, `os.utime`, `os.link`, `os.symlink` — are not denied. Further, for `os.open` the audit event carries `mode=None` and the flags in a third argument. The hook computes `writing` only from a `mode` *string*, so `os.open(path, O_WRONLY|O_CREAT)` is treated as a read.

**Proof of concept** (verbatim copy of the local harness; candidate run as a child process; Python 3.13.18; all files were in a throw-away directory and the one marker written under `sys.prefix` was removed afterwards):

| Test | Candidate action | Result |
|---|---|---|
| Control | `open(<outside file>).read()` | Denied (`PermissionError`), harness works as designed |
| A1 | `os.remove(<outside file>)` | **File deleted**, exit code 0 |
| A2 | `os.rename(<outside file>, … + ".moved")` | **File moved**, exit code 0 |
| A3 | `os.truncate(<outside file>, 0)` | **File emptied to 0 bytes**, exit code 0 |
| B1 | `os.open("<sys.prefix>/marker", O_WRONLY|O_CREAT)` then `os.write` | **File created with candidate content** |
| B2 (control) | builtin `open("<sys.prefix>/marker","w")` | Denied |

**Impact.**
- *Local runner:* a hostile candidate running as the coordinator's OS user can delete, rename or truncate any file that user can write — the ledger, artifacts, checkpoints, the working tree — and can write into `sys.prefix`. When `sys.prefix` is a user-writable virtual environment, that is a route to persistent code execution in the control plane's Python environment (for example a `.pth` file in `site-packages`). The documentation correctly says the local runner is not a boundary, but its test names and architecture text ("host-file read denial", "audit restrictions") can be read as stronger than the code delivers. No test for write/delete operations was found by code search (search results were incomplete).
- *Docker worker:* the read-only root filesystem and non-root user block these operations at the OS level (expected; not tested here), so the practical exposure is limited to `/tmp` (tmpfs). The hook still gives no assurance in that path and should not be described as a control.

**Recommendation.**
1. Treat the audit hook as *telemetry*, not as a control, in all documentation and tests.
2. Remove the local runner from any configuration that can touch a host holding the ledger, artifacts or credentials. Either delete it before the first run, or refuse to enable it when `Settings.environment == "research"` or whenever `AETHER_*`/credential environment variables exist. Run it only *inside* a container or VM.
3. If the hook stays, invert it to an allowlist: deny every `os.*`, `shutil.*` and `ctypes.*` event by default and permit only reads under the workspace and the interpreter prefix; handle `os.open` flags (`args[2]`) explicitly.
4. Add negative tests for each mutation API above, including `os.open` with write flags.

---

### AG-02 — Isolation posture is not verified at runtime (High, Confidence: Medium)

**Component:** `DockerRootlessRunner._rootless_daemon`, `attestation()`, `command()`.

**Evidence.**
- `_rootless_daemon` returns true if any `docker info` SecurityOptions entry contains the substring "rootless". It does not read `CgroupVersion`, `CgroupDriver`, `Warnings`, daemon or kernel versions.
- `attestation()` returns the *configured* limits, the constant strings "rootless"/"linux", and the policy version. It is a separate call from `run()`, so it describes neither the daemon that executed the container nor the effective container configuration.
- After `docker run`, nothing calls `docker inspect` to compare `HostConfig` (Memory, MemorySwap, PidsLimit, ReadonlyRootfs, NetworkMode, CapDrop, SecurityOpt, User, Tmpfs) with expectation.
- Rootless Docker needs cgroup v2 with controller delegation for `--memory`, `--cpus` and `--pids-limit` to take effect. From my knowledge of Docker's behaviour (not run here), when delegation is missing it prints a warning and discards the limit rather than failing. In that case the run would proceed with *no* memory, CPU or PID limit while the "attestation" still lists them.

**Impact.** The documented mandatory controls (PRE_EVOLUTION_PLAN P1: "verify resource enforcement") can be silently absent, and the evidence recorded for a run would claim otherwise.

**Recommendation.**
1. Use a two-phase launch: `docker create` → `docker inspect` → compare `HostConfig` and image ID/digest against the expected policy (fail closed on any difference or on any CLI warning on stderr) → `docker start -ai`.
2. Check `docker info` JSON for `CgroupVersion == "2"`, delegated controllers (`memory`, `pids`, `cpu`), `rootless` in SecurityOptions, and the daemon user (non-root). Hash the `docker version` and `docker info` JSON into the run manifest.
3. Make the attestation a *measured* record produced from the inspect output of the container that ran.
4. Add the target-host adversarial tests already listed in P1/P6 (memory, PID, CPU, fork-bomb, tmpfs and output-volume exhaustion) and keep their outputs as evidence.

---

### AG-03 — Governance controls are advisory (High, Confidence: High; repository settings not visible)

**Evidence.**
- The branch API reports `main` as `protected: false`; it is the only branch.
- `AGENTS.md`: *"Make authorized product changes directly on `main`; do not create branches or pull requests."*
- The 15 most recent commits come from one owner-account identity, many within seconds of one another, plus the release bot. Human and agent changes are indistinguishable in Git.
- `.github/` contains only two workflows: no `CODEOWNERS`, no `dependabot.yml`, no `SECURITY.md`.
- `version-cycle.yml` has `contents: write`, is triggered by any push touching `VERSION_CYCLE`, checks out `main` (not the triggering SHA) and executes `python scripts/release_version.py` — repository code — in the same job that later pushes with the default persisted checkout credentials.
- Human authorization of the first batch is described in prose only. Nothing in the code requires an approval artifact bound to a run manifest before candidate execution.

**Impact.** The security of the evaluator, policy, sandbox adapter and workflows rests on the discipline of whoever (human or agent) holds a push credential. A single prompt-injected or erroneous agent action can weaken a gate, edit `AGENTS.md` (which later agents treat as authoritative), publish a release, or alter the threat model. Since `AGENTS.md` itself instructs agents to keep going without asking, `AGENTS.md` and `docs/*` are in practice a *privileged input to autonomous actors* and should be protected accordingly. The "human-governed promotion" principle cannot be demonstrated from repository history.

**Recommendation** (designed to preserve agent velocity, as the owner prefers):
1. Add a repository **ruleset** that requires pull-request review by the owner *only* for security-critical paths — `src/aether_genesis/{sandbox,evaluation,evidence,config,manifests,patches,evolution,artifacts}.py`, `sandbox/**`, `.github/**`, `scripts/**`, `VERSION_CYCLE*`, `AGENTS.md`, `docs/THREAT_MODEL.md`, `docs/SAFETY_AND_GOVERNANCE.md`, `docs/decisions/**` — and keep direct pushes allowed elsewhere. Add `CODEOWNERS` for the same paths.
2. Give agents a distinct machine identity (separate GitHub App or user) from the owner so approvals are distinguishable; require signed commits and signed tags for protected paths.
3. Split the release workflow: run the version script with `persist-credentials: false` and no write token, then push in a separate step/job; check out the triggering SHA, not `main`.
4. Bind approval to evidence: require an owner-signed approval record over `RunManifest.manifest_sha256` (and the worker image digest) that the coordinator verifies *before* enabling execution.
5. Add `SECURITY.md`, enable secret scanning and push protection, and Dependabot for Actions.

---

### AG-04 — The trusted comparator does not enforce its own invariants (High, Confidence: High)

`AGENTS.md` states: *"Compare candidates with a pinned parent and baseline; … fail closed on … identity mismatches."* Reading `EvolutionEngine.trial` and `compare_candidate`:

1. **Baseline ↔ parent.** `trial(parent=…, baseline=…)` never checks `baseline.request.candidate_sha256 == parent.candidate_sha256` (or equality with a frozen baseline digest). Any report with matching suite/seed/budget/evaluator identity can serve as the baseline.
2. **Report ↔ request ↔ candidate.** `report = self.runner.evaluate(request, suite, source)` is not checked for `report.request == request` or `report.request.candidate_sha256 == sha256(source)`. The runner is typed `Any`, and the two shipped runners perform the check internally, but the *trusted* engine delegates the invariant to an untyped dependency. The ledger event records `report.request.candidate_sha256`, while registration uses `sha256(source)`; a mismatch would be recorded and silently archived.
3. **Suite identity.** Requests pin `task_set_id` and `task_set_version` strings only. `TaskSuite.digest` and `suite_digest_is_valid` exist but are not used on the evaluation path. Two different suites with the same id/version are indistinguishable.
4. **Evaluator identity.** Comparison checks that baseline and candidate share the evaluator id/version strings, not that they equal a pinned, expected evaluator. `RunManifest` records strings, not code digests.
5. **Metric ranges.** `EvaluationReport` accepts any finite metric; `accuracy` is range-checked only inside `aggregate_repeated_evaluations`. An out-of-range accuracy would pass `compare_candidate` and be registered as `quality`.
6. **Statistical gates are not wired in.** `EvaluationPolicy.minimum_samples`, `minimum_accuracy_lower_bound` and `repeated_rejection_reasons()` have no call site in `evolution.py`; `trial()` evaluates a single seed and applies only `rejection_reasons()` (metric floors). With `evaluation_policy=None` (the default) there are no floors at all, and with `minimum_quality_delta=0.0` a candidate that merely *ties* the baseline is accepted. The documentation says promotion policy "can require" these gates, which is accurate, but the first-run gate set implied by P3 is not what the code enforces.
7. **Manifest ↔ runner.** `RunManifest.worker_image` is free text validated for `@sha256:`. Nothing ties it to the runner instance that executed the trial.

**Impact.** A bug, a mis-wired caller, or a tampered input can compare against a weaker baseline, archive a candidate under another candidate's evaluation, or accept without repeated-seed evidence — all without tripping a fail-closed check, and with a clean-looking ledger.

**Recommendation.** In `trial()`: type the runner as a `Protocol` including `evaluator_id`, `evaluator_version` and a measured `attestation`; assert baseline↔parent, report↔request, request↔`sha256(source)`; pin `suite.digest` and the evaluator code/image digest in `EvaluationRequest` and `RunManifest`; validate metric ranges in `EvaluationReport`; and make the repeated-seed/lower-bound gate part of the *archive decision*, not an optional helper. Add tests that each mismatch raises.

---

### AG-05 — Protected-suite confidentiality model is inconsistent (Medium, High)

**Evidence.**
- `THREAT_MODEL.md`: protected suites are *"Evaluator-only; never mounted or serialized to candidate."*
- `DockerRootlessRunner.evaluate` and `CandidateRunner.evaluate_source` send `[case.input_value for case in suite.cases]` to the worker for **every** suite, protected or not. This is unavoidable: the candidate must receive inputs to produce outputs.
- `trial()` writes `candidate_failures` (strings such as `"<task_id>: candidate error or output mismatch"`) to the ledger, and `ResearchOrchestrator.ingest_evaluation` copies them into `SelfObservation` context, from which gap detection and goal/hypothesis generation operate.
- `TaskSuite.protected` is a boolean flag; nothing enforces where such a suite may live or who may read it.

**Impact.** Held-out *inputs* are visible to the worker during a run (no egress and no persistence limit this to run time). More importantly, **per-case held-out outcomes flow back into generation context**, which enables adaptive overfitting to the holdout over repeated rounds — exactly the "benchmark leakage" the threat model lists but gives no control for.

**Recommendation.** Reword the asset rule: *expected outputs and the suite definition never reach the worker; held-out inputs reach it only at run time in a no-egress worker.* Return only aggregate scores for protected suites to the generator and observation store; keep per-case results in an evaluator-only store; rotate or re-sample held-out items and cap the number of evaluations against any one holdout.

---

### AG-06 — Trust zones are collapsed in the implementation (Medium, High)

The coordinator process holds: Docker CLI access (equivalent to control of the rootless daemon user), the ledger write path, the artifact store, the expected values of every suite, and the comparison logic. The evaluator is a method on the worker adapter. `THREAT_MODEL.md` describes a separate evaluator process/image; ADR 0002 says the evaluator stays in the coordinator. The plan acknowledges the split as an open P2 item.

**Impact.** A single control-plane bug or injected string compromises all of zones 1, 3 and 4. Control-plane compromise equals compromise of the daemon user, and therefore of every container and image under it.

**Recommendation.** Until the split exists, remove the contradiction from the documents and label the evaluator zone *planned*. When splitting, give each zone its own OS user and filesystem permissions: coordinator (no direct access to protected data), evaluator (protected data, no ledger write), evidence writer (append-only service), daemon user (no access to any of these).

---

### AG-07 — Output cap is enforced after the fact on the Docker path (Medium, High)

`DockerRootlessRunner.run` redirects the Docker CLI's stdout to a `TemporaryFile` and applies `read(max_output_bytes + 1)` only after the process ends. A candidate printing continuously for the full wall-clock limit can write far more than `max_output_bytes` to the coordinator's disk. The local runner is bounded by `RLIMIT_FSIZE` on the child; the Docker client has no equivalent. In addition, an attached `docker run` still records output through the container's log driver, which by default is unbounded `json-file` unless the daemon is configured otherwise (Confidence: Medium on that point).

**Impact.** Coordinator disk exhaustion — which also threatens the ledger (partial writes; P5 "disk-full recovery" is untested).

**Recommendation.** Stream and count output in the coordinator, killing the container as soon as the cap is exceeded; add `--log-driver none` (or `--log-opt max-size/max-file`) to the launch contract; apply `RLIMIT_FSIZE` to the Docker client process; put coordinator state on a separate filesystem/quota from the worker I/O path; add an output-flood adversarial test.

---

### AG-08 — Kill and cleanup are not verified (Medium, High)

In the timeout branch, `docker kill` runs with a 4-second timeout and all `SubprocessError`s are swallowed. If it fails, `process.kill()` terminates only the Docker *CLI*, not the container. `process.communicate()` is then called with **no timeout** and can hang the coordinator. In `finally`, `docker rm -f` also ignores failure and return code. The code returns `timed_out` without confirming that the container no longer exists.

**Impact.** Possible orphan worker still running; possible coordinator hang. The threat model lists *"worker timeout that does not terminate the complete worker"* as a stop condition, but the code cannot detect it.

**Recommendation.** After kill/rm, confirm absence with `docker ps -a --filter name=…`/`docker inspect`; record the result as an evidence event; bound every `communicate()`; on any cleanup uncertainty raise a *lane-stop* signal (see AG-10) rather than returning a normal `timed_out`.

---

### AG-09 — Evidence-preservation procedure contradicts immediate removal (Medium, High)

`THREAT_MODEL.md` requires preserving *"worker metadata, bounded logs, candidate digest and artifacts"* after a stop condition. The runner starts containers with `--rm`, force-removes them in `finally`, and discards its temp output file on return. Only a short error string survives. After a suspected escape, the evidence that would explain it (container config as run, bounded output, timing, exit status, daemon events) is destroyed automatically.

**Recommendation.** Capture, before removal: `docker inspect` JSON, bounded stdout/stderr, exit code, start/stop times, daemon events for the container ID, and hashes of all of them; store them as artifacts referenced from a ledger event. On a stop condition, hold the worker (stopped, not removed) in quarantine instead of running `rm -f`. Write the preservation procedure as a short runbook (roles, order of operations, chain of custody, where evidence is copied, who may release the lane).

---

### AG-10 — Stop conditions and kill switches are not operational (Medium, High)

- The "kill switches" are constructor-time booleans (`candidate_execution_enabled`, `archive_writes_enabled`). There is no runtime kill (file/flag polled between runs), no distinct "worker creation" switch, and `trial_batch` never checks a stop flag between children.
- A failed batch records `evolution.batch.failed` and re-raises, but the engine keeps no "lane stopped" state; the next call proceeds. This contradicts *"Do not retry automatically until the cause is classified."*
- Of the eight stop conditions in `THREAT_MODEL.md`, only ledger-chain failure, malformed envelope and digest mismatch have code paths. Unexpected FS/network access, credential/evaluator exposure, cleanup failure, evaluator integrity failure and unexplained regression have no detector.

**Recommendation.** Add a ledger-persisted *lane state* (`running` / `stopped` + reason) that every `trial`/`trial_batch` checks first and that only an owner-authorized event can clear. Poll an out-of-band stop file between children. Map each stop condition to a named detector and a test.

---

### AG-11 — Ledger integrity is unanchored; checkpoints are never verified against (Medium, High)

- `checkpoint()` and `export_checkpoint()` produce an unkeyed hash and refuse overwrite, but **no method verifies the live ledger against a stored checkpoint**. Truncating the tail of the chain leaves a valid chain; `verify()` would pass, and nothing in the code compares against earlier checkpoints.
- Append-only is enforced by SQLite triggers. Anyone with write access to the file can drop the triggers, or use `INSERT OR REPLACE` (SQLite does not fire delete triggers for REPLACE unless recursive triggers are on). The documentation says "through the supported API", which is accurate, but this means integrity equals file permissions plus an external anchor, and the latter does not yet exist.
- No ledger identity is embedded in the genesis record, so events can be replayed between ledgers.
- No file-permission policy for the database, WAL/SHM files or checkpoints; no `PRAGMA integrity_check`.

**Recommendation.** Add `verify_against_checkpoint(path)` and call it in the same places `verify()` is called; sign checkpoints with a key held outside the coordinator and ship them to append-only external storage; embed a random ledger ID in the first event; set restrictive modes (`0600`/`0700`) on the data directory; run `PRAGMA integrity_check` during verification.

---

### AG-12 — Candidate patch contract: protected-path set is incomplete (Medium, latent High)

`PROTECTED_CANDIDATE_PATHS` is a fixed denylist; the real barrier is the caller-supplied allowlist plus the `src/aether_genesis/**.py` prefix check. The denylist omits files whose modification would defeat the gates: `evolution.py` (contains `compare_candidate`, `EvolutionEngine`, the local runner), `artifacts.py`, `patches.py` (the validator itself), `research.py`, `observation.py`, `capability.py`, `goals.py`, `scheduler.py` and, critically, `__init__.py` (which executes on import in the trusted control plane). Also:

- Comparison is case-sensitive and un-normalized; on case-insensitive filesystems `Config.py` aliases `config.py`.
- `parent_tree_sha256` is only format-checked; no function defines or computes a "tree digest".
- Patches carry post-image content only; there is no pre-image digest, so a patch cannot be tied to the exact parent file it was written against.
- The prefix check allows any `.py` path under `src/aether_genesis/`, including new files that could shadow or extend trusted modules.

This is **validation only** today (nothing applies patches), so the current exposure is latent; it becomes High the moment a patch applier exists.

**Recommendation.** Invert the model: make the allowlist the *only* writable set and keep it tiny; deny everything else by default, including new files; add case-fold and Unicode normalization (NFC) before comparison; define the tree-digest algorithm and verify it against the actual parent checkout; carry pre-image digests per file; apply patches only in a throw-away checkout that is never the trusted runtime.

---

### AG-13 — CI/CD supply-chain and workflow hardening (Medium, High)

- Actions are pinned by mutable tag (`actions/checkout@v4`, `actions/setup-python@v5`), including in the `contents: write` job.
- CI installs `pytest>=8.3`, `pytest-cov>=6.0`, `ruff>=0.9`, `mypy>=1.14` with no lock file or hashes; `hatchling>=1.26` is likewise unpinned at build time. CI has `contents: read` and no secrets, which limits the blast radius.
- Pushes made with the default `GITHUB_TOKEN` do not start further workflow runs, so the release commit that rewrites `pyproject.toml`, `__init__.py`, `CHANGELOG.md` and tags is never itself run through CI.
- The version job checks out `main` rather than the triggering commit and runs repository code in a job that later pushes with persisted credentials (see AG-03).
- No code scanning, secret scanning configuration, Dependabot or `SECURITY.md` in the repository.

**Recommendation.** Pin third-party Actions by full commit SHA and let Dependabot update them; generate a hashed lock file (`pip-compile --generate-hashes` or equivalent) for dev tooling; add a `workflow_run`/manual CI run for release commits or validate versions in the same job before tagging; split credentials from script execution; enable CodeQL and secret scanning.

---

### AG-14 — Threat-model document gaps (Medium, High)

Beyond sections 5.1–5.5: no stated methodology (for example STRIDE per trust boundary or attack trees); no likelihood/impact ratings; the residual-risk section lists limitations without owners or acceptance criteria; no description of the data flows (section 3.2 is a starting point); no human approval procedure; no version/review cadence for the document itself; and no statement of which findings the owner accepts. A suggested STRIDE-by-boundary starting table:

| Boundary | S | T | R | I | D | E |
|---|---|---|---|---|---|---|
| Generator → control plane | Fake generator identity (AG-17) | Poisoned proposal | Unsigned provenance | Prompt/context leakage | Oversized/slow proposals | Patch to protected path (AG-12) |
| Control plane → worker | — | Env/image swap (AG-15) | Config echo not measured (AG-02) | Protected inputs (AG-05) | Resource limits unenforced (AG-02) | Container escape / kernel CVE |
| Worker → control plane | Forged envelope (AG-16) | Result tampering | — | Covert channel via values | Output flood (AG-07), hang (AG-08) | Parser abuse |
| Control plane → evidence | Replay (AG-11) | Tail truncation (AG-11) | Unanchored (AG-11) | Ledger world-readable (AG-22) | Disk full (AG-07, AG-20) | Coordinator compromise (AG-06) |
| Repo/CI → release | Agent impersonation (AG-03) | Policy/workflow edit (AG-03) | Human vs agent history (AG-03) | Secrets in repo (AG-19) | — | Write-token job (AG-13) |

---

### AG-15 — Worker image (Low, High)

`sandbox/Dockerfile` accepts any `PYTHON_BASE_IMAGE` build argument and does not verify it is digest-pinned (documentation only). A `python:3.12-slim` base brings a shell, package manager and many unnecessary binaries into the worker. There is no image scan, SBOM, signature or provenance attestation, and the build/push pipeline (and its registry credential) is not part of the threat model.

**Recommendation.** Fail the build if the argument lacks `@sha256:`; use a minimal base with only the interpreter and stdlib that the harness needs; scan, generate an SBOM and sign the image (for example with cosign); verify the signature on the target host before pinning; add the build pipeline and registry credential to the asset inventory.

---

### AG-16 — Unauthenticated result envelope (Low, Verified)

The coordinator accepts the *last* line beginning with `__AETHER_RESULT__` in merged stdout+stderr. The candidate runs in the same Python process as the harness. **PoC:** a candidate that prints a forged envelope and then calls `os._exit(0)` produced exit code 0 and parsed results `[{"ok": true, "value": 999}]` under both the local and the container harness copies.

Because the coordinator compares only returned *values* with expected values held outside the worker, a forged envelope grants no more than simply returning those values. The practical risk is therefore low *today*. It would grow if the coordinator ever trusted additional worker-supplied fields (resource telemetry, error classification, per-case timing) or if the worker harness gains more privileged logic.

**Recommendation.** Treat every worker-supplied field as untrusted data; keep telemetry coordinator-measured (from `docker inspect`/cgroup stats); run the harness and candidate in separate processes with the result written to a channel the candidate cannot reach, if worker-side logic is ever relied upon.

---

### AG-17 — Self-asserted provenance and unbounded strings (Low, High)

- `validate_batch` checks that `configuration_sha256` *looks like* a digest; it cannot check it describes the generator that actually ran. Generator id/version are free strings.
- `generator_id`, `generator_version` and `mutation_id` have no length limits and flow into ledger events.
- `DeterministicPythonMutator` calls `compile()` on candidate text inside the control plane; this is fine for the trusted-parent mutator but becomes a risk (deep-nesting recursion, memory) when a model-backed generator feeds `compile()`/`ast`.

**Recommendation.** Have the control plane derive the configuration digest from the generator object it instantiated; cap string lengths; validate untrusted source inside the worker, not in the coordinator.

---

### AG-18 — Docker invocation hardening gaps (Low, Medium)

1. `docker` is found via `PATH`, and the daemon endpoint is whatever the ambient `DOCKER_HOST`/`DOCKER_CONTEXT`/`DOCKER_CONFIG` select. Pin an absolute path and the specific rootless socket (for example `unix:///run/user/<uid>/docker.sock`) and scrub other `DOCKER_*` variables. The rootless check and the run use the same environment, but a check-then-run window exists.
2. `--cpus 1.0` is hard-coded and not derived from configuration or attested.
3. `/dev/shm` defaults to a 64 MiB writable mount under `--read-only` and is not covered by the tmpfs size limit; add `--shm-size` or mask it.
4. Add `--log-driver none` (AG-07), `--no-healthcheck`, `--init` (PID 1 reaping), and consider `--security-opt apparmor=…`/a custom restrictive seccomp profile.
5. **To verify on the target host:** the launch contract uses `--security-opt=seccomp=default`. Docker's documentation describes the default profile as applied automatically and documents `unconfined` or a profile path for the option; I did not find `default` documented. In a no-daemon test the Docker CLI 29.10.1 accepted the value at argument-parsing time, so I cannot call it invalid, but I also cannot confirm the daemon treats it as the built-in profile. Confirm with `docker inspect` (`HostConfig.SecurityOpt`) and a denied-syscall test (for example a call the default profile blocks) on the real host, or drop the flag and rely on the default.

---

### AG-19 — `.gitignore` and secret hygiene (Low, High)

The ignore list covers `.env*`, `artifacts/`, `runs/` and `candidate_workspaces/`. It does not cover SQLite files (`*.db`, `*.sqlite*`, `*-wal`, `*-shm`), checkpoint/manifest output directories, key material (`*.pem`, `*.key`, `id_*`), or likely protected-suite locations (`protected/`, `holdout*/`). `AGENTS.md` correctly forbids committing such assets; the ignore file should back that up. No secrets were observed in the files I read. I did not run a full-history secret scan.

---

### AG-20 — Control-plane scalability and DoS (Low, High)

`verify()` reads and recomputes the entire ledger; `trial()` runs it twice, `trial_batch()` additionally before and after the batch, and `archive.records()` and `events()` load every event into memory on each call. Cost grows quadratically with ledger size and gives a hostile or merely prolific generator a way to slow the coordinator. Add incremental verification from the last verified checkpoint and a cached head, with a periodic full verify.

---

### AG-21 — Concurrency (Low, High)

`PopulationArchive.register` and `trial()` check for duplicates and then append without `expected_head_seq`, although the ledger supports the optimistic check. Two coordinators could register the same candidate or interleave batches. A single-writer assumption is implicit; enforce it (advisory lock or lease in the ledger) and use `expected_head_seq` on lifecycle and registration events.

---

### AG-22 — `ArtifactStore.restore` and file permissions (Low, High)

`restore(digest, destination, overwrite=True)` replaces *any* caller-supplied path; "trusted recovery workspace" is a convention, not a check. Artifact and ledger directories are created with default umask permissions. Publication relies on hard links (`os.link`), which fail on some network or non-POSIX filesystems (fail-closed, but undocumented). Confine `restore` to a configured recovery root, set explicit modes, and document the filesystem requirements.

---

### AG-23 — Loose equality in case comparison (Low, High)

Both runners count a case as passed if `result.get("value") == case.expected_value` after JSON parsing. In Python, `True == 1`, `False == 0` and `1 == 1.0`, so a candidate returning `true` or `1.0` can satisfy an expected `1`. For fixtures this is harmless; for held-out suites with typed expectations it weakens the evaluator. Compare with type-aware canonical JSON (or compare `json.dumps` canonical forms) and add tests.

---

## 7. Remediation plan

### 7.1 Before any further P1 host work (fast, mostly code/config)

1. AG-01: stop describing the audit hook as a control; gate or remove the local runner; add negative tests.
2. AG-04: add the baseline↔parent, report↔request↔candidate, metric-range and suite-digest checks, with tests.
3. AG-02: implement `create → inspect → compare → start` and measured attestation.
4. AG-03: ruleset + `CODEOWNERS` for security-critical paths; separate agent identity; split release workflow.
5. AG-10: persisted lane state and out-of-band stop file.

### 7.2 Before the first isolated batch

6. AG-07, AG-08, AG-09: streamed output cap, verified kill/cleanup, evidence capture and quarantine.
7. AG-05: aggregate-only feedback for protected suites; reword the asset rule.
8. AG-11: signed external checkpoints and `verify_against_checkpoint`.
9. AG-06: split evaluator and coordinator, or remove the claim; AG-14: complete the threat model (adversaries A2–A7, flows, STRIDE, decision rule from 5.5).
10. AG-13, AG-15: pin Actions and tools; minimal signed worker image.
11. Run the P1/P6 target-host adversarial suite and attach the outputs to the run manifest.

### 7.3 Later hardening

AG-12 (before any patch applier), AG-16 to AG-23.

### 7.4 What a human independent reviewer should focus on

AG-01 to AG-06, section 5.2 (adversaries A2/A3 in particular), the target-host adversarial results, and the effective repository ruleset and access list, which this review could not see.

---

## 8. Status recommendation for the P0 item

| Question | Answer |
|---|---|
| Is the P0 *documentation* complete? | Yes for presence, partial for depth (section 5.1). |
| Can this report close "Obtain independent security review"? | **No.** It is a preliminary, AI-assisted, static review. It has not been performed by an independent human or third party, and it did not exercise a real isolated host. |
| Suggested wording for the plan | "Preliminary AI-assisted review completed 2026-12-13 (`<path to this report>`); human independent review pending; open High findings AG-01…AG-04." |
| Suggested next gate | Close AG-01…AG-04 and AG-10, then commission a human review of the updated model. |

Nothing in this report certifies the system as secure or authorizes candidate execution. The owner's explicit authorization requirement in `AGENTS.md` is unchanged.

---

## Appendix A — Proof-of-concept notes

- **Method.** The `_HARNESS` text (local runner) and `_CONTAINER_HARNESS` text (worker) were copied verbatim from the reviewed commit into scripts. Candidate sources were run as child processes with a scrubbed environment (`PATH` and `PYTHONIOENCODING` only) in a throw-away directory.
- **Environment.** Python 3.13.18, Linux, no container; the container-harness copy therefore ran *outside* a container and shows only harness logic, not the effect of a read-only root filesystem.
- **AG-01.** Tests A1/A2/A3 (remove, rename, truncate of files outside the workspace) succeeded with exit code 0. The `os.open`-flags write was confirmed against the interpreter's real `sys.prefix`; the control with builtin `open(..., "w")` was denied. The marker file written during the test was deleted immediately afterwards.
- **AG-16.** Forged envelope + `os._exit(0)` was parsed as a valid result under both harness copies.
- **Not reproduced.** Everything involving a Docker daemon (AG-02, AG-07 log behaviour, AG-08, AG-18 seccomp value) is from code and documentation reading and is marked with its confidence.

## Appendix B — Suggested negative tests to add

1. Local/worker harness: `os.remove`, `os.rename`, `os.truncate`, `os.mkdir`, `os.rmdir`, `os.chmod`, `os.link`, `os.symlink`, `os.open` with write flags → must be denied or ineffective.
2. Comparator: baseline report for a different candidate; report whose request digest differs from the source; suite with the same id/version but different cases; out-of-range accuracy; tie with default policy and single seed → must raise or reject.
3. Runner: forged envelope, output flood beyond the cap, container that ignores `docker kill`, `docker info` without cgroup v2 delegation, inspect mismatch → must fail closed and emit a stop event.
4. Ledger: tail truncation compared against an earlier checkpoint; ledger copied from another run → must be detected.
5. Patch contract: patches to `evolution.py`, `patches.py`, `__init__.py`, case-variants of protected names, new files under `src/aether_genesis/` → must be rejected.
6. Governance: coordinator refuses to enable execution without a valid owner-signed approval over the current `manifest_sha256`.
