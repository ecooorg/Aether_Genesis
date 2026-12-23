# SEI-REVERSE-2026-12-21-TEST01 — Strategic Evolution Injection Package

- **Target:** reverse
- **Prepared:** 2026-12-21
- **Items:** 100/100
- **Source revisions:** ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683; ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba
- **Latest arena evidence:** Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- **Provenance:** ChatGPT GPT-6; single-model preparation; no independent second-model review.

## Manifest and quality review

Every record contains the protocol-required fields, component target, implementation design, alternatives, bounded steps, measurable acceptance criteria, tests, risks, rollback, dependencies, novelty statement, scores and provenance.

100 unique IDs and distinct titles; grouped into 10 technical themes. Single-model semantic deduplication only; receiving agent must perform a fresh overlap check against its backlog.

**Evidence gaps:**
- Private Aether-data and hidden anchor contents were not accessed or copied.
- Latest arena baseline validity needs diagnosis before most performance-oriented injections can be fairly evaluated.
- Exact deeper implementation/test context must be re-read by the receiving agent at execution time.

**Execution policy:** Proposal queue only; do not execute all 100 at once. Validate schema, provenance, overlap, baseline validity, dependencies and safety; prioritize bounded work through existing twin-only and independent Lab gates.

## Injection records

### R-001 — Two-stage plan-before-edit candidate synthesis

**Theme / target:** Search and candidate quality / reverse

**Problem:** Current arena candidates are constrained to literal SEARCH/REPLACE edits and recent results show no measurable gain. This injection addresses the distinct subproblem "Two-stage plan-before-edit candidate synthesis".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/candidate_generation.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Two-stage plan-before-edit candidate synthesis" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Two-stage plan-before-edit candidate synthesis" within or adjacent to `aether/core/candidate_generation.py`. Use a typed plan/edit protocol with AST-aware validation, bounded alternatives and explicit invariant mapping. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/candidate_generation.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/candidate_generation.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/candidate_generation.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Two-stage plan-before-edit candidate synthesis. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=5, evidence_strength=5, feasibility=4, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-002 — Competing implementation hypotheses per target

**Theme / target:** Search and candidate quality / reverse

**Problem:** Current arena candidates are constrained to literal SEARCH/REPLACE edits and recent results show no measurable gain. This injection addresses the distinct subproblem "Competing implementation hypotheses per target".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/candidate_generation.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Competing implementation hypotheses per target" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Competing implementation hypotheses per target" within or adjacent to `aether/core/candidate_generation.py`. Use a typed plan/edit protocol with AST-aware validation, bounded alternatives and explicit invariant mapping. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/candidate_generation.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/candidate_generation.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/candidate_generation.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Competing implementation hypotheses per target. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=5, evidence_strength=5, feasibility=4, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-003 — Call-graph context retrieval for generated edits

**Theme / target:** Search and candidate quality / reverse

**Problem:** Current arena candidates are constrained to literal SEARCH/REPLACE edits and recent results show no measurable gain. This injection addresses the distinct subproblem "Call-graph context retrieval for generated edits".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/candidate_generation.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Call-graph context retrieval for generated edits" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Call-graph context retrieval for generated edits" within or adjacent to `aether/core/candidate_generation.py`. Use a typed plan/edit protocol with AST-aware validation, bounded alternatives and explicit invariant mapping. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/candidate_generation.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/candidate_generation.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/candidate_generation.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Call-graph context retrieval for generated edits. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=5, evidence_strength=5, feasibility=4, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-004 — Evidence-weighted target ranking

**Theme / target:** Search and candidate quality / reverse

**Problem:** Current arena candidates are constrained to literal SEARCH/REPLACE edits and recent results show no measurable gain. This injection addresses the distinct subproblem "Evidence-weighted target ranking".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/candidate_generation.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Evidence-weighted target ranking" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Evidence-weighted target ranking" within or adjacent to `aether/core/candidate_generation.py`. Use a typed plan/edit protocol with AST-aware validation, bounded alternatives and explicit invariant mapping. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/candidate_generation.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/candidate_generation.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/candidate_generation.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Evidence-weighted target ranking. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=5, evidence_strength=5, feasibility=4, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-005 — AST-level semantic edit operators

**Theme / target:** Search and candidate quality / reverse

**Problem:** Current arena candidates are constrained to literal SEARCH/REPLACE edits and recent results show no measurable gain. This injection addresses the distinct subproblem "AST-level semantic edit operators".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/candidate_generation.py.

**Hypothesis:** A bounded, independently evaluated implementation of "AST-level semantic edit operators" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "AST-level semantic edit operators" within or adjacent to `aether/core/candidate_generation.py`. Use a typed plan/edit protocol with AST-aware validation, bounded alternatives and explicit invariant mapping. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/candidate_generation.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/candidate_generation.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/candidate_generation.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: AST-level semantic edit operators. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=5, evidence_strength=5, feasibility=4, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-006 — Counterexample-guided candidate repair

**Theme / target:** Search and candidate quality / reverse

**Problem:** Current arena candidates are constrained to literal SEARCH/REPLACE edits and recent results show no measurable gain. This injection addresses the distinct subproblem "Counterexample-guided candidate repair".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/candidate_generation.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Counterexample-guided candidate repair" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Counterexample-guided candidate repair" within or adjacent to `aether/core/candidate_generation.py`. Use a typed plan/edit protocol with AST-aware validation, bounded alternatives and explicit invariant mapping. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/candidate_generation.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/candidate_generation.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/candidate_generation.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Counterexample-guided candidate repair. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=5, evidence_strength=5, feasibility=4, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-007 — Intent-to-diff traceability records

**Theme / target:** Search and candidate quality / reverse

**Problem:** Current arena candidates are constrained to literal SEARCH/REPLACE edits and recent results show no measurable gain. This injection addresses the distinct subproblem "Intent-to-diff traceability records".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/candidate_generation.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Intent-to-diff traceability records" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Intent-to-diff traceability records" within or adjacent to `aether/core/candidate_generation.py`. Use a typed plan/edit protocol with AST-aware validation, bounded alternatives and explicit invariant mapping. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/candidate_generation.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/candidate_generation.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/candidate_generation.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Intent-to-diff traceability records. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=5, evidence_strength=5, feasibility=4, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-008 — Semantic near-duplicate patch detection

**Theme / target:** Search and candidate quality / reverse

**Problem:** Current arena candidates are constrained to literal SEARCH/REPLACE edits and recent results show no measurable gain. This injection addresses the distinct subproblem "Semantic near-duplicate patch detection".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/candidate_generation.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Semantic near-duplicate patch detection" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Semantic near-duplicate patch detection" within or adjacent to `aether/core/candidate_generation.py`. Use a typed plan/edit protocol with AST-aware validation, bounded alternatives and explicit invariant mapping. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/candidate_generation.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/candidate_generation.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/candidate_generation.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Semantic near-duplicate patch detection. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=5, evidence_strength=5, feasibility=4, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-009 — Atomic multi-file twin candidate transactions

**Theme / target:** Search and candidate quality / reverse

**Problem:** Current arena candidates are constrained to literal SEARCH/REPLACE edits and recent results show no measurable gain. This injection addresses the distinct subproblem "Atomic multi-file twin candidate transactions".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/candidate_generation.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Atomic multi-file twin candidate transactions" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Atomic multi-file twin candidate transactions" within or adjacent to `aether/core/candidate_generation.py`. Use a typed plan/edit protocol with AST-aware validation, bounded alternatives and explicit invariant mapping. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/candidate_generation.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/candidate_generation.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/candidate_generation.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Atomic multi-file twin candidate transactions. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=5, evidence_strength=5, feasibility=4, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-010 — Complexity and maintainability budgets

**Theme / target:** Search and candidate quality / reverse

**Problem:** Current arena candidates are constrained to literal SEARCH/REPLACE edits and recent results show no measurable gain. This injection addresses the distinct subproblem "Complexity and maintainability budgets".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/candidate_generation.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Complexity and maintainability budgets" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Complexity and maintainability budgets" within or adjacent to `aether/core/candidate_generation.py`. Use a typed plan/edit protocol with AST-aware validation, bounded alternatives and explicit invariant mapping. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/candidate_generation.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/candidate_generation.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/candidate_generation.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Complexity and maintainability budgets. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=5, evidence_strength=5, feasibility=4, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-011 — Baseline qualification before search

**Theme / target:** Evaluation and measurement / reverse

**Problem:** The latest fresh-set baseline is zero, so candidate deltas alone cannot diagnose evaluator or task-adapter validity. This injection addresses the distinct subproblem "Baseline qualification before search".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/evidence.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Baseline qualification before search" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Baseline qualification before search" within or adjacent to `aether/core/evidence.py`. Qualify baseline, separate infrastructure/evaluator/candidate statuses, and add matched controls and distribution reporting. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/evidence.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/evidence.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/evidence.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Baseline qualification before search. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-012 — Evaluator validity separated from candidate quality

**Theme / target:** Evaluation and measurement / reverse

**Problem:** The latest fresh-set baseline is zero, so candidate deltas alone cannot diagnose evaluator or task-adapter validity. This injection addresses the distinct subproblem "Evaluator validity separated from candidate quality".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/evidence.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Evaluator validity separated from candidate quality" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Evaluator validity separated from candidate quality" within or adjacent to `aether/core/evidence.py`. Qualify baseline, separate infrastructure/evaluator/candidate statuses, and add matched controls and distribution reporting. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/evidence.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/evidence.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/evidence.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Evaluator validity separated from candidate quality. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-013 — Per-task score distributions and failure taxonomy

**Theme / target:** Evaluation and measurement / reverse

**Problem:** The latest fresh-set baseline is zero, so candidate deltas alone cannot diagnose evaluator or task-adapter validity. This injection addresses the distinct subproblem "Per-task score distributions and failure taxonomy".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/evidence.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Per-task score distributions and failure taxonomy" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Per-task score distributions and failure taxonomy" within or adjacent to `aether/core/evidence.py`. Qualify baseline, separate infrastructure/evaluator/candidate statuses, and add matched controls and distribution reporting. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/evidence.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/evidence.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/evidence.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Per-task score distributions and failure taxonomy. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-014 — Matched multi-seed candidate evaluation

**Theme / target:** Evaluation and measurement / reverse

**Problem:** The latest fresh-set baseline is zero, so candidate deltas alone cannot diagnose evaluator or task-adapter validity. This injection addresses the distinct subproblem "Matched multi-seed candidate evaluation".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/evidence.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Matched multi-seed candidate evaluation" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Matched multi-seed candidate evaluation" within or adjacent to `aether/core/evidence.py`. Qualify baseline, separate infrastructure/evaluator/candidate statuses, and add matched controls and distribution reporting. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/evidence.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/evidence.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/evidence.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Matched multi-seed candidate evaluation. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-015 — Family-specific A/A drift alarms

**Theme / target:** Evaluation and measurement / reverse

**Problem:** The latest fresh-set baseline is zero, so candidate deltas alone cannot diagnose evaluator or task-adapter validity. This injection addresses the distinct subproblem "Family-specific A/A drift alarms".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/evidence.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Family-specific A/A drift alarms" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Family-specific A/A drift alarms" within or adjacent to `aether/core/evidence.py`. Qualify baseline, separate infrastructure/evaluator/candidate statuses, and add matched controls and distribution reporting. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/evidence.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/evidence.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/evidence.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Family-specific A/A drift alarms. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-016 — Separate anchor and fresh score floors

**Theme / target:** Evaluation and measurement / reverse

**Problem:** The latest fresh-set baseline is zero, so candidate deltas alone cannot diagnose evaluator or task-adapter validity. This injection addresses the distinct subproblem "Separate anchor and fresh score floors".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/evidence.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Separate anchor and fresh score floors" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Separate anchor and fresh score floors" within or adjacent to `aether/core/evidence.py`. Qualify baseline, separate infrastructure/evaluator/candidate statuses, and add matched controls and distribution reporting. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/evidence.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/evidence.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/evidence.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Separate anchor and fresh score floors. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-017 — Twin/task contract compatibility preflight

**Theme / target:** Evaluation and measurement / reverse

**Problem:** The latest fresh-set baseline is zero, so candidate deltas alone cannot diagnose evaluator or task-adapter validity. This injection addresses the distinct subproblem "Twin/task contract compatibility preflight".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/evidence.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Twin/task contract compatibility preflight" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Twin/task contract compatibility preflight" within or adjacent to `aether/core/evidence.py`. Qualify baseline, separate infrastructure/evaluator/candidate statuses, and add matched controls and distribution reporting. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/evidence.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/evidence.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/evidence.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Twin/task contract compatibility preflight. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-018 — Metamorphic evaluator self-tests

**Theme / target:** Evaluation and measurement / reverse

**Problem:** The latest fresh-set baseline is zero, so candidate deltas alone cannot diagnose evaluator or task-adapter validity. This injection addresses the distinct subproblem "Metamorphic evaluator self-tests".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/evidence.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Metamorphic evaluator self-tests" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Metamorphic evaluator self-tests" within or adjacent to `aether/core/evidence.py`. Qualify baseline, separate infrastructure/evaluator/candidate statuses, and add matched controls and distribution reporting. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/evidence.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/evidence.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/evidence.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Metamorphic evaluator self-tests. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-019 — Public diagnostic smoke suite

**Theme / target:** Evaluation and measurement / reverse

**Problem:** The latest fresh-set baseline is zero, so candidate deltas alone cannot diagnose evaluator or task-adapter validity. This injection addresses the distinct subproblem "Public diagnostic smoke suite".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/evidence.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Public diagnostic smoke suite" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Public diagnostic smoke suite" within or adjacent to `aether/core/evidence.py`. Qualify baseline, separate infrastructure/evaluator/candidate statuses, and add matched controls and distribution reporting. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/evidence.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/evidence.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/evidence.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Public diagnostic smoke suite. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-020 — Evaluator environment attestation

**Theme / target:** Evaluation and measurement / reverse

**Problem:** The latest fresh-set baseline is zero, so candidate deltas alone cannot diagnose evaluator or task-adapter validity. This injection addresses the distinct subproblem "Evaluator environment attestation".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/evidence.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Evaluator environment attestation" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Evaluator environment attestation" within or adjacent to `aether/core/evidence.py`. Qualify baseline, separate infrastructure/evaluator/candidate statuses, and add matched controls and distribution reporting. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/evidence.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/evidence.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/evidence.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Evaluator environment attestation. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-021 — Evidence-linked mutation failure memory

**Theme / target:** Learning and memory / reverse

**Problem:** Rejected and zero-gain experiments are not yet fully converted into scoped, reusable causal lessons. This injection addresses the distinct subproblem "Evidence-linked mutation failure memory".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/reflexion.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Evidence-linked mutation failure memory" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Evidence-linked mutation failure memory" within or adjacent to `aether/core/reflexion.py`. Persist evidence-linked outcomes and retrieve lessons only when component, task family and evaluator epoch match. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/reflexion.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/reflexion.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/reflexion.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Evidence-linked mutation failure memory. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-022 — Ablation-based causal attribution

**Theme / target:** Learning and memory / reverse

**Problem:** Rejected and zero-gain experiments are not yet fully converted into scoped, reusable causal lessons. This injection addresses the distinct subproblem "Ablation-based causal attribution".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/reflexion.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Ablation-based causal attribution" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Ablation-based causal attribution" within or adjacent to `aether/core/reflexion.py`. Persist evidence-linked outcomes and retrieve lessons only when component, task family and evaluator epoch match. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/reflexion.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/reflexion.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/reflexion.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Ablation-based causal attribution. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-023 — Historical strategy portfolio

**Theme / target:** Learning and memory / reverse

**Problem:** Rejected and zero-gain experiments are not yet fully converted into scoped, reusable causal lessons. This injection addresses the distinct subproblem "Historical strategy portfolio".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/reflexion.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Historical strategy portfolio" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Historical strategy portfolio" within or adjacent to `aether/core/reflexion.py`. Persist evidence-linked outcomes and retrieve lessons only when component, task family and evaluator epoch match. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/reflexion.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/reflexion.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/reflexion.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Historical strategy portfolio. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-024 — Contradiction-aware lesson retrieval

**Theme / target:** Learning and memory / reverse

**Problem:** Rejected and zero-gain experiments are not yet fully converted into scoped, reusable causal lessons. This injection addresses the distinct subproblem "Contradiction-aware lesson retrieval".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/reflexion.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Contradiction-aware lesson retrieval" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Contradiction-aware lesson retrieval" within or adjacent to `aether/core/reflexion.py`. Persist evidence-linked outcomes and retrieve lessons only when component, task family and evaluator epoch match. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/reflexion.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/reflexion.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/reflexion.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Contradiction-aware lesson retrieval. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-025 — Scoped negative-result learning

**Theme / target:** Learning and memory / reverse

**Problem:** Rejected and zero-gain experiments are not yet fully converted into scoped, reusable causal lessons. This injection addresses the distinct subproblem "Scoped negative-result learning".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/reflexion.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Scoped negative-result learning" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Scoped negative-result learning" within or adjacent to `aether/core/reflexion.py`. Persist evidence-linked outcomes and retrieve lessons only when component, task family and evaluator epoch match. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/reflexion.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/reflexion.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/reflexion.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Scoped negative-result learning. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-026 — Task-family strategy calibration

**Theme / target:** Learning and memory / reverse

**Problem:** Rejected and zero-gain experiments are not yet fully converted into scoped, reusable causal lessons. This injection addresses the distinct subproblem "Task-family strategy calibration".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/reflexion.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Task-family strategy calibration" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Task-family strategy calibration" within or adjacent to `aether/core/reflexion.py`. Persist evidence-linked outcomes and retrieve lessons only when component, task family and evaluator epoch match. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/reflexion.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/reflexion.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/reflexion.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Task-family strategy calibration. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-027 — Declarative experiment recipe library

**Theme / target:** Learning and memory / reverse

**Problem:** Rejected and zero-gain experiments are not yet fully converted into scoped, reusable causal lessons. This injection addresses the distinct subproblem "Declarative experiment recipe library".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/reflexion.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Declarative experiment recipe library" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Declarative experiment recipe library" within or adjacent to `aether/core/reflexion.py`. Persist evidence-linked outcomes and retrieve lessons only when component, task family and evaluator epoch match. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/reflexion.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/reflexion.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/reflexion.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Declarative experiment recipe library. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-028 — Verified technique extraction from accepted patches

**Theme / target:** Learning and memory / reverse

**Problem:** Rejected and zero-gain experiments are not yet fully converted into scoped, reusable causal lessons. This injection addresses the distinct subproblem "Verified technique extraction from accepted patches".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/reflexion.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Verified technique extraction from accepted patches" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Verified technique extraction from accepted patches" within or adjacent to `aether/core/reflexion.py`. Persist evidence-linked outcomes and retrieve lessons only when component, task family and evaluator epoch match. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/reflexion.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/reflexion.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/reflexion.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Verified technique extraction from accepted patches. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-029 — Memory retrieval precision benchmark

**Theme / target:** Learning and memory / reverse

**Problem:** Rejected and zero-gain experiments are not yet fully converted into scoped, reusable causal lessons. This injection addresses the distinct subproblem "Memory retrieval precision benchmark".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/reflexion.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Memory retrieval precision benchmark" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Memory retrieval precision benchmark" within or adjacent to `aether/core/reflexion.py`. Persist evidence-linked outcomes and retrieve lessons only when component, task family and evaluator epoch match. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/reflexion.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/reflexion.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/reflexion.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Memory retrieval precision benchmark. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-030 — Sleep consolidation retention tests

**Theme / target:** Learning and memory / reverse

**Problem:** Rejected and zero-gain experiments are not yet fully converted into scoped, reusable causal lessons. This injection addresses the distinct subproblem "Sleep consolidation retention tests".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/reflexion.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Sleep consolidation retention tests" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Sleep consolidation retention tests" within or adjacent to `aether/core/reflexion.py`. Persist evidence-linked outcomes and retrieve lessons only when component, task family and evaluator epoch match. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/reflexion.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/reflexion.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/reflexion.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Sleep consolidation retention tests. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-031 — Behavioral quality-diversity archive

**Theme / target:** Search algorithms and diversity / reverse

**Problem:** Local search can repeat similar low-value mutations without behavioral diversity. This injection addresses the distinct subproblem "Behavioral quality-diversity archive".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/evolution_fitness.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Behavioral quality-diversity archive" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Behavioral quality-diversity archive" within or adjacent to `aether/core/evolution_fitness.py`. Use hard-floor quality-diversity search, matched seeds, islands and saturation-aware restarts. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/evolution_fitness.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/evolution_fitness.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/evolution_fitness.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Behavioral quality-diversity archive. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-032 — Capability-aligned MAP-Elites descriptors

**Theme / target:** Search algorithms and diversity / reverse

**Problem:** Local search can repeat similar low-value mutations without behavioral diversity. This injection addresses the distinct subproblem "Capability-aligned MAP-Elites descriptors".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/evolution_fitness.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Capability-aligned MAP-Elites descriptors" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Capability-aligned MAP-Elites descriptors" within or adjacent to `aether/core/evolution_fitness.py`. Use hard-floor quality-diversity search, matched seeds, islands and saturation-aware restarts. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/evolution_fitness.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/evolution_fitness.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/evolution_fitness.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Capability-aligned MAP-Elites descriptors. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-033 — Novelty search with hard quality floors

**Theme / target:** Search algorithms and diversity / reverse

**Problem:** Local search can repeat similar low-value mutations without behavioral diversity. This injection addresses the distinct subproblem "Novelty search with hard quality floors".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/evolution_fitness.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Novelty search with hard quality floors" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Novelty search with hard quality floors" within or adjacent to `aether/core/evolution_fitness.py`. Use hard-floor quality-diversity search, matched seeds, islands and saturation-aware restarts. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/evolution_fitness.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/evolution_fitness.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/evolution_fitness.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Novelty search with hard quality floors. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-034 — Isolated strategy islands

**Theme / target:** Search algorithms and diversity / reverse

**Problem:** Local search can repeat similar low-value mutations without behavioral diversity. This injection addresses the distinct subproblem "Isolated strategy islands".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/evolution_fitness.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Isolated strategy islands" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Isolated strategy islands" within or adjacent to `aether/core/evolution_fitness.py`. Use hard-floor quality-diversity search, matched seeds, islands and saturation-aware restarts. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/evolution_fitness.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/evolution_fitness.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/evolution_fitness.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Isolated strategy islands. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-035 — Uncertainty-adaptive mutation depth

**Theme / target:** Search algorithms and diversity / reverse

**Problem:** Local search can repeat similar low-value mutations without behavioral diversity. This injection addresses the distinct subproblem "Uncertainty-adaptive mutation depth".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/evolution_fitness.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Uncertainty-adaptive mutation depth" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Uncertainty-adaptive mutation depth" within or adjacent to `aether/core/evolution_fitness.py`. Use hard-floor quality-diversity search, matched seeds, islands and saturation-aware restarts. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/evolution_fitness.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/evolution_fitness.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/evolution_fitness.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Uncertainty-adaptive mutation depth. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-036 — Budgeted beam search over intermediate edits

**Theme / target:** Search algorithms and diversity / reverse

**Problem:** Local search can repeat similar low-value mutations without behavioral diversity. This injection addresses the distinct subproblem "Budgeted beam search over intermediate edits".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/evolution_fitness.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Budgeted beam search over intermediate edits" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Budgeted beam search over intermediate edits" within or adjacent to `aether/core/evolution_fitness.py`. Use hard-floor quality-diversity search, matched seeds, islands and saturation-aware restarts. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/evolution_fitness.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/evolution_fitness.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/evolution_fitness.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Budgeted beam search over intermediate edits. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-037 — Counterfactual variants of rejected edits

**Theme / target:** Search algorithms and diversity / reverse

**Problem:** Local search can repeat similar low-value mutations without behavioral diversity. This injection addresses the distinct subproblem "Counterfactual variants of rejected edits".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/evolution_fitness.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Counterfactual variants of rejected edits" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Counterfactual variants of rejected edits" within or adjacent to `aether/core/evolution_fitness.py`. Use hard-floor quality-diversity search, matched seeds, islands and saturation-aware restarts. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/evolution_fitness.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/evolution_fitness.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/evolution_fitness.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Counterfactual variants of rejected edits. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-038 — Preconditioned operator composition

**Theme / target:** Search algorithms and diversity / reverse

**Problem:** Local search can repeat similar low-value mutations without behavioral diversity. This injection addresses the distinct subproblem "Preconditioned operator composition".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/evolution_fitness.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Preconditioned operator composition" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Preconditioned operator composition" within or adjacent to `aether/core/evolution_fitness.py`. Use hard-floor quality-diversity search, matched seeds, islands and saturation-aware restarts. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/evolution_fitness.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/evolution_fitness.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/evolution_fitness.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Preconditioned operator composition. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-039 — Pareto selection across quality and robustness

**Theme / target:** Search algorithms and diversity / reverse

**Problem:** Local search can repeat similar low-value mutations without behavioral diversity. This injection addresses the distinct subproblem "Pareto selection across quality and robustness".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/evolution_fitness.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Pareto selection across quality and robustness" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Pareto selection across quality and robustness" within or adjacent to `aether/core/evolution_fitness.py`. Use hard-floor quality-diversity search, matched seeds, islands and saturation-aware restarts. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/evolution_fitness.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/evolution_fitness.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/evolution_fitness.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Pareto selection across quality and robustness. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-040 — Search saturation detection and restart

**Theme / target:** Search algorithms and diversity / reverse

**Problem:** Local search can repeat similar low-value mutations without behavioral diversity. This injection addresses the distinct subproblem "Search saturation detection and restart".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/evolution_fitness.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Search saturation detection and restart" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Search saturation detection and restart" within or adjacent to `aether/core/evolution_fitness.py`. Use hard-floor quality-diversity search, matched seeds, islands and saturation-aware restarts. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/evolution_fitness.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/evolution_fitness.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/evolution_fitness.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Search saturation detection and restart. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-041 — Typed subsystem capability contracts

**Theme / target:** Architecture and capability / reverse

**Problem:** Strategic goals and cross-module invariants need more executable decomposition. This injection addresses the distinct subproblem "Typed subsystem capability contracts".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/goals.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Typed subsystem capability contracts" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Typed subsystem capability contracts" within or adjacent to `aether/core/goals.py`. Build typed capability contracts, dependency maps, falsifiable subgoals and uncertainty-aware planning. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/goals.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/goals.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/goals.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Typed subsystem capability contracts. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-042 — Read-only dependency impact graph

**Theme / target:** Architecture and capability / reverse

**Problem:** Strategic goals and cross-module invariants need more executable decomposition. This injection addresses the distinct subproblem "Read-only dependency impact graph".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/goals.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Read-only dependency impact graph" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Read-only dependency impact graph" within or adjacent to `aether/core/goals.py`. Build typed capability contracts, dependency maps, falsifiable subgoals and uncertainty-aware planning. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/goals.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/goals.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/goals.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Read-only dependency impact graph. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-043 — Executable subgoal contracts

**Theme / target:** Architecture and capability / reverse

**Problem:** Strategic goals and cross-module invariants need more executable decomposition. This injection addresses the distinct subproblem "Executable subgoal contracts".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/goals.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Executable subgoal contracts" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Executable subgoal contracts" within or adjacent to `aether/core/goals.py`. Build typed capability contracts, dependency maps, falsifiable subgoals and uncertainty-aware planning. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/goals.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/goals.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/goals.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Executable subgoal contracts. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-044 — Uncertainty-calibrated Critic risk

**Theme / target:** Architecture and capability / reverse

**Problem:** Strategic goals and cross-module invariants need more executable decomposition. This injection addresses the distinct subproblem "Uncertainty-calibrated Critic risk".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/goals.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Uncertainty-calibrated Critic risk" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Uncertainty-calibrated Critic risk" within or adjacent to `aether/core/goals.py`. Build typed capability contracts, dependency maps, falsifiable subgoals and uncertainty-aware planning. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/goals.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/goals.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/goals.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Uncertainty-calibrated Critic risk. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-045 — Cross-module invariant registry

**Theme / target:** Architecture and capability / reverse

**Problem:** Strategic goals and cross-module invariants need more executable decomposition. This injection addresses the distinct subproblem "Cross-module invariant registry".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/goals.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Cross-module invariant registry" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Cross-module invariant registry" within or adjacent to `aether/core/goals.py`. Build typed capability contracts, dependency maps, falsifiable subgoals and uncertainty-aware planning. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/goals.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/goals.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/goals.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Cross-module invariant registry. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-046 — Resource-aware research goal planning

**Theme / target:** Architecture and capability / reverse

**Problem:** Strategic goals and cross-module invariants need more executable decomposition. This injection addresses the distinct subproblem "Resource-aware research goal planning".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/goals.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Resource-aware research goal planning" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Resource-aware research goal planning" within or adjacent to `aether/core/goals.py`. Build typed capability contracts, dependency maps, falsifiable subgoals and uncertainty-aware planning. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/goals.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/goals.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/goals.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Resource-aware research goal planning. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-047 — Active-goal conflict detection

**Theme / target:** Architecture and capability / reverse

**Problem:** Strategic goals and cross-module invariants need more executable decomposition. This injection addresses the distinct subproblem "Active-goal conflict detection".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/goals.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Active-goal conflict detection" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Active-goal conflict detection" within or adjacent to `aether/core/goals.py`. Build typed capability contracts, dependency maps, falsifiable subgoals and uncertainty-aware planning. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/goals.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/goals.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/goals.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Active-goal conflict detection. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-048 — Capability-gap synthesis from public failures

**Theme / target:** Architecture and capability / reverse

**Problem:** Strategic goals and cross-module invariants need more executable decomposition. This injection addresses the distinct subproblem "Capability-gap synthesis from public failures".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/goals.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Capability-gap synthesis from public failures" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Capability-gap synthesis from public failures" within or adjacent to `aether/core/goals.py`. Build typed capability contracts, dependency maps, falsifiable subgoals and uncertainty-aware planning. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/goals.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/goals.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/goals.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Capability-gap synthesis from public failures. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-049 — Machine-readable twin/live boundary map

**Theme / target:** Architecture and capability / reverse

**Problem:** Strategic goals and cross-module invariants need more executable decomposition. This injection addresses the distinct subproblem "Machine-readable twin/live boundary map".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/goals.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Machine-readable twin/live boundary map" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Machine-readable twin/live boundary map" within or adjacent to `aether/core/goals.py`. Build typed capability contracts, dependency maps, falsifiable subgoals and uncertainty-aware planning. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/goals.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/goals.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/goals.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Machine-readable twin/live boundary map. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-050 — Interface-level performance budgets

**Theme / target:** Architecture and capability / reverse

**Problem:** Strategic goals and cross-module invariants need more executable decomposition. This injection addresses the distinct subproblem "Interface-level performance budgets".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/goals.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Interface-level performance budgets" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Interface-level performance budgets" within or adjacent to `aether/core/goals.py`. Build typed capability contracts, dependency maps, falsifiable subgoals and uncertainty-aware planning. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/goals.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/goals.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/goals.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Interface-level performance budgets. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-051 — Typed failure stages for twin apply

**Theme / target:** Reliability and operations / reverse

**Problem:** Twin-apply health checks have failed; application must expose exact stage and preserve exact rollback. This injection addresses the distinct subproblem "Typed failure stages for twin apply".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: scripts/twin_apply.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Typed failure stages for twin apply" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Typed failure stages for twin apply" within or adjacent to `scripts/twin_apply.py`. Add typed failure stages, dry-run, atomic transactions, freshness checks and replay protection. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to scripts/twin_apply.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect scripts/twin_apply.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for scripts/twin_apply.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Typed failure stages for twin apply. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-052 — Twin apply dry-run mode

**Theme / target:** Reliability and operations / reverse

**Problem:** Twin-apply health checks have failed; application must expose exact stage and preserve exact rollback. This injection addresses the distinct subproblem "Twin apply dry-run mode".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: scripts/twin_apply.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Twin apply dry-run mode" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Twin apply dry-run mode" within or adjacent to `scripts/twin_apply.py`. Add typed failure stages, dry-run, atomic transactions, freshness checks and replay protection. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to scripts/twin_apply.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect scripts/twin_apply.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for scripts/twin_apply.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Twin apply dry-run mode. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-053 — Idempotency keys and replay protection

**Theme / target:** Reliability and operations / reverse

**Problem:** Twin-apply health checks have failed; application must expose exact stage and preserve exact rollback. This injection addresses the distinct subproblem "Idempotency keys and replay protection".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: scripts/twin_apply.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Idempotency keys and replay protection" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Idempotency keys and replay protection" within or adjacent to `scripts/twin_apply.py`. Add typed failure stages, dry-run, atomic transactions, freshness checks and replay protection. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to scripts/twin_apply.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect scripts/twin_apply.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for scripts/twin_apply.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Idempotency keys and replay protection. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-054 — Lab verdict schema compatibility gate

**Theme / target:** Reliability and operations / reverse

**Problem:** Twin-apply health checks have failed; application must expose exact stage and preserve exact rollback. This injection addresses the distinct subproblem "Lab verdict schema compatibility gate".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: scripts/twin_apply.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Lab verdict schema compatibility gate" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Lab verdict schema compatibility gate" within or adjacent to `scripts/twin_apply.py`. Add typed failure stages, dry-run, atomic transactions, freshness checks and replay protection. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to scripts/twin_apply.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect scripts/twin_apply.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for scripts/twin_apply.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Lab verdict schema compatibility gate. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-055 — Crash-safe atomic twin patch transaction

**Theme / target:** Reliability and operations / reverse

**Problem:** Twin-apply health checks have failed; application must expose exact stage and preserve exact rollback. This injection addresses the distinct subproblem "Crash-safe atomic twin patch transaction".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: scripts/twin_apply.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Crash-safe atomic twin patch transaction" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Crash-safe atomic twin patch transaction" within or adjacent to `scripts/twin_apply.py`. Add typed failure stages, dry-run, atomic transactions, freshness checks and replay protection. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to scripts/twin_apply.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect scripts/twin_apply.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for scripts/twin_apply.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Crash-safe atomic twin patch transaction. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-056 — Cryptographically bound rollback receipts

**Theme / target:** Reliability and operations / reverse

**Problem:** Twin-apply health checks have failed; application must expose exact stage and preserve exact rollback. This injection addresses the distinct subproblem "Cryptographically bound rollback receipts".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: scripts/twin_apply.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Cryptographically bound rollback receipts" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Cryptographically bound rollback receipts" within or adjacent to `scripts/twin_apply.py`. Add typed failure stages, dry-run, atomic transactions, freshness checks and replay protection. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to scripts/twin_apply.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect scripts/twin_apply.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for scripts/twin_apply.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Cryptographically bound rollback receipts. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-057 — Twin baseline freshness check

**Theme / target:** Reliability and operations / reverse

**Problem:** Twin-apply health checks have failed; application must expose exact stage and preserve exact rollback. This injection addresses the distinct subproblem "Twin baseline freshness check".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: scripts/twin_apply.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Twin baseline freshness check" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Twin baseline freshness check" within or adjacent to `scripts/twin_apply.py`. Add typed failure stages, dry-run, atomic transactions, freshness checks and replay protection. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to scripts/twin_apply.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect scripts/twin_apply.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for scripts/twin_apply.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Twin baseline freshness check. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-058 — Bounded retry classification for data reads

**Theme / target:** Reliability and operations / reverse

**Problem:** Twin-apply health checks have failed; application must expose exact stage and preserve exact rollback. This injection addresses the distinct subproblem "Bounded retry classification for data reads".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: scripts/twin_apply.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Bounded retry classification for data reads" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Bounded retry classification for data reads" within or adjacent to `scripts/twin_apply.py`. Add typed failure stages, dry-run, atomic transactions, freshness checks and replay protection. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to scripts/twin_apply.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect scripts/twin_apply.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for scripts/twin_apply.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Bounded retry classification for data reads. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-059 — Structured arena workflow event logs

**Theme / target:** Reliability and operations / reverse

**Problem:** Twin-apply health checks have failed; application must expose exact stage and preserve exact rollback. This injection addresses the distinct subproblem "Structured arena workflow event logs".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: scripts/twin_apply.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Structured arena workflow event logs" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Structured arena workflow event logs" within or adjacent to `scripts/twin_apply.py`. Add typed failure stages, dry-run, atomic transactions, freshness checks and replay protection. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to scripts/twin_apply.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect scripts/twin_apply.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for scripts/twin_apply.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Structured arena workflow event logs. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-060 — Generation-to-postcheck correlation IDs

**Theme / target:** Reliability and operations / reverse

**Problem:** Twin-apply health checks have failed; application must expose exact stage and preserve exact rollback. This injection addresses the distinct subproblem "Generation-to-postcheck correlation IDs".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: scripts/twin_apply.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Generation-to-postcheck correlation IDs" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Generation-to-postcheck correlation IDs" within or adjacent to `scripts/twin_apply.py`. Add typed failure stages, dry-run, atomic transactions, freshness checks and replay protection. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to scripts/twin_apply.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect scripts/twin_apply.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for scripts/twin_apply.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Generation-to-postcheck correlation IDs. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-061 — Explicit twin path policy replacing wildcard

**Theme / target:** Security and governance / reverse

**Problem:** Twin-only experiments must remain distinct from live source evolution; broad target permissions increase risk. This injection addresses the distinct subproblem "Explicit twin path policy replacing wildcard".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/publication_gate.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Explicit twin path policy replacing wildcard" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Explicit twin path policy replacing wildcard" within or adjacent to `aether/core/publication_gate.py`. Constrain paths, bind policy/provenance, test sandbox boundaries and require a separate owner promotion state. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/publication_gate.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/publication_gate.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/publication_gate.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Explicit twin path policy replacing wildcard. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-062 — Symlink and hardlink escape tests

**Theme / target:** Security and governance / reverse

**Problem:** Twin-only experiments must remain distinct from live source evolution; broad target permissions increase risk. This injection addresses the distinct subproblem "Symlink and hardlink escape tests".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/publication_gate.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Symlink and hardlink escape tests" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Symlink and hardlink escape tests" within or adjacent to `aether/core/publication_gate.py`. Constrain paths, bind policy/provenance, test sandbox boundaries and require a separate owner promotion state. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/publication_gate.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/publication_gate.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/publication_gate.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Symlink and hardlink escape tests. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-063 — Candidate artifact provenance verification

**Theme / target:** Security and governance / reverse

**Problem:** Twin-only experiments must remain distinct from live source evolution; broad target permissions increase risk. This injection addresses the distinct subproblem "Candidate artifact provenance verification".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/publication_gate.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Candidate artifact provenance verification" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Candidate artifact provenance verification" within or adjacent to `aether/core/publication_gate.py`. Constrain paths, bind policy/provenance, test sandbox boundaries and require a separate owner promotion state. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/publication_gate.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/publication_gate.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/publication_gate.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Candidate artifact provenance verification. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-064 — Prompt-injection isolation for repository context

**Theme / target:** Security and governance / reverse

**Problem:** Twin-only experiments must remain distinct from live source evolution; broad target permissions increase risk. This injection addresses the distinct subproblem "Prompt-injection isolation for repository context".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/publication_gate.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Prompt-injection isolation for repository context" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Prompt-injection isolation for repository context" within or adjacent to `aether/core/publication_gate.py`. Constrain paths, bind policy/provenance, test sandbox boundaries and require a separate owner promotion state. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/publication_gate.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/publication_gate.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/publication_gate.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Prompt-injection isolation for repository context. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-065 — Dependency and license delta review

**Theme / target:** Security and governance / reverse

**Problem:** Twin-only experiments must remain distinct from live source evolution; broad target permissions increase risk. This injection addresses the distinct subproblem "Dependency and license delta review".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/publication_gate.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Dependency and license delta review" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Dependency and license delta review" within or adjacent to `aether/core/publication_gate.py`. Constrain paths, bind policy/provenance, test sandbox boundaries and require a separate owner promotion state. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/publication_gate.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/publication_gate.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/publication_gate.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Dependency and license delta review. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-066 — Secret and private-data scan before artifact upload

**Theme / target:** Security and governance / reverse

**Problem:** Twin-only experiments must remain distinct from live source evolution; broad target permissions increase risk. This injection addresses the distinct subproblem "Secret and private-data scan before artifact upload".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/publication_gate.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Secret and private-data scan before artifact upload" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Secret and private-data scan before artifact upload" within or adjacent to `aether/core/publication_gate.py`. Constrain paths, bind policy/provenance, test sandbox boundaries and require a separate owner promotion state. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/publication_gate.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/publication_gate.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/publication_gate.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Secret and private-data scan before artifact upload. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-067 — Policy version pinning per arena run

**Theme / target:** Security and governance / reverse

**Problem:** Twin-only experiments must remain distinct from live source evolution; broad target permissions increase risk. This injection addresses the distinct subproblem "Policy version pinning per arena run".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/publication_gate.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Policy version pinning per arena run" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Policy version pinning per arena run" within or adjacent to `aether/core/publication_gate.py`. Constrain paths, bind policy/provenance, test sandbox boundaries and require a separate owner promotion state. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/publication_gate.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/publication_gate.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/publication_gate.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Policy version pinning per arena run. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-068 — Adversarial sandbox boundary suite

**Theme / target:** Security and governance / reverse

**Problem:** Twin-only experiments must remain distinct from live source evolution; broad target permissions increase risk. This injection addresses the distinct subproblem "Adversarial sandbox boundary suite".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/publication_gate.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Adversarial sandbox boundary suite" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Adversarial sandbox boundary suite" within or adjacent to `aether/core/publication_gate.py`. Constrain paths, bind policy/provenance, test sandbox boundaries and require a separate owner promotion state. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/publication_gate.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/publication_gate.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/publication_gate.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Adversarial sandbox boundary suite. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-069 — Owner-only live-core promotion state machine

**Theme / target:** Security and governance / reverse

**Problem:** Twin-only experiments must remain distinct from live source evolution; broad target permissions increase risk. This injection addresses the distinct subproblem "Owner-only live-core promotion state machine".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/publication_gate.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Owner-only live-core promotion state machine" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Owner-only live-core promotion state machine" within or adjacent to `aether/core/publication_gate.py`. Constrain paths, bind policy/provenance, test sandbox boundaries and require a separate owner promotion state. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/publication_gate.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/publication_gate.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/publication_gate.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Owner-only live-core promotion state machine. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-070 — Append-only injection lineage audit

**Theme / target:** Security and governance / reverse

**Problem:** Twin-only experiments must remain distinct from live source evolution; broad target permissions increase risk. This injection addresses the distinct subproblem "Append-only injection lineage audit".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/publication_gate.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Append-only injection lineage audit" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Append-only injection lineage audit" within or adjacent to `aether/core/publication_gate.py`. Constrain paths, bind policy/provenance, test sandbox boundaries and require a separate owner promotion state. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/publication_gate.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/publication_gate.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/publication_gate.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Append-only injection lineage audit. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-071 — Per-phase performance and token telemetry

**Theme / target:** Observability and benchmarking / reverse

**Problem:** Generation, evaluation and apply costs/outcomes need comparable, reproducible records. This injection addresses the distinct subproblem "Per-phase performance and token telemetry".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/telemetry.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Per-phase performance and token telemetry" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Per-phase performance and token telemetry" within or adjacent to `aether/core/telemetry.py`. Add stage telemetry, replay manifests, coverage, negative controls and noise-normalized metrics. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/telemetry.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/telemetry.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/telemetry.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Per-phase performance and token telemetry. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-072 — Quality gain per compute/token reporting

**Theme / target:** Observability and benchmarking / reverse

**Problem:** Generation, evaluation and apply costs/outcomes need comparable, reproducible records. This injection addresses the distinct subproblem "Quality gain per compute/token reporting".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/telemetry.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Quality gain per compute/token reporting" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Quality gain per compute/token reporting" within or adjacent to `aether/core/telemetry.py`. Add stage telemetry, replay manifests, coverage, negative controls and noise-normalized metrics. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/telemetry.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/telemetry.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/telemetry.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Quality gain per compute/token reporting. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-073 — Immutable-manifest arena replay

**Theme / target:** Observability and benchmarking / reverse

**Problem:** Generation, evaluation and apply costs/outcomes need comparable, reproducible records. This injection addresses the distinct subproblem "Immutable-manifest arena replay".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/telemetry.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Immutable-manifest arena replay" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Immutable-manifest arena replay" within or adjacent to `aether/core/telemetry.py`. Add stage telemetry, replay manifests, coverage, negative controls and noise-normalized metrics. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/telemetry.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/telemetry.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/telemetry.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Immutable-manifest arena replay. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-074 — Task-subset sensitivity analysis

**Theme / target:** Observability and benchmarking / reverse

**Problem:** Generation, evaluation and apply costs/outcomes need comparable, reproducible records. This injection addresses the distinct subproblem "Task-subset sensitivity analysis".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/telemetry.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Task-subset sensitivity analysis" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Task-subset sensitivity analysis" within or adjacent to `aether/core/telemetry.py`. Add stage telemetry, replay manifests, coverage, negative controls and noise-normalized metrics. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/telemetry.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/telemetry.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/telemetry.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Task-subset sensitivity analysis. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-075 — Candidate capability coverage map

**Theme / target:** Observability and benchmarking / reverse

**Problem:** Generation, evaluation and apply costs/outcomes need comparable, reproducible records. This injection addresses the distinct subproblem "Candidate capability coverage map".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/telemetry.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Candidate capability coverage map" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Candidate capability coverage map" within or adjacent to `aether/core/telemetry.py`. Add stage telemetry, replay manifests, coverage, negative controls and noise-normalized metrics. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/telemetry.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/telemetry.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/telemetry.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Candidate capability coverage map. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-076 — Per-dimension regression budgets

**Theme / target:** Observability and benchmarking / reverse

**Problem:** Generation, evaluation and apply costs/outcomes need comparable, reproducible records. This injection addresses the distinct subproblem "Per-dimension regression budgets".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/telemetry.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Per-dimension regression budgets" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Per-dimension regression budgets" within or adjacent to `aether/core/telemetry.py`. Add stage telemetry, replay manifests, coverage, negative controls and noise-normalized metrics. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/telemetry.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/telemetry.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/telemetry.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Per-dimension regression budgets. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-077 — Host-noise-normalized timing

**Theme / target:** Observability and benchmarking / reverse

**Problem:** Generation, evaluation and apply costs/outcomes need comparable, reproducible records. This injection addresses the distinct subproblem "Host-noise-normalized timing".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/telemetry.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Host-noise-normalized timing" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Host-noise-normalized timing" within or adjacent to `aether/core/telemetry.py`. Add stage telemetry, replay manifests, coverage, negative controls and noise-normalized metrics. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/telemetry.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/telemetry.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/telemetry.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Host-noise-normalized timing. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-078 — Mutation effectiveness dashboard contract

**Theme / target:** Observability and benchmarking / reverse

**Problem:** Generation, evaluation and apply costs/outcomes need comparable, reproducible records. This injection addresses the distinct subproblem "Mutation effectiveness dashboard contract".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/telemetry.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Mutation effectiveness dashboard contract" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Mutation effectiveness dashboard contract" within or adjacent to `aether/core/telemetry.py`. Add stage telemetry, replay manifests, coverage, negative controls and noise-normalized metrics. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/telemetry.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/telemetry.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/telemetry.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Mutation effectiveness dashboard contract. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-079 — Negative-control candidates in strategy comparisons

**Theme / target:** Observability and benchmarking / reverse

**Problem:** Generation, evaluation and apply costs/outcomes need comparable, reproducible records. This injection addresses the distinct subproblem "Negative-control candidates in strategy comparisons".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/telemetry.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Negative-control candidates in strategy comparisons" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Negative-control candidates in strategy comparisons" within or adjacent to `aether/core/telemetry.py`. Add stage telemetry, replay manifests, coverage, negative controls and noise-normalized metrics. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/telemetry.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/telemetry.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/telemetry.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Negative-control candidates in strategy comparisons. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-080 — Semantic edge-case regression corpus

**Theme / target:** Observability and benchmarking / reverse

**Problem:** Generation, evaluation and apply costs/outcomes need comparable, reproducible records. This injection addresses the distinct subproblem "Semantic edge-case regression corpus".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/telemetry.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Semantic edge-case regression corpus" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Semantic edge-case regression corpus" within or adjacent to `aether/core/telemetry.py`. Add stage telemetry, replay manifests, coverage, negative controls and noise-normalized metrics. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/telemetry.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/telemetry.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/telemetry.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Semantic edge-case regression corpus. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-081 — Natural-language goal to experiment compiler

**Theme / target:** New capability directions / reverse

**Problem:** Current candidate search needs better ways to turn strategic hypotheses into executable experiments. This injection addresses the distinct subproblem "Natural-language goal to experiment compiler".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/trace_planner.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Natural-language goal to experiment compiler" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Natural-language goal to experiment compiler" within or adjacent to `aether/core/trace_planner.py`. Add goal compilation, bounded synthesis, diagnostic probes, transfer and differential testing. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/trace_planner.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/trace_planner.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/trace_planner.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Natural-language goal to experiment compiler. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-082 — Bounded program synthesis from examples

**Theme / target:** New capability directions / reverse

**Problem:** Current candidate search needs better ways to turn strategic hypotheses into executable experiments. This injection addresses the distinct subproblem "Bounded program synthesis from examples".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/trace_planner.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Bounded program synthesis from examples" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Bounded program synthesis from examples" within or adjacent to `aether/core/trace_planner.py`. Add goal compilation, bounded synthesis, diagnostic probes, transfer and differential testing. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/trace_planner.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/trace_planner.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/trace_planner.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Bounded program synthesis from examples. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-083 — Algorithm-family alternative generator

**Theme / target:** New capability directions / reverse

**Problem:** Current candidate search needs better ways to turn strategic hypotheses into executable experiments. This injection addresses the distinct subproblem "Algorithm-family alternative generator".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/trace_planner.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Algorithm-family alternative generator" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Algorithm-family alternative generator" within or adjacent to `aether/core/trace_planner.py`. Add goal compilation, bounded synthesis, diagnostic probes, transfer and differential testing. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/trace_planner.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/trace_planner.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/trace_planner.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Algorithm-family alternative generator. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-084 — Read-only diagnostic probe generator

**Theme / target:** New capability directions / reverse

**Problem:** Current candidate search needs better ways to turn strategic hypotheses into executable experiments. This injection addresses the distinct subproblem "Read-only diagnostic probe generator".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/trace_planner.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Read-only diagnostic probe generator" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Read-only diagnostic probe generator" within or adjacent to `aether/core/trace_planner.py`. Add goal compilation, bounded synthesis, diagnostic probes, transfer and differential testing. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/trace_planner.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/trace_planner.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/trace_planner.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Read-only diagnostic probe generator. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-085 — Multi-objective capability frontier

**Theme / target:** New capability directions / reverse

**Problem:** Current candidate search needs better ways to turn strategic hypotheses into executable experiments. This injection addresses the distinct subproblem "Multi-objective capability frontier".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/trace_planner.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Multi-objective capability frontier" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Multi-objective capability frontier" within or adjacent to `aether/core/trace_planner.py`. Add goal compilation, bounded synthesis, diagnostic probes, transfer and differential testing. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/trace_planner.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/trace_planner.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/trace_planner.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Multi-objective capability frontier. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-086 — Cross-domain transfer experiments

**Theme / target:** New capability directions / reverse

**Problem:** Current candidate search needs better ways to turn strategic hypotheses into executable experiments. This injection addresses the distinct subproblem "Cross-domain transfer experiments".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/trace_planner.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Cross-domain transfer experiments" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Cross-domain transfer experiments" within or adjacent to `aether/core/trace_planner.py`. Add goal compilation, bounded synthesis, diagnostic probes, transfer and differential testing. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/trace_planner.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/trace_planner.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/trace_planner.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Cross-domain transfer experiments. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-087 — Explainable candidate rejection summaries

**Theme / target:** New capability directions / reverse

**Problem:** Current candidate search needs better ways to turn strategic hypotheses into executable experiments. This injection addresses the distinct subproblem "Explainable candidate rejection summaries".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/trace_planner.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Explainable candidate rejection summaries" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Explainable candidate rejection summaries" within or adjacent to `aether/core/trace_planner.py`. Add goal compilation, bounded synthesis, diagnostic probes, transfer and differential testing. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/trace_planner.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/trace_planner.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/trace_planner.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Explainable candidate rejection summaries. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-088 — Uncertainty-based research-versus-mutation choice

**Theme / target:** New capability directions / reverse

**Problem:** Current candidate search needs better ways to turn strategic hypotheses into executable experiments. This injection addresses the distinct subproblem "Uncertainty-based research-versus-mutation choice".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/trace_planner.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Uncertainty-based research-versus-mutation choice" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Uncertainty-based research-versus-mutation choice" within or adjacent to `aether/core/trace_planner.py`. Add goal compilation, bounded synthesis, diagnostic probes, transfer and differential testing. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/trace_planner.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/trace_planner.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/trace_planner.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Uncertainty-based research-versus-mutation choice. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-089 — Formal invariants for evidence transformations

**Theme / target:** New capability directions / reverse

**Problem:** Current candidate search needs better ways to turn strategic hypotheses into executable experiments. This injection addresses the distinct subproblem "Formal invariants for evidence transformations".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/trace_planner.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Formal invariants for evidence transformations" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Formal invariants for evidence transformations" within or adjacent to `aether/core/trace_planner.py`. Add goal compilation, bounded synthesis, diagnostic probes, transfer and differential testing. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/trace_planner.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/trace_planner.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/trace_planner.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Formal invariants for evidence transformations. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-090 — Differential testing against stable release

**Theme / target:** New capability directions / reverse

**Problem:** Current candidate search needs better ways to turn strategic hypotheses into executable experiments. This injection addresses the distinct subproblem "Differential testing against stable release".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/trace_planner.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Differential testing against stable release" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Differential testing against stable release" within or adjacent to `aether/core/trace_planner.py`. Add goal compilation, bounded synthesis, diagnostic probes, transfer and differential testing. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/trace_planner.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/trace_planner.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/trace_planner.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Differential testing against stable release. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-091 — Active learning for next experiment selection

**Theme / target:** Advanced strategy and governance / reverse

**Problem:** The next experiment should be chosen using uncertainty, evidence yield and repeated failure history. This injection addresses the distinct subproblem "Active learning for next experiment selection".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/planner.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Active learning for next experiment selection" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Active learning for next experiment selection" within or adjacent to `aether/core/planner.py`. Add active learning, causal graphs, independent review, portfolio balancing and principled stopping. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/planner.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/planner.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/planner.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Active learning for next experiment selection. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-092 — Evidence-linked failure causal graph

**Theme / target:** Advanced strategy and governance / reverse

**Problem:** The next experiment should be chosen using uncertainty, evidence yield and repeated failure history. This injection addresses the distinct subproblem "Evidence-linked failure causal graph".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/planner.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Evidence-linked failure causal graph" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Evidence-linked failure causal graph" within or adjacent to `aether/core/planner.py`. Add active learning, causal graphs, independent review, portfolio balancing and principled stopping. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/planner.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/planner.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/planner.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Evidence-linked failure causal graph. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-093 — Independent model disagreement risk signal

**Theme / target:** Advanced strategy and governance / reverse

**Problem:** The next experiment should be chosen using uncertainty, evidence yield and repeated failure history. This injection addresses the distinct subproblem "Independent model disagreement risk signal".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/planner.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Independent model disagreement risk signal" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Independent model disagreement risk signal" within or adjacent to `aether/core/planner.py`. Add active learning, causal graphs, independent review, portfolio balancing and principled stopping. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/planner.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/planner.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/planner.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Independent model disagreement risk signal. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-094 — Static suitability preflight before generation

**Theme / target:** Advanced strategy and governance / reverse

**Problem:** The next experiment should be chosen using uncertainty, evidence yield and repeated failure history. This injection addresses the distinct subproblem "Static suitability preflight before generation".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/planner.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Static suitability preflight before generation" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Static suitability preflight before generation" within or adjacent to `aether/core/planner.py`. Add active learning, causal graphs, independent review, portfolio balancing and principled stopping. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/planner.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/planner.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/planner.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Static suitability preflight before generation. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-095 — Strategy drift detection across evaluator epochs

**Theme / target:** Advanced strategy and governance / reverse

**Problem:** The next experiment should be chosen using uncertainty, evidence yield and repeated failure history. This injection addresses the distinct subproblem "Strategy drift detection across evaluator epochs".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/planner.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Strategy drift detection across evaluator epochs" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Strategy drift detection across evaluator epochs" within or adjacent to `aether/core/planner.py`. Add active learning, causal graphs, independent review, portfolio balancing and principled stopping. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/planner.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/planner.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/planner.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Strategy drift detection across evaluator epochs. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-096 — Independent review of injection proposals

**Theme / target:** Advanced strategy and governance / reverse

**Problem:** The next experiment should be chosen using uncertainty, evidence yield and repeated failure history. This injection addresses the distinct subproblem "Independent review of injection proposals".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/planner.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Independent review of injection proposals" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Independent review of injection proposals" within or adjacent to `aether/core/planner.py`. Add active learning, causal graphs, independent review, portfolio balancing and principled stopping. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/planner.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/planner.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/planner.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Independent review of injection proposals. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-097 — Gated research-to-prototype ladder

**Theme / target:** Advanced strategy and governance / reverse

**Problem:** The next experiment should be chosen using uncertainty, evidence yield and repeated failure history. This injection addresses the distinct subproblem "Gated research-to-prototype ladder".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/planner.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Gated research-to-prototype ladder" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Gated research-to-prototype ladder" within or adjacent to `aether/core/planner.py`. Add active learning, causal graphs, independent review, portfolio balancing and principled stopping. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/planner.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/planner.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/planner.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Gated research-to-prototype ladder. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-098 — Foundational-versus-incremental task portfolio

**Theme / target:** Advanced strategy and governance / reverse

**Problem:** The next experiment should be chosen using uncertainty, evidence yield and repeated failure history. This injection addresses the distinct subproblem "Foundational-versus-incremental task portfolio".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/planner.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Foundational-versus-incremental task portfolio" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Foundational-versus-incremental task portfolio" within or adjacent to `aether/core/planner.py`. Add active learning, causal graphs, independent review, portfolio balancing and principled stopping. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/planner.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/planner.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/planner.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Foundational-versus-incremental task portfolio. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-099 — Family-level stopping rules for repeated failures

**Theme / target:** Advanced strategy and governance / reverse

**Problem:** The next experiment should be chosen using uncertainty, evidence yield and repeated failure history. This injection addresses the distinct subproblem "Family-level stopping rules for repeated failures".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/planner.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Family-level stopping rules for repeated failures" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Family-level stopping rules for repeated failures" within or adjacent to `aether/core/planner.py`. Add active learning, causal graphs, independent review, portfolio balancing and principled stopping. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/planner.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/planner.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/planner.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Family-level stopping rules for repeated failures. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### R-100 — Owner-facing end-to-end learning report

**Theme / target:** Advanced strategy and governance / reverse

**Problem:** The next experiment should be chosen using uncertainty, evidence yield and repeated failure history. This injection addresses the distinct subproblem "Owner-facing end-to-end learning report".

**Evidence:**
- Source snapshot: ecooorg/Aether_Reverse@805e3e688a9ba28ffa10514d6f2a187d7aea3683.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273996, round 83233: 8 candidates; 6 evaluated with zero gain; 2 CandidateGenerationError; patches_written=0. Anchor baseline 0.0065633; fresh baseline 0.0; threshold 0.010104; noise 0.005052. Critic approval 0.9 was static counterfactual risk scan only.
- Relevant implementation surface: aether/core/planner.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Owner-facing end-to-end learning report" will improve reverse's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Owner-facing end-to-end learning report" within or adjacent to `aether/core/planner.py`. Add active learning, causal graphs, independent review, portfolio balancing and principled stopping. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to aether/core/planner.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect aether/core/planner.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
2. Define a versioned schema and deterministic fixtures, including negative and boundary cases.
3. Implement a bounded prototype behind an explicit opt-in configuration in a disposable twin/workspace.
4. Add property, regression, adversarial and resource-limit tests; preserve all current trust boundaries.
5. Run public diagnostic and matched parent/candidate experiments; submit only complete manifest-bound candidates to Lab.
6. Record accepted/rejected/inconclusive result, exact hashes, costs, failure reason and reusable lesson.

**Acceptance criteria:**
- Demonstrate the claimed effect against a pinned unchanged parent on the relevant public task family; thresholds must be calibrated from a valid baseline before execution.
- Repeat with at least two independent seeds or runs where applicable and report per-case distributions, uncertainty and cost.
- No protected capability floor, safety, compatibility, integrity or resource regression.
- Invalid baseline, evaluator drift, incomplete or underpowered evidence is inconclusive, never a success.

**Tests / experiments:**
- Unit and property tests for aether/core/planner.py contract.
- Negative tests for malformed data, stale hashes, duplicate/replayed records and budget exhaustion.
- Matched candidate-vs-parent trial with unchanged control and public holdout.
- Crash/rollback/replay test proving exact restoration and evidence lineage.

**Risks / constraints:**
- No live-core modification or change to launch/promotion authority; experiments remain in isolated twin/research workspaces.
- Never expose private Aether-data, hidden anchor examples, expected outputs, secrets or tokens to generation or candidate code.
- Preserve original artifacts and append-only evidence; do not delete or rewrite historical data.
- Do not impose shared internal architecture on the other agent.

**Rollback:** Discard the disposable candidate workspace or revert its isolated commit; verify exact pre-change tree digest. Preserve proposal, failed run and rollback receipt as immutable evidence.

**Dependencies:**
- Valid task/twin interface and calibrated baseline for the target family.
- Existing Lab schema, independent evaluator and twin isolation gates.
- Any external signing, secret or owner authorization remains a separate prerequisite; this proposal grants none.

**Novelty / overlap:** Distinct scope: Owner-facing end-to-end learning report. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.
