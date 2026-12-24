# Aether Genesis — NEXT

## 1. Strategic alignment

## Current Owner decision — four-lane twin trial (2026-12-23)

The legacy `arena_target/` model is retired. Genesis and Reverse each process the same strategic packages against both `twin_genesis/` and `twin_revers/`, producing four independent executor/target lanes. Genesis twin-pair sync rebuilds its own snapshot and verifies/copies Reverse's pinned snapshot. Candidate generation remains proposal-only until sandbox execution, receiver apply/rollback and independent Lab post-check are integrated. Live source code remains protected.


- Consolidated cross-project task/status register: [AETHER_EXECUTION_REGISTER.json](https://github.com/ecooorg/Aether/blob/main/AETHER_EXECUTION_REGISTER.json). This is the single ecosystem-wide status view; this file remains the detailed local execution record.

- Cross-project milestone sequence: [AETHER_DEVELOPMENT_ROADMAP.md](https://github.com/ecooorg/Aether/blob/main/AETHER_DEVELOPMENT_ROADMAP.md).
- Ownership and traceability contract: [EXECUTION_ARCHITECTURE.md](https://github.com/ecooorg/Aether/blob/main/docs/EXECUTION_ARCHITECTURE.md).
- Project mission, independent architecture, authority and safety boundaries: this repository's `AGENTS.md`.
- Genesis and Reverse pursue the same self-improvement objective through independent mechanisms and different architectural foundations. Do not merge, standardize or inherit the competing mechanism.
- This file is Genesis's only local execution queue. `docs/EXPERIMENT_QUEUE.md` defines only the event-sourced experiment queue contract; it is not a task queue or status ledger.
- No task in this queue authorizes Stage B, arbitrary candidate execution, live self-modification or promotion.

## 2. Current state

**Historical implementation snapshot at baseline SHA `8cbd506c63bd7834ceebf1ed1ede569a4e747252` (not current status evidence):**

- `LifecycleOrchestrator` in `src/aether_genesis/model_orchestration.py` executes the bounded eight-stage Coordinator → Researcher → Strategic Architect → Critic → Engineer → Evaluator → Critic → Coordinator flow using seven distinct injected role handlers. It verifies output digests at receiver boundaries, returns rejected work to Architect/Engineer within a bounded rework budget, requires Evaluator/final Critic profiles distinct from the Engineer profile, and ends at `AWAITING_EXTERNAL_ACCEPTANCE`; Coordinator cannot self-certify.
- `src/aether_genesis/model_orchestration.py` implements provenance-validated immutable model profiles, deterministic capability/task-family routing, strict MR floor, budget/privacy/tool checks, seven 15-field role contracts, distinct injected role handlers and digest-bound handoffs. It is not provider-integrated: no measured production model profiles are registered, so real model selection and MR2 optimization are not claimed.
- `src/aether_genesis/transfer_validation.py` validates receiver identity, source allowlist/revision, artifact integrity/schema/path safety, dependencies, baseline/environment, independent evaluator, test verdict, evidence and rollback snapshot; it appends a decision to the existing evidence ledger. It does not apply patches or perform rollback; ACCEPTED_WITH_LIMITATIONS and ROLLED_BACK transitions are not yet implemented.
- Gemini research now loads `AGENTS.md` rather than a prohibited or missing root README; regression coverage is in `tests/test_gemini_research_runner.py`.
- `docs/EXPERIMENT_QUEUE.md` defines the event-sourced queue contract, at-least-once semantics and current integration limits.
- The Genesis-owned `EvolutionEngine` remains the canonical Genesis mechanism. Its project-tree/twin target mode must be completed and verified before cross-evolution results can be treated as evidence of the future self-evolution pipeline.
- Implementation state and acceptance MUST be derived from code, configuration, workflows, tests and exact-SHA CI/evidence. This file records only uncompleted local execution work; the central Aether Roadmap records cross-project milestones. Neither is implementation evidence.

## 3. Current development phase

- Continue Genesis P0–P6 work within the authorized isolated cross-evolution trial.
- Preserve Stage B as NO-GO. Candidate execution and shadow execution remain disabled unless all exact-commit gates and separate Owner authorization are satisfied.
- Work may proceed on design, tests, evidence, deterministic offline paths and isolated target adapters without widening execution authority.
- Cross-project dependencies must not make Genesis dependent on Reverse or Lab for normal build, test or operation.

## 4. Active work packages

### Package G1 — Complete the Genesis-owned evolution pipeline for isolated project targets

**Priority:** P0. **Status:** in progress.

- [ ] Extend Genesis `EvolutionEngine` to operate on complete project trees and both isolated `twin_genesis/` and `twin_revers/` copies.
- [ ] Use the same substantive generation, validation, evaluation/Critic, selection, publication/application-gate, post-check and rollback pipeline for cross-evolution and any future self-target mode. Only target context, permissions and necessary adapters may differ.
- [x] Keep the Genesis mechanism independent from Reverse; do not copy or merge Reverse's algorithm.
- [ ] Keep all current trial writes confined to Owner-authorized isolated targets; never mutate either live core or `main`.
- [ ] Prove failure handling, digest binding, rollback and receiver-side evidence with focused tests.

### Package G2 — Complete receiver-validation and inherited assurance requirements

**Priority:** P1. **Status:** partial.

- [ ] Complete the receiver-validation states and receipt-backed rollback behavior currently absent from `transfer_validation.py`.
- [x] Keep model profiles provenance-bound; do not claim provider routing or MR2 optimization until independent measurements and live adapter tests exist.
- [x] Keep local experiment-queue semantics, replay and evidence integrity aligned with the implementation and tests.
- [ ] Add signed checkpoints anchored in independently controlled storage; local hash-linked checkpoints are not external authenticity.
- [ ] Provide a separately operated evaluator service and independently controlled confidential benchmark corpus; per-run ephemeral holdouts are not a substitute.
- [ ] Run adversarial container-escape tests against the stated hostile-candidate threat model; policy checks and benign integration tests are not escape evidence.
- [ ] Run physical host power-loss and daemon-loss drills, plus restoration onto a separate clean machine; process-crash and disk-full tests do not establish these properties.
- [ ] Complete an independent AI security audit and a separate second-model critique, recording exact commit, worker image and evidence.
- [ ] Keep optional canary integration blocked until all exact-SHA assurance gates pass and separate Owner authorization is granted; no canary is authorized by this queue.

### Package G3 — Preserve assurance gates and complete exact-SHA verification

**Priority:** P0. **Status:** partially verified; external assurance remains open.

- [ ] Complete applicable unit, integration, negative, failure-injection and regression tests for each G1/G2 increment.
- [ ] Complete Ruff, mypy, pytest coverage, English-artifact checks and required CI on the final SHA.
- [ ] Obtain the required independent AI security audit and second-model critique before any Stage B authorization request.
- [ ] Keep the automated Stage B gate fail-closed; a GO record is required for the exact commit and worker image, followed by separate Owner authorization.

## 5. Execution backlog

The actionable backlog is the ordered set of unchecked tasks in Packages G1–G3. Do not create a second copy of those tasks elsewhere.

Execution order:
1. Complete the G1 target-mode pipeline and its negative/rollback tests.
2. Complete G2 receiver-validation and inherited assurance requirements.
3. Complete G3 verification for the exact final SHA; record external assurance as blocked until evidence exists.

## 6. Cross-project dependencies

- **Aether_Reverse:** Genesis may submit and receive isolated target changes under the shared Arena contract. Reverse's mechanism remains independent; no runtime dependency or algorithm sharing is introduced.
- **Aether_Lab:** Genesis submits candidates through `lab-submission@1` and consumes `lab-evidence@1` as untrusted evaluation input. Lab does not authorize Genesis execution or promotion.
- **Aether-data:** private operational ledgers, artifacts, logs and archives remain in documented private paths. Genesis must not read private Lab evidence through a public raw URL or copy private contents into this repository.
- **Aether:** the canonical cross-project milestone sequence and shared governance/specifications are published in the central repository.

## 7. Acceptance criteria

A Genesis package is accepted only when:
- Implementation and failure behavior match the stated contract.
- Relevant tests pass, including negative and rollback cases.
- Exact-SHA Genesis CI passes, including Ruff, mypy, pytest coverage, English-artifact and security-policy checks.
- Required artifacts, digests, provenance and independent Lab evidence are verifiable.
- No task, candidate run or successful twin application is represented as live self-evolution or promotion.
- This queue contains only local uncompleted execution tasks; implementation claims are established from code and exact-SHA evidence.

## 8. Risks and blockers

- Stage B shadow execution is disabled and the current gate state is NO-GO.
- Candidate execution remains forbidden outside the explicit isolated policy.
- Local POSIX runner and Python audit hooks are not hostile-code sandboxes.
- Rootless Docker evidence does not replace adversarial escape testing, independent security audit or physical recovery drills.
- Provider routing remains unqualified without measured model profiles.
- Lab evidence is untrusted input to Genesis's own evaluation and never grants launch authority.
- Independent AI audit, separate evaluator, confidential benchmark, external checkpoint anchoring, adversarial escape testing and physical recovery drills remain explicit open prerequisites.

## 9. Evidence and verification

- Baseline commit: `8cbd506c63bd7834ceebf1ed1ede569a4e747252`.
- Architecture review at `ce33fdda4e39151773bd9d92e48070dfb6e74200`: Genesis's canonical engine remains implemented in `src/aether_genesis/evolution.py` with Genesis-owned modules (`parent_selection`, `research`, `experiment_queue`, `evaluation`); Reverse retains its separate `aether/core/evolution.py` and own candidate pipeline. No Reverse runtime/package dependency or algorithm import was found.
- Incremental exact-SHA verification (G3-02 remains open for final verification after G1/G2 acceptance): Genesis code SHA `ce33fdda4e39151773bd9d92e48070dfb6e74200`, CI run `51381222010` passed (Ruff, mypy, English-language and security-policy checks; pytest `465 passed, 13 skipped`, coverage `84.03%`). Source payload size guard `51381222025`, twin-pair sync `51381221997`, separately operated evaluator `51381221993`, rootless Docker integration `51381221977`, recovery drills `51381221968`, adversarial containment `51381221960`, and holdout manifest `51381222047` all passed on the same SHA. The subsequent main advance `0ea05337c67a479db99bf43b2cd6692393180ef3` was a twin-snapshot refresh only.
- Exact-SHA Genesis CI: run `51242142727` passed, including Shared Core check, English-language check, automated security policy review, Ruff, mypy, pytest and signed security-evidence provenance.
- Source-payload size guard: run `51242142746` passed.
- The CI result verifies the documented partial implementation and documentation baseline only; it does not close G1–G3 or authorize Stage B.
- Record future evidence by exact SHA and run ID in this queue or the relevant local evidence record. Do not paste full logs.

### 9.1 Current verification snapshot — 2026-12-23 18:10 UTC

- Current `main` HEAD at this snapshot: `ce7a555257fcd39df46c3ef77470279ac2812de1` (twin-snapshot refresh after the queue updates). The latest source/queue verification SHA is `23344a0a9a54d63199f7b51ee5e14710bef7d21a`.
- Exact-SHA CI run `51391442943` passed: Ruff, mypy, security-policy checks and pytest (`465 passed, 13 skipped`, 84.03% coverage).
- Source payload size guard `51391442955` and twin-pair synchronization `51391443096` passed on the same source SHA.
- Lab submission workflow `51403229037` completed on current HEAD, but explicitly reported **0 submissions** because Lab's task manifest was not published. Do not count this as a Genesis candidate evaluation or an accepted four-lane result.
- Gemini research proposal run `51404089453` generated 5 novel proposals (0 duplicates) using `gemini-3.5-flash-lite`; proposal, evidence ledger and checkpoint attestations were created. Independent review run `51404271645` failed closed with a model-policy validation error (`Gemini model policy is locked to gemini-3.5-flash-lite,gemini-3.1-flash-lite`). Treat all 5 proposals as **unreviewed/unapproved**; do not dispatch or apply them.
- Both canonical twins remain the only experimental targets. The old `arena_target/` path is retired. Candidate generation/materialization remains proposal-only/static; no candidate execution, live-source mutation, promotion or Stage B authorization is implied.
- G1-03, G2-02 and G2-03 remain completed as implementation-scope tasks. G1/G2 acceptance and final G3 verification remain open.
- After this queue update, CI run `51404620141` is pending on the new documentation SHA `f2f220c5a2fae80d0c6d443043a4ab256edb4a5f`; source payload guard `51404620228` and twin-pair sync `51404620148` passed. Gemini research proposal run `51404620105` is still in progress; do not record its output until it completes and independent review passes.
- Latest queue/twin snapshot is now `ce7a555257fcd39df46c3ef77470279ac2812de1`; the queue blob is `4c6814950ecda985f8cc2260ae580d4da6fcc142`. CI `51404742851` and research `51404742863` are in progress on the preceding queue SHA `3118d1c78a1d6c03f1e0116d027cf8dee9e397f1`; payload guard `51404742814` and twin sync `51404742917` passed. Independent review `51404813385` failed closed with the same model-policy validation error. No proposals from these cycles may be dispatched until a valid independent review succeeds.
- Run `51404742863` completed and generated 4 additional novel proposals (0 duplicates) using `gemini-3.5-flash-lite`; independent review `51404813385` failed closed with the same locked-cascade validation error. Together with the 5 from run `51404089453`, there are 9 generated proposals from these two cycles that remain unreviewed/unapproved. Research run `51404995500` and review run `51404969796` are in progress; CI `51404995542` is queued. The latest payload guard `51404995511` failed only because GitHub API rate limiting prevented reading Aether-data, while twin sync `51404995494` passed.
- Research run `51404995500` completed with 5 more novel proposals (0 duplicates); independent review `51405179633` also failed closed with the same locked-cascade validation error. Thus 14 proposals across three completed research runs remain unreviewed/unapproved. Research run `51405158229` completed with 5 novel proposals (0 duplicates); independent review `51405179633` failed closed with the same locked-cascade validation error. This completes the third observed batch: 14 proposals remain unreviewed/unapproved. do not dispatch any batch until an independent review succeeds. The latest size-guard failure `51405158131` is a GitHub API rate-limit error, not a measured payload-limit violation; twin-pair sync `51405158105` passed.
## 10. Next transition

Proceed with the next unblocked G1 task: extend the Genesis-owned `EvolutionEngine` to both authorized isolated twin targets (`twin_genesis/` and `twin_revers/`) while preserving the existing mechanism and all fail-closed gates. Do not begin Stage B or self-evolution work without the exact required evidence and separate Owner authorization.
