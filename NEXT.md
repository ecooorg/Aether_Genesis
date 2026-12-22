# Aether Genesis — NEXT

Status ledger for the Owner-requested Aether Self-Improvement System implementation. This file supplements, but does not replace, `docs/ROADMAP.md`, `docs/EXPERIMENT_QUEUE.md`, the P0–P6 execution discipline or the specialized contracts. Those existing records remain authoritative for Genesis-specific sequencing and gates. No Stage B execution, candidate execution or self-evolution is authorized by this checklist.

## Owner plan execution checklist — prompt_aether.docx

Source: complete 20-page Owner plan supplied in this conversation. `[x]` means the stated artifact/behavior was directly verified in this repository; `[ ]` means open, partial, externally blocked or not yet verified. A checkbox is not a substitute for code, passing tests, exact-SHA CI and evidence.

### 0. Preparation
- [x] Read this repository's complete `AGENTS.md`.
- [ ] Complete source/configuration/test/workflow/CI audit and record exact baseline SHA.
- [ ] Complete four-repository integration map and verify versions, dependencies and CI.

### 1. Common interfaces and model routing
- [x] Shared target architecture and model-orchestration contract are present in the synchronized documentation set.
- [ ] MR0 executable, provenance-backed model registry with capability, modality, tool, context, measured quality/latency/cost/reliability, limits, availability, freshness and config-version fields.
- [ ] MR1 measured capability routing for architecture, research, code analysis/generation/refactoring, critique, testing, evidence evaluation, coordination and ambiguous tasks.
- [ ] MR2 configurable quality/cost/latency/reliability/complexity/history/evidence optimization with auditable decisions.
- [ ] MR3 fail-closed fallback, minimum capability floor, explicit refusal and complete switch/rejection audit.
- [ ] No-silent-downgrade tests for missing provider/model, budget, capability, latency, quality, fallback failure, policy conflict and unverifiable tier.
- [ ] Both agents use compatible routing contracts; Lab independently verifies routing.

### 2. Seven executable roles
- [x] Shared role definitions and target contracts are documented.
- [ ] Strategic Architect executable role.
- [ ] Researcher executable role with source-backed findings, hypotheses, confidence and uncertainties.
- [ ] Engineer executable role with implementation, tests, integration and exact SHA evidence.
- [ ] Independent Critic with blocker authority, threat/regression analysis and evidence-based objections.
- [ ] Evaluator with independent test execution, metrics, baselines, limitations and acceptance decisions.
- [ ] Coordinator with dependency/lifecycle/task-ledger/handoff/completion controls; cannot self-certify.
- [ ] Least-privilege Routine Worker without architecture/security/promotion authority.
- [ ] Implement all seven roles in Genesis.
- [ ] Implement all seven roles in Reverse.
- [ ] Each role has 15 contract fields: ID, version, purpose, input/output schemas, authority, MR routing, context/memory, handoff, errors, timeouts, retries, audit events, unit and integration tests.
- [ ] Prove role-specific interfaces, permissions and results; no seven-prompt/one-model substitution.

### 3. Lifecycle and handoffs
- [ ] Real Coordinator → Researcher → Strategic Architect → Critic → Engineer → Evaluator → Critic → Coordinator execution.
- [ ] Routine Worker integrated only into bounded repeatable steps.
- [ ] Critic/Evaluator rejection returns work to the appropriate prior stage.
- [ ] Every handoff binds task ID, roles, input/output digests, model/version, timestamp, result, validation status and evidence.
- [ ] Receiver verifies each handoff; sender assertions alone are untrusted.

### 4. Whole-agent evaluation (Lab)
- [ ] Evaluate complete Genesis and Reverse agents, not just candidates/functions.
- [ ] Cover 20 capabilities: architecture, research, hypotheses, planning, code generation, debugging, refactoring, critique, self-error detection, independent verification, tools, routing, reliability, security, evidence, memory, collaboration, recovery, cost and stability.
- [ ] Reproducible benchmarks include ID/category/difficulty/version/input/correctness/scoring/controls/negative cases/baseline/expected outcomes.
- [ ] Score process and result; implement calibrated, configurable Evolution Capability Index.
- [ ] Publish category/overall scores, sample size, baseline, methodology/date, applicable confidence intervals and limitations.
- [ ] Compare agents on identical tasks, inputs, criteria, budgets and comparable tools.
- [x] Preserve Lab neutrality and no-promotion authority.

### 5. Receiver-side revalidation
- [ ] Receiver independently validates patches, knowledge, hypotheses, artifacts and research results.
- [ ] Validate integrity, provenance, source, version, compatibility, schema, dependencies, semantics, knowledge conflicts, security, reproducibility, applicability and integrated outcome.
- [ ] Complete contract: transfer/sender/receiver IDs, source repo/SHA/artifact digest, schema, target baseline/environment, procedure/results, decision, rollback, timestamp and evidence.
- [ ] Persist ACCEPTED, ACCEPTED_WITH_LIMITATIONS, REJECTED, NEEDS_REVIEW and ROLLED_BACK.
- [ ] Fail closed on validation failure; critical transfers use an independent evaluator.
- [ ] Test corrupt digest, stale baseline, source substitution, incompatible schema, malicious/invalid artifact, false claim, knowledge conflict, failed tests, success and rollback.

### 6. Evidence traceability
- [x] Shared requirements registry and traceability-matrix documents are present.
- [ ] Implement Requirement → Design → Implementation → Test → CI → exact SHA → Artifact → Independent Validation → Final Status.
- [ ] Evidence records bind evidence/requirement/component IDs, repo, SHA, path, artifact digest, test/CI IDs, model, role, timestamp, result, provenance and validation.
- [ ] Implement SHA-256, chain/tamper verification, artifact-reference checks, missing/stale evidence detection and exact-SHA binding.
- [ ] DONE is impossible without code, passing tests, exact-SHA CI and independent evidence.
- [ ] Lab detects incomplete, stale, mismatched and fabricated evidence.

### 7. Cross-repository integration
- [ ] Compatible task, role, routing, evidence, transfer, provenance and evaluation-result contracts across Genesis and Reverse.
- [ ] Lab independently evaluates agents, routing, roles, transfers and evidence and reports discrepancies.
- [ ] One versioned shared contract; no duplicate protocol implementations.
- [x] Preserve independent Genesis/Reverse architectures and evolution engines.
- [ ] Keep private Aether-data contents private; never copy them to public repositories.

### 8. Verification
- [ ] Unit, integration, contract, end-to-end, negative, failure-injection, regression and security tests for each component.
- [ ] Verify normal/invalid input, missing provider, network error, timeout, partial failure, redelivery, duplication, version conflict, corruption, rollback, Lab outage and missing evidence.
- [ ] Real interfaces are exercised in integration tests; mocks are not sole proof.

### 9. Safety
- [x] Production self-evolution remains disabled.
- [ ] Test-evolution remains disabled absent separate authorization.
- [x] No automatic candidate promotion to live `main`.
- [ ] Preserve secrets/permissions, security gates, fail-closed behavior, retention limits and private-data boundaries.
- [x] New mechanisms remain in authorized isolated/shadow mode; no authority inferred from implementation.

### 10. Ordered project phases
- [ ] 1. Full four-repository audit.
- [ ] 2. Formalize common interfaces.
- [ ] 3. Implement MR0–MR3.
- [ ] 4. Implement seven Genesis roles.
- [ ] 5. Implement seven Reverse roles.
- [ ] 6. Integrate real handoffs.
- [ ] 7. Implement whole-agent evaluation in Lab.
- [ ] 8. Implement receiver-side validation.
- [ ] 9. Implement evidence traceability.
- [ ] 10. Integrate all components.
- [ ] 11. Unit and contract tests.
- [ ] 12. Integration and end-to-end tests.
- [ ] 13. Failure-injection tests.
- [ ] 14. Full CI.
- [ ] 15. Fix all failures without weakening gates.
- [ ] 16. Rerun full CI after final changes.
- [ ] 17. Independent verification.
- [ ] 18. Update documentation and traceability matrix.

### 11. Final acceptance
- [ ] MR0–MR3 implemented, integrated into both agents and independently checked by Lab; no-silent-downgrade proven.
- [ ] Seven roles run in both agents with distinct runtime contracts and real handoffs.
- [ ] Critic/Evaluator block bad work; Coordinator governs lifecycle; Routine Worker is least-privileged.
- [ ] Lab publishes reproducible whole-agent benchmark, calibrated ECI, baseline and limitations.
- [ ] Receiver validation, persisted decisions, fail-closed integration and rollback are proven.
- [ ] Every requirement has code, passing tests, exact-SHA CI, digest-bound evidence and independent validation.
- [ ] Final report includes changed files, architecture, roles/routing/transfers, evaluation and receiver reports, traceability, tests, CI IDs, SHAs, limitations and remaining work.

**Completion rule:** a document, interface, added test, queued workflow or copied checkbox is not completion. Require working implementation, passing exact-SHA checks and linked evidence.

## Genesis-specific execution notes

**Verified partial implementation on 2026-12-22:**
- `LifecycleOrchestrator` in `src/aether_genesis/model_orchestration.py` executes the bounded eight-stage Coordinator → Researcher → Strategic Architect → Critic → Engineer → Evaluator → Critic → Coordinator flow using seven distinct injected role handlers. It verifies output digests at receiver boundaries, returns rejected work to Architect/Engineer within a bounded rework budget, requires Evaluator/final Critic profiles distinct from the Engineer profile, and ends at `AWAITING_EXTERNAL_ACCEPTANCE`; Coordinator cannot self-certify. Tests cover the normal flow, Critic rework and fail-closed behavior when an independent Evaluator model is unavailable. Provider adapters and measured production model profiles are still absent, so real-agent execution is not claimed.

- `src/aether_genesis/model_orchestration.py` implements provenance-validated immutable model profiles, deterministic capability/task-family routing, strict MR floor, budget/privacy/tool checks, seven 15-field role contracts, distinct injected role handlers and digest-bound handoffs. Unit coverage: `tests/test_model_orchestration.py`. This is not provider-integrated: no measured production model profiles are registered, so no real model selection or MR2 optimization is claimed.
- `src/aether_genesis/transfer_validation.py` validates receiver identity, source allowlist/revision, artifact integrity/schema/path safety, dependencies, baseline/environment, independent evaluator, test verdict, evidence and rollback snapshot; it appends a decision to the existing evidence ledger. Unit coverage: `tests/test_transfer_validation.py`. It does not apply patches or perform rollback; ACCEPTED_WITH_LIMITATIONS and ROLLED_BACK transitions are not yet implemented.
- Gemini research now loads `AGENTS.md` rather than a prohibited/missing root README; regression coverage is in `tests/test_gemini_research_runner.py`.
- Exact-SHA Genesis CI run `51143033493` passed on `45820a66e8e201b71976a6f7240bc449d8a34733`; Ruff, mypy, pytest and signed security-review attestation passed. This verifies the partial implementation only; all owner-plan checkboxes remain open until their full acceptance criteria are met.

- [x] `docs/ROADMAP.md` exists and is the repository's capability/status ledger.
- [x] `docs/EXPERIMENT_QUEUE.md` defines the event-sourced queue contract and explicitly documents at-least-once semantics and current integration limits.
- [ ] Complete Genesis-specific P0–P6 roadmap items applicable to this Owner plan; reconcile each checkbox with implementation and exact-SHA evidence.
- [ ] Extend Genesis-owned `EvolutionEngine` only within the existing isolated opponent-target authority; do not merge Reverse's evolution mechanism.
- [x] Preserve Stage B NO-GO, candidate execution restrictions and all launch/security gates.
- [ ] Complete Genesis CI: Ruff, mypy, pytest coverage, English artifact checks and all required workflows on the final SHA.

**Current verified baseline:** `main` is `b7fb89797f9f58df7e3e2c5adc109eadb394d4f1`; exact-SHA CI run `51146142549` passed Ruff, mypy, pytest and signed security-policy attestation. Independent AI audit `51146413127` is still running. This is evidence for the implemented partial components only, not proof that the full Owner plan is implemented.