# Aether Genesis — NEXT

## 1. Strategic alignment

**Owner decision, four-lane twin trial (2026-12-23).** Genesis and Reverse each work on both `twin_genesis/` and `twin_revers/`. The path from candidate to exam, promotion and rollback is wired and rehearsed (section 9). Live source code remains protected.

- Consolidated cross-project task/status register: [AETHER_EXECUTION_REGISTER.json](https://github.com/ecooorg/Aether/blob/main/AETHER_EXECUTION_REGISTER.json). This is the single ecosystem-wide status view; this file remains the detailed local execution record.

- Cross-project milestone sequence: [AETHER_DEVELOPMENT_ROADMAP.md](https://github.com/ecooorg/Aether/blob/main/AETHER_DEVELOPMENT_ROADMAP.md).
- Ownership and traceability contract: [EXECUTION_ARCHITECTURE.md](https://github.com/ecooorg/Aether/blob/main/docs/EXECUTION_ARCHITECTURE.md).
- Project mission, independent architecture, authority and safety boundaries: this repository's `AGENTS.md`.
- Genesis and Reverse pursue the same self-improvement objective through independent mechanisms and different architectural foundations. Do not merge, standardize or inherit the competing mechanism.
- This file is Genesis's only local execution queue. `docs/EXPERIMENT_QUEUE.md` defines only the event-sourced experiment queue contract; it is not a task queue or status ledger.
- No task in this queue authorizes Stage B, arbitrary candidate execution, live self-modification or promotion.

## 2. Current state

Checked against code and live runs on 2026-12-24. The product version is in root `VERSION`.

- Lab submissions run hourly with four search strategies (`scripts/lab_submit.py`): call chains, acquired skills, program templates with composable parts (`lab_programs.py`, `lab_ideas.py`) and bottom-up enumeration (`lab_bottom_up.py`). `solve(task)` is the entry point of Lab's evolution exam.
- [IDEA_GENERATION.md](docs/IDEA_GENERATION.md) describes the search, what its results do not show, what was tried without benefit (world model, agreement between candidates, word cues) and the approved design that is not built.
- A promotion of a twin is `pending` until Lab's post-check; `twin-post-check.yml` keeps or undoes it.
- `LifecycleOrchestrator` in `src/aether_genesis/model_orchestration.py` executes the bounded eight-stage Coordinator → Researcher → Strategic Architect → Critic → Engineer → Evaluator → Critic → Coordinator flow using seven distinct injected role handlers. It verifies output digests at receiver boundaries, returns rejected work to Architect/Engineer within a bounded rework budget, requires Evaluator/final Critic profiles distinct from the Engineer profile, and ends at `AWAITING_EXTERNAL_ACCEPTANCE`; Coordinator cannot self-certify.
- `src/aether_genesis/model_orchestration.py` implements provenance-validated immutable model profiles, deterministic capability/task-family routing, strict MR floor, budget/privacy/tool checks, seven 15-field role contracts, distinct injected role handlers and digest-bound handoffs. It is not provider-integrated: no measured production model profiles are registered, so real model selection and MR2 optimization are not claimed.
- `src/aether_genesis/transfer_validation.py` validates receiver identity, source allowlist/revision, artifact integrity/schema/path safety, dependencies, baseline/environment, independent evaluator, test verdict, evidence and rollback snapshot; it appends a decision to the existing evidence ledger. It does not apply patches or perform rollback; ACCEPTED_WITH_LIMITATIONS and ROLLED_BACK transitions are not yet implemented.
- Gemini research now loads `AGENTS.md` rather than a prohibited or missing root README; regression coverage is in `tests/test_gemini_research_runner.py`.
- `docs/EXPERIMENT_QUEUE.md` defines the event-sourced queue contract, at-least-once semantics and current integration limits.
- The Genesis-owned `EvolutionEngine` remains the canonical Genesis mechanism. It has not yet produced a candidate that passes Lab's exam; the rehearsal used reviewed patches.
- Implementation state and acceptance MUST be derived from code, configuration, workflows, tests and exact-SHA CI/evidence. This file records only uncompleted local execution work; the central Aether Roadmap records cross-project milestones. Neither is implementation evidence.

## 3. Current development phase

- Continue Genesis P0–P6 work within the authorized isolated cross-evolution trial.
- Preserve Stage B as NO-GO. Candidate execution and shadow execution remain disabled unless all exact-commit gates and separate Owner authorization are satisfied.
- Work may proceed on design, tests, evidence, deterministic offline paths and isolated target adapters without widening execution authority.
- Cross-project dependencies must not make Genesis dependent on Reverse or Lab for normal build, test or operation.

## 4. Active work packages

### Package G1 — Complete the Genesis-owned evolution pipeline for isolated project targets

**Priority:** P0. **Status:** in progress.

- [ ] Extend Genesis `EvolutionEngine` to operate on complete project trees and both isolated `twin_genesis/` and `twin_revers/` copies. The code exists (`evolve_project_tree`, called by `scripts/native_arena.py`); open: a candidate of its own that passes the exam.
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

### Package G4 — Idea generation of Genesis's own

**Priority:** P1. **Status:** the search runs; the design below is not started. Details and rules: [IDEA_GENERATION.md](docs/IDEA_GENERATION.md).

- [ ] Judge the search on task families published after it was written, against a random control.
- [ ] Let Genesis notice by itself which part it is missing, from tasks where no combination passes the examples.
- [ ] Population of ideas, the motive of widening options, sleep, invented task features, library learning: one at a time, each only if the previous one shows something.

## 5. Execution backlog

The actionable backlog is the ordered set of unchecked tasks in Packages G1–G3; G4 runs beside them, because both agents are strengthened at the same time. Do not create a second copy of those tasks elsewhere.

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

- CI evidence is the newest `ci.yml` run on the exact SHA; it is not copied here.
- Rehearsal of 2026-12-24: exam runs `51654648507` and `51655566645` (helpful, `IMPROVED`), `51655742287` and `51655885716` (harmful, `NOT_IMPROVED`), `51656383259` (second exam refused); promotion `51656506014`, rollback `51656685736`, promotion again `51656805059`.
- First post-checks, 2026-12-24: `twin_genesis` run `51665653464` passed, but its gain did not repeat clearly (`solving` +0.029, below significance); `twin_revers` run `51666288811` passed and its gain repeated (`choice` +0.053 and +0.061). Undoing a failed post-check is covered by tests, not yet by a live run.
- Gemini research proposals (twice a day, artifacts of `gemini-research.yml`) are not reviewed by the Owner or an assistant: do not dispatch or apply them.
- G1–G3 stay open and Stage B stays NO-GO.
- Earlier run-by-run entries are in private `ecooorg/Aether-data/archive/superseded-docs/Aether_Genesis/NEXT_2026-12-24.md`. They are history, not instructions.

## 10. Next transition

Proceed with the next unblocked G1 task: extend the Genesis-owned `EvolutionEngine` to both authorized isolated twin targets (`twin_genesis/` and `twin_revers/`) while preserving the existing mechanism and all fail-closed gates. Do not begin Stage B or self-evolution work without the exact required evidence and separate Owner authorization.
