# SEI-GENESIS-2026-12-21-TEST01 — Strategic Evolution Injection Package

- **Target:** genesis
- **Prepared:** 2026-12-21
- **Items:** 100/100
- **Source revisions:** ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df; ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba
- **Latest arena evidence:** Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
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

### G-001 — Diagnose zero-quality baseline before search

**Theme / target:** Baseline and task validity / genesis

**Problem:** The latest arena baseline_quality is 0.0, making mutation comparisons uninformative until task and evaluator validity are established. This injection addresses the distinct subproblem "Diagnose zero-quality baseline before search".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: scripts/native_arena.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Diagnose zero-quality baseline before search" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Diagnose zero-quality baseline before search" within or adjacent to `scripts/native_arena.py`. Add reference calibration, task contract checks, per-case diagnostics and explicit invalid-baseline states. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to scripts/native_arena.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect scripts/native_arena.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for scripts/native_arena.py contract.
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

**Novelty / overlap:** Distinct scope: Diagnose zero-quality baseline before search. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=5, evidence_strength=4, feasibility=4, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-002 — Per-task execution and scoring diagnostics

**Theme / target:** Baseline and task validity / genesis

**Problem:** The latest arena baseline_quality is 0.0, making mutation comparisons uninformative until task and evaluator validity are established. This injection addresses the distinct subproblem "Per-task execution and scoring diagnostics".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: scripts/native_arena.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Per-task execution and scoring diagnostics" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Per-task execution and scoring diagnostics" within or adjacent to `scripts/native_arena.py`. Add reference calibration, task contract checks, per-case diagnostics and explicit invalid-baseline states. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to scripts/native_arena.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect scripts/native_arena.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for scripts/native_arena.py contract.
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

**Novelty / overlap:** Distinct scope: Per-task execution and scoring diagnostics. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=5, evidence_strength=4, feasibility=4, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-003 — Reference-solution calibration suite

**Theme / target:** Baseline and task validity / genesis

**Problem:** The latest arena baseline_quality is 0.0, making mutation comparisons uninformative until task and evaluator validity are established. This injection addresses the distinct subproblem "Reference-solution calibration suite".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: scripts/native_arena.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Reference-solution calibration suite" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Reference-solution calibration suite" within or adjacent to `scripts/native_arena.py`. Add reference calibration, task contract checks, per-case diagnostics and explicit invalid-baseline states. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to scripts/native_arena.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect scripts/native_arena.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for scripts/native_arena.py contract.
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

**Novelty / overlap:** Distinct scope: Reference-solution calibration suite. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=5, evidence_strength=4, feasibility=4, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-004 — Twin API and importability contract check

**Theme / target:** Baseline and task validity / genesis

**Problem:** The latest arena baseline_quality is 0.0, making mutation comparisons uninformative until task and evaluator validity are established. This injection addresses the distinct subproblem "Twin API and importability contract check".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: scripts/native_arena.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Twin API and importability contract check" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Twin API and importability contract check" within or adjacent to `scripts/native_arena.py`. Add reference calibration, task contract checks, per-case diagnostics and explicit invalid-baseline states. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to scripts/native_arena.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect scripts/native_arena.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for scripts/native_arena.py contract.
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

**Novelty / overlap:** Distinct scope: Twin API and importability contract check. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=5, evidence_strength=4, feasibility=4, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-005 — Baseline-invalid versus candidate-rejected statuses

**Theme / target:** Baseline and task validity / genesis

**Problem:** The latest arena baseline_quality is 0.0, making mutation comparisons uninformative until task and evaluator validity are established. This injection addresses the distinct subproblem "Baseline-invalid versus candidate-rejected statuses".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: scripts/native_arena.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Baseline-invalid versus candidate-rejected statuses" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Baseline-invalid versus candidate-rejected statuses" within or adjacent to `scripts/native_arena.py`. Add reference calibration, task contract checks, per-case diagnostics and explicit invalid-baseline states. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to scripts/native_arena.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect scripts/native_arena.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for scripts/native_arena.py contract.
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

**Novelty / overlap:** Distinct scope: Baseline-invalid versus candidate-rejected statuses. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=5, evidence_strength=4, feasibility=4, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-006 — Task-family score coverage matrix

**Theme / target:** Baseline and task validity / genesis

**Problem:** The latest arena baseline_quality is 0.0, making mutation comparisons uninformative until task and evaluator validity are established. This injection addresses the distinct subproblem "Task-family score coverage matrix".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: scripts/native_arena.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Task-family score coverage matrix" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Task-family score coverage matrix" within or adjacent to `scripts/native_arena.py`. Add reference calibration, task contract checks, per-case diagnostics and explicit invalid-baseline states. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to scripts/native_arena.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect scripts/native_arena.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for scripts/native_arena.py contract.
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

**Novelty / overlap:** Distinct scope: Task-family score coverage matrix. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=5, evidence_strength=4, feasibility=4, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-007 — Evaluator mutation testing

**Theme / target:** Baseline and task validity / genesis

**Problem:** The latest arena baseline_quality is 0.0, making mutation comparisons uninformative until task and evaluator validity are established. This injection addresses the distinct subproblem "Evaluator mutation testing".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: scripts/native_arena.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Evaluator mutation testing" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Evaluator mutation testing" within or adjacent to `scripts/native_arena.py`. Add reference calibration, task contract checks, per-case diagnostics and explicit invalid-baseline states. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to scripts/native_arena.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect scripts/native_arena.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for scripts/native_arena.py contract.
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

**Novelty / overlap:** Distinct scope: Evaluator mutation testing. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=5, evidence_strength=4, feasibility=4, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-008 — Task-suite compatibility fingerprints

**Theme / target:** Baseline and task validity / genesis

**Problem:** The latest arena baseline_quality is 0.0, making mutation comparisons uninformative until task and evaluator validity are established. This injection addresses the distinct subproblem "Task-suite compatibility fingerprints".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: scripts/native_arena.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Task-suite compatibility fingerprints" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Task-suite compatibility fingerprints" within or adjacent to `scripts/native_arena.py`. Add reference calibration, task contract checks, per-case diagnostics and explicit invalid-baseline states. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to scripts/native_arena.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect scripts/native_arena.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for scripts/native_arena.py contract.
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

**Novelty / overlap:** Distinct scope: Task-suite compatibility fingerprints. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=5, evidence_strength=4, feasibility=4, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-009 — Per-case score distributions and uncertainty

**Theme / target:** Baseline and task validity / genesis

**Problem:** The latest arena baseline_quality is 0.0, making mutation comparisons uninformative until task and evaluator validity are established. This injection addresses the distinct subproblem "Per-case score distributions and uncertainty".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: scripts/native_arena.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Per-case score distributions and uncertainty" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Per-case score distributions and uncertainty" within or adjacent to `scripts/native_arena.py`. Add reference calibration, task contract checks, per-case diagnostics and explicit invalid-baseline states. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to scripts/native_arena.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect scripts/native_arena.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for scripts/native_arena.py contract.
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

**Novelty / overlap:** Distinct scope: Per-case score distributions and uncertainty. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=5, evidence_strength=4, feasibility=4, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-010 — Unchanged-parent and known-reference controls

**Theme / target:** Baseline and task validity / genesis

**Problem:** The latest arena baseline_quality is 0.0, making mutation comparisons uninformative until task and evaluator validity are established. This injection addresses the distinct subproblem "Unchanged-parent and known-reference controls".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: scripts/native_arena.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Unchanged-parent and known-reference controls" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Unchanged-parent and known-reference controls" within or adjacent to `scripts/native_arena.py`. Add reference calibration, task contract checks, per-case diagnostics and explicit invalid-baseline states. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to scripts/native_arena.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect scripts/native_arena.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for scripts/native_arena.py contract.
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

**Novelty / overlap:** Distinct scope: Unchanged-parent and known-reference controls. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=5, evidence_strength=4, feasibility=4, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-011 — Typed AST mutation operators beyond integer literals

**Theme / target:** Mutation and synthesis / genesis

**Problem:** Latest candidates were +/-1 integer-literal mutations and yielded no meaningful gain. This injection addresses the distinct subproblem "Typed AST mutation operators beyond integer literals".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/mutations.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Typed AST mutation operators beyond integer literals" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Typed AST mutation operators beyond integer literals" within or adjacent to `src/aether_genesis/mutations.py`. Expand to typed AST transformations, algorithm templates, grammar search and counterexample-guided synthesis. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/mutations.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/mutations.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/mutations.py contract.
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

**Novelty / overlap:** Distinct scope: Typed AST mutation operators beyond integer literals. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-012 — Semantics-preserving refactoring operators

**Theme / target:** Mutation and synthesis / genesis

**Problem:** Latest candidates were +/-1 integer-literal mutations and yielded no meaningful gain. This injection addresses the distinct subproblem "Semantics-preserving refactoring operators".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/mutations.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Semantics-preserving refactoring operators" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Semantics-preserving refactoring operators" within or adjacent to `src/aether_genesis/mutations.py`. Expand to typed AST transformations, algorithm templates, grammar search and counterexample-guided synthesis. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/mutations.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/mutations.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/mutations.py contract.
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

**Novelty / overlap:** Distinct scope: Semantics-preserving refactoring operators. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-013 — Algorithm-family synthesis templates

**Theme / target:** Mutation and synthesis / genesis

**Problem:** Latest candidates were +/-1 integer-literal mutations and yielded no meaningful gain. This injection addresses the distinct subproblem "Algorithm-family synthesis templates".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/mutations.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Algorithm-family synthesis templates" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Algorithm-family synthesis templates" within or adjacent to `src/aether_genesis/mutations.py`. Expand to typed AST transformations, algorithm templates, grammar search and counterexample-guided synthesis. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/mutations.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/mutations.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/mutations.py contract.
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

**Novelty / overlap:** Distinct scope: Algorithm-family synthesis templates. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-014 — Counterexample-guided candidate refinement

**Theme / target:** Mutation and synthesis / genesis

**Problem:** Latest candidates were +/-1 integer-literal mutations and yielded no meaningful gain. This injection addresses the distinct subproblem "Counterexample-guided candidate refinement".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/mutations.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Counterexample-guided candidate refinement" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Counterexample-guided candidate refinement" within or adjacent to `src/aether_genesis/mutations.py`. Expand to typed AST transformations, algorithm templates, grammar search and counterexample-guided synthesis. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/mutations.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/mutations.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/mutations.py contract.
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

**Novelty / overlap:** Distinct scope: Counterexample-guided candidate refinement. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-015 — Multi-step edit plans with invariants

**Theme / target:** Mutation and synthesis / genesis

**Problem:** Latest candidates were +/-1 integer-literal mutations and yielded no meaningful gain. This injection addresses the distinct subproblem "Multi-step edit plans with invariants".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/mutations.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Multi-step edit plans with invariants" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Multi-step edit plans with invariants" within or adjacent to `src/aether_genesis/mutations.py`. Expand to typed AST transformations, algorithm templates, grammar search and counterexample-guided synthesis. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/mutations.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/mutations.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/mutations.py contract.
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

**Novelty / overlap:** Distinct scope: Multi-step edit plans with invariants. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-016 — Atomic multi-file candidate trees

**Theme / target:** Mutation and synthesis / genesis

**Problem:** Latest candidates were +/-1 integer-literal mutations and yielded no meaningful gain. This injection addresses the distinct subproblem "Atomic multi-file candidate trees".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/mutations.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Atomic multi-file candidate trees" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Atomic multi-file candidate trees" within or adjacent to `src/aether_genesis/mutations.py`. Expand to typed AST transformations, algorithm templates, grammar search and counterexample-guided synthesis. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/mutations.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/mutations.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/mutations.py contract.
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

**Novelty / overlap:** Distinct scope: Atomic multi-file candidate trees. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-017 — Verified declarative skill composition

**Theme / target:** Mutation and synthesis / genesis

**Problem:** Latest candidates were +/-1 integer-literal mutations and yielded no meaningful gain. This injection addresses the distinct subproblem "Verified declarative skill composition".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/mutations.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Verified declarative skill composition" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Verified declarative skill composition" within or adjacent to `src/aether_genesis/mutations.py`. Expand to typed AST transformations, algorithm templates, grammar search and counterexample-guided synthesis. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/mutations.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/mutations.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/mutations.py contract.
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

**Novelty / overlap:** Distinct scope: Verified declarative skill composition. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-018 — Grammar-guided bounded program search

**Theme / target:** Mutation and synthesis / genesis

**Problem:** Latest candidates were +/-1 integer-literal mutations and yielded no meaningful gain. This injection addresses the distinct subproblem "Grammar-guided bounded program search".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/mutations.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Grammar-guided bounded program search" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Grammar-guided bounded program search" within or adjacent to `src/aether_genesis/mutations.py`. Expand to typed AST transformations, algorithm templates, grammar search and counterexample-guided synthesis. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/mutations.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/mutations.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/mutations.py contract.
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

**Novelty / overlap:** Distinct scope: Grammar-guided bounded program search. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-019 — Candidate minimization and delta debugging

**Theme / target:** Mutation and synthesis / genesis

**Problem:** Latest candidates were +/-1 integer-literal mutations and yielded no meaningful gain. This injection addresses the distinct subproblem "Candidate minimization and delta debugging".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/mutations.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Candidate minimization and delta debugging" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Candidate minimization and delta debugging" within or adjacent to `src/aether_genesis/mutations.py`. Expand to typed AST transformations, algorithm templates, grammar search and counterexample-guided synthesis. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/mutations.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/mutations.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/mutations.py contract.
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

**Novelty / overlap:** Distinct scope: Candidate minimization and delta debugging. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-020 — Mutation precondition/postcondition contracts

**Theme / target:** Mutation and synthesis / genesis

**Problem:** Latest candidates were +/-1 integer-literal mutations and yielded no meaningful gain. This injection addresses the distinct subproblem "Mutation precondition/postcondition contracts".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/mutations.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Mutation precondition/postcondition contracts" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Mutation precondition/postcondition contracts" within or adjacent to `src/aether_genesis/mutations.py`. Expand to typed AST transformations, algorithm templates, grammar search and counterexample-guided synthesis. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/mutations.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/mutations.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/mutations.py contract.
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

**Novelty / overlap:** Distinct scope: Mutation precondition/postcondition contracts. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-021 — Causal failure memory by task family

**Theme / target:** Learning and meta-learning / genesis

**Problem:** Strategy outcomes exist, but priors, uncertainty and negative lessons need stronger calibration. This injection addresses the distinct subproblem "Causal failure memory by task family".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/meta_learning.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Causal failure memory by task family" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Causal failure memory by task family" within or adjacent to `src/aether_genesis/meta_learning.py`. Add matched-seed comparisons, family-scoped priors, uncertainty and robust negative-result retrieval. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/meta_learning.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/meta_learning.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/meta_learning.py contract.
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

**Novelty / overlap:** Distinct scope: Causal failure memory by task family. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-022 — Matched-seed strategy comparisons with intervals

**Theme / target:** Learning and meta-learning / genesis

**Problem:** Strategy outcomes exist, but priors, uncertainty and negative lessons need stronger calibration. This injection addresses the distinct subproblem "Matched-seed strategy comparisons with intervals".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/meta_learning.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Matched-seed strategy comparisons with intervals" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Matched-seed strategy comparisons with intervals" within or adjacent to `src/aether_genesis/meta_learning.py`. Add matched-seed comparisons, family-scoped priors, uncertainty and robust negative-result retrieval. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/meta_learning.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/meta_learning.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/meta_learning.py contract.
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

**Novelty / overlap:** Distinct scope: Matched-seed strategy comparisons with intervals. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-023 — Task-family-specific strategy priors

**Theme / target:** Learning and meta-learning / genesis

**Problem:** Strategy outcomes exist, but priors, uncertainty and negative lessons need stronger calibration. This injection addresses the distinct subproblem "Task-family-specific strategy priors".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/meta_learning.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Task-family-specific strategy priors" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Task-family-specific strategy priors" within or adjacent to `src/aether_genesis/meta_learning.py`. Add matched-seed comparisons, family-scoped priors, uncertainty and robust negative-result retrieval. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/meta_learning.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/meta_learning.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/meta_learning.py contract.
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

**Novelty / overlap:** Distinct scope: Task-family-specific strategy priors. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-024 — Bayesian adaptive budget allocation study

**Theme / target:** Learning and meta-learning / genesis

**Problem:** Strategy outcomes exist, but priors, uncertainty and negative lessons need stronger calibration. This injection addresses the distinct subproblem "Bayesian adaptive budget allocation study".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/meta_learning.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Bayesian adaptive budget allocation study" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Bayesian adaptive budget allocation study" within or adjacent to `src/aether_genesis/meta_learning.py`. Add matched-seed comparisons, family-scoped priors, uncertainty and robust negative-result retrieval. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/meta_learning.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/meta_learning.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/meta_learning.py contract.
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

**Novelty / overlap:** Distinct scope: Bayesian adaptive budget allocation study. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-025 — Meta-learning mutation operator selection

**Theme / target:** Learning and meta-learning / genesis

**Problem:** Strategy outcomes exist, but priors, uncertainty and negative lessons need stronger calibration. This injection addresses the distinct subproblem "Meta-learning mutation operator selection".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/meta_learning.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Meta-learning mutation operator selection" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Meta-learning mutation operator selection" within or adjacent to `src/aether_genesis/meta_learning.py`. Add matched-seed comparisons, family-scoped priors, uncertainty and robust negative-result retrieval. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/meta_learning.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/meta_learning.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/meta_learning.py contract.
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

**Novelty / overlap:** Distinct scope: Meta-learning mutation operator selection. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-026 — Negative-result retention and retrieval

**Theme / target:** Learning and meta-learning / genesis

**Problem:** Strategy outcomes exist, but priors, uncertainty and negative lessons need stronger calibration. This injection addresses the distinct subproblem "Negative-result retention and retrieval".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/meta_learning.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Negative-result retention and retrieval" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Negative-result retention and retrieval" within or adjacent to `src/aether_genesis/meta_learning.py`. Add matched-seed comparisons, family-scoped priors, uncertainty and robust negative-result retrieval. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/meta_learning.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/meta_learning.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/meta_learning.py contract.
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

**Novelty / overlap:** Distinct scope: Negative-result retention and retrieval. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-027 — Transfer-gap prediction before skill reuse

**Theme / target:** Learning and meta-learning / genesis

**Problem:** Strategy outcomes exist, but priors, uncertainty and negative lessons need stronger calibration. This injection addresses the distinct subproblem "Transfer-gap prediction before skill reuse".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/meta_learning.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Transfer-gap prediction before skill reuse" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Transfer-gap prediction before skill reuse" within or adjacent to `src/aether_genesis/meta_learning.py`. Add matched-seed comparisons, family-scoped priors, uncertainty and robust negative-result retrieval. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/meta_learning.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/meta_learning.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/meta_learning.py contract.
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

**Novelty / overlap:** Distinct scope: Transfer-gap prediction before skill reuse. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-028 — Counterexample-guided skill composition search

**Theme / target:** Learning and meta-learning / genesis

**Problem:** Strategy outcomes exist, but priors, uncertainty and negative lessons need stronger calibration. This injection addresses the distinct subproblem "Counterexample-guided skill composition search".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/meta_learning.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Counterexample-guided skill composition search" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Counterexample-guided skill composition search" within or adjacent to `src/aether_genesis/meta_learning.py`. Add matched-seed comparisons, family-scoped priors, uncertainty and robust negative-result retrieval. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/meta_learning.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/meta_learning.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/meta_learning.py contract.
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

**Novelty / overlap:** Distinct scope: Counterexample-guided skill composition search. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-029 — Lesson confidence and staleness management

**Theme / target:** Learning and meta-learning / genesis

**Problem:** Strategy outcomes exist, but priors, uncertainty and negative lessons need stronger calibration. This injection addresses the distinct subproblem "Lesson confidence and staleness management".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/meta_learning.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Lesson confidence and staleness management" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Lesson confidence and staleness management" within or adjacent to `src/aether_genesis/meta_learning.py`. Add matched-seed comparisons, family-scoped priors, uncertainty and robust negative-result retrieval. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/meta_learning.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/meta_learning.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/meta_learning.py contract.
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

**Novelty / overlap:** Distinct scope: Lesson confidence and staleness management. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-030 — Meta-learning calibration benchmark

**Theme / target:** Learning and meta-learning / genesis

**Problem:** Strategy outcomes exist, but priors, uncertainty and negative lessons need stronger calibration. This injection addresses the distinct subproblem "Meta-learning calibration benchmark".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/meta_learning.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Meta-learning calibration benchmark" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Meta-learning calibration benchmark" within or adjacent to `src/aether_genesis/meta_learning.py`. Add matched-seed comparisons, family-scoped priors, uncertainty and robust negative-result retrieval. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/meta_learning.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/meta_learning.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/meta_learning.py contract.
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

**Novelty / overlap:** Distinct scope: Meta-learning calibration benchmark. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-031 — Repeated-seed candidate evaluation

**Theme / target:** Evaluation robustness and generalization / genesis

**Problem:** A single tiny quality delta is insufficient to establish generalization or robustness. This injection addresses the distinct subproblem "Repeated-seed candidate evaluation".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evaluation.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Repeated-seed candidate evaluation" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Repeated-seed candidate evaluation" within or adjacent to `src/aether_genesis/evaluation.py`. Use repeated seeds, holdout discipline, metamorphic checks, difficulty strata and confidence-aware floors. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evaluation.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evaluation.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evaluation.py contract.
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

**Novelty / overlap:** Distinct scope: Repeated-seed candidate evaluation. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-032 — Holdout non-leakage enforcement

**Theme / target:** Evaluation robustness and generalization / genesis

**Problem:** A single tiny quality delta is insufficient to establish generalization or robustness. This injection addresses the distinct subproblem "Holdout non-leakage enforcement".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evaluation.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Holdout non-leakage enforcement" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Holdout non-leakage enforcement" within or adjacent to `src/aether_genesis/evaluation.py`. Use repeated seeds, holdout discipline, metamorphic checks, difficulty strata and confidence-aware floors. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evaluation.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evaluation.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evaluation.py contract.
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

**Novelty / overlap:** Distinct scope: Holdout non-leakage enforcement. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-033 — Metamorphic task evaluator tests

**Theme / target:** Evaluation robustness and generalization / genesis

**Problem:** A single tiny quality delta is insufficient to establish generalization or robustness. This injection addresses the distinct subproblem "Metamorphic task evaluator tests".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evaluation.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Metamorphic task evaluator tests" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Metamorphic task evaluator tests" within or adjacent to `src/aether_genesis/evaluation.py`. Use repeated seeds, holdout discipline, metamorphic checks, difficulty strata and confidence-aware floors. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evaluation.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evaluation.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evaluation.py contract.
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

**Novelty / overlap:** Distinct scope: Metamorphic task evaluator tests. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-034 — Task difficulty stratification

**Theme / target:** Evaluation robustness and generalization / genesis

**Problem:** A single tiny quality delta is insufficient to establish generalization or robustness. This injection addresses the distinct subproblem "Task difficulty stratification".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evaluation.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Task difficulty stratification" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Task difficulty stratification" within or adjacent to `src/aether_genesis/evaluation.py`. Use repeated seeds, holdout discipline, metamorphic checks, difficulty strata and confidence-aware floors. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evaluation.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evaluation.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evaluation.py contract.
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

**Novelty / overlap:** Distinct scope: Task difficulty stratification. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-035 — Adversarial robustness suite per family

**Theme / target:** Evaluation robustness and generalization / genesis

**Problem:** A single tiny quality delta is insufficient to establish generalization or robustness. This injection addresses the distinct subproblem "Adversarial robustness suite per family".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evaluation.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Adversarial robustness suite per family" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Adversarial robustness suite per family" within or adjacent to `src/aether_genesis/evaluation.py`. Use repeated seeds, holdout discipline, metamorphic checks, difficulty strata and confidence-aware floors. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evaluation.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evaluation.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evaluation.py contract.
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

**Novelty / overlap:** Distinct scope: Adversarial robustness suite per family. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-036 — Differential evaluation against pinned references

**Theme / target:** Evaluation robustness and generalization / genesis

**Problem:** A single tiny quality delta is insufficient to establish generalization or robustness. This injection addresses the distinct subproblem "Differential evaluation against pinned references".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evaluation.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Differential evaluation against pinned references" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Differential evaluation against pinned references" within or adjacent to `src/aether_genesis/evaluation.py`. Use repeated seeds, holdout discipline, metamorphic checks, difficulty strata and confidence-aware floors. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evaluation.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evaluation.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evaluation.py contract.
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

**Novelty / overlap:** Distinct scope: Differential evaluation against pinned references. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-037 — Independent evaluator agreement audit

**Theme / target:** Evaluation robustness and generalization / genesis

**Problem:** A single tiny quality delta is insufficient to establish generalization or robustness. This injection addresses the distinct subproblem "Independent evaluator agreement audit".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evaluation.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Independent evaluator agreement audit" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Independent evaluator agreement audit" within or adjacent to `src/aether_genesis/evaluation.py`. Use repeated seeds, holdout discipline, metamorphic checks, difficulty strata and confidence-aware floors. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evaluation.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evaluation.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evaluation.py contract.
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

**Novelty / overlap:** Distinct scope: Independent evaluator agreement audit. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-038 — Confidence-aware acceptance thresholds

**Theme / target:** Evaluation robustness and generalization / genesis

**Problem:** A single tiny quality delta is insufficient to establish generalization or robustness. This injection addresses the distinct subproblem "Confidence-aware acceptance thresholds".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evaluation.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Confidence-aware acceptance thresholds" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Confidence-aware acceptance thresholds" within or adjacent to `src/aether_genesis/evaluation.py`. Use repeated seeds, holdout discipline, metamorphic checks, difficulty strata and confidence-aware floors. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evaluation.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evaluation.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evaluation.py contract.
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

**Novelty / overlap:** Distinct scope: Confidence-aware acceptance thresholds. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-039 — Robustness-efficiency Pareto frontier

**Theme / target:** Evaluation robustness and generalization / genesis

**Problem:** A single tiny quality delta is insufficient to establish generalization or robustness. This injection addresses the distinct subproblem "Robustness-efficiency Pareto frontier".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evaluation.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Robustness-efficiency Pareto frontier" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Robustness-efficiency Pareto frontier" within or adjacent to `src/aether_genesis/evaluation.py`. Use repeated seeds, holdout discipline, metamorphic checks, difficulty strata and confidence-aware floors. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evaluation.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evaluation.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evaluation.py contract.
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

**Novelty / overlap:** Distinct scope: Robustness-efficiency Pareto frontier. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-040 — Evaluator-version migration replay

**Theme / target:** Evaluation robustness and generalization / genesis

**Problem:** A single tiny quality delta is insufficient to establish generalization or robustness. This injection addresses the distinct subproblem "Evaluator-version migration replay".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evaluation.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Evaluator-version migration replay" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Evaluator-version migration replay" within or adjacent to `src/aether_genesis/evaluation.py`. Use repeated seeds, holdout discipline, metamorphic checks, difficulty strata and confidence-aware floors. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evaluation.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evaluation.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evaluation.py contract.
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

**Novelty / overlap:** Distinct scope: Evaluator-version migration replay. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-041 — Signed external evidence checkpoints

**Theme / target:** Evidence and artifact integrity / genesis

**Problem:** Hash-linked evidence provides integrity but local checkpoints are not independently signed or anchored. This injection addresses the distinct subproblem "Signed external evidence checkpoints".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evidence.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Signed external evidence checkpoints" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Signed external evidence checkpoints" within or adjacent to `src/aether_genesis/evidence.py`. Add append-only lifecycle events, signed checkpoints, lineage verification and non-destructive repair. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evidence.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evidence.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evidence.py contract.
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

**Novelty / overlap:** Distinct scope: Signed external evidence checkpoints. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-042 — Append-only injection lifecycle events

**Theme / target:** Evidence and artifact integrity / genesis

**Problem:** Hash-linked evidence provides integrity but local checkpoints are not independently signed or anchored. This injection addresses the distinct subproblem "Append-only injection lifecycle events".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evidence.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Append-only injection lifecycle events" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Append-only injection lifecycle events" within or adjacent to `src/aether_genesis/evidence.py`. Add append-only lifecycle events, signed checkpoints, lineage verification and non-destructive repair. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evidence.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evidence.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evidence.py contract.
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

**Novelty / overlap:** Distinct scope: Append-only injection lifecycle events. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-043 — Artifact retention manifest and integrity audit

**Theme / target:** Evidence and artifact integrity / genesis

**Problem:** Hash-linked evidence provides integrity but local checkpoints are not independently signed or anchored. This injection addresses the distinct subproblem "Artifact retention manifest and integrity audit".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evidence.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Artifact retention manifest and integrity audit" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Artifact retention manifest and integrity audit" within or adjacent to `src/aether_genesis/evidence.py`. Add append-only lifecycle events, signed checkpoints, lineage verification and non-destructive repair. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evidence.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evidence.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evidence.py contract.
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

**Novelty / overlap:** Distinct scope: Artifact retention manifest and integrity audit. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-044 — Atomic artifact writes and crash recovery

**Theme / target:** Evidence and artifact integrity / genesis

**Problem:** Hash-linked evidence provides integrity but local checkpoints are not independently signed or anchored. This injection addresses the distinct subproblem "Atomic artifact writes and crash recovery".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evidence.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Atomic artifact writes and crash recovery" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Atomic artifact writes and crash recovery" within or adjacent to `src/aether_genesis/evidence.py`. Add append-only lifecycle events, signed checkpoints, lineage verification and non-destructive repair. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evidence.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evidence.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evidence.py contract.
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

**Novelty / overlap:** Distinct scope: Atomic artifact writes and crash recovery. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-045 — Evidence schema migration compatibility matrix

**Theme / target:** Evidence and artifact integrity / genesis

**Problem:** Hash-linked evidence provides integrity but local checkpoints are not independently signed or anchored. This injection addresses the distinct subproblem "Evidence schema migration compatibility matrix".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evidence.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Evidence schema migration compatibility matrix" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Evidence schema migration compatibility matrix" within or adjacent to `src/aether_genesis/evidence.py`. Add append-only lifecycle events, signed checkpoints, lineage verification and non-destructive repair. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evidence.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evidence.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evidence.py contract.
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

**Novelty / overlap:** Distinct scope: Evidence schema migration compatibility matrix. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-046 — Ledger-to-registry consistency checker

**Theme / target:** Evidence and artifact integrity / genesis

**Problem:** Hash-linked evidence provides integrity but local checkpoints are not independently signed or anchored. This injection addresses the distinct subproblem "Ledger-to-registry consistency checker".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evidence.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Ledger-to-registry consistency checker" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Ledger-to-registry consistency checker" within or adjacent to `src/aether_genesis/evidence.py`. Add append-only lifecycle events, signed checkpoints, lineage verification and non-destructive repair. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evidence.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evidence.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evidence.py contract.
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

**Novelty / overlap:** Distinct scope: Ledger-to-registry consistency checker. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-047 — Candidate lineage graph integrity validation

**Theme / target:** Evidence and artifact integrity / genesis

**Problem:** Hash-linked evidence provides integrity but local checkpoints are not independently signed or anchored. This injection addresses the distinct subproblem "Candidate lineage graph integrity validation".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evidence.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Candidate lineage graph integrity validation" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Candidate lineage graph integrity validation" within or adjacent to `src/aether_genesis/evidence.py`. Add append-only lifecycle events, signed checkpoints, lineage verification and non-destructive repair. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evidence.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evidence.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evidence.py contract.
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

**Novelty / overlap:** Distinct scope: Candidate lineage graph integrity validation. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-048 — Strategy experiment provenance bundle

**Theme / target:** Evidence and artifact integrity / genesis

**Problem:** Hash-linked evidence provides integrity but local checkpoints are not independently signed or anchored. This injection addresses the distinct subproblem "Strategy experiment provenance bundle".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evidence.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Strategy experiment provenance bundle" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Strategy experiment provenance bundle" within or adjacent to `src/aether_genesis/evidence.py`. Add append-only lifecycle events, signed checkpoints, lineage verification and non-destructive repair. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evidence.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evidence.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evidence.py contract.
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

**Novelty / overlap:** Distinct scope: Strategy experiment provenance bundle. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-049 — Privacy-safe evidence export

**Theme / target:** Evidence and artifact integrity / genesis

**Problem:** Hash-linked evidence provides integrity but local checkpoints are not independently signed or anchored. This injection addresses the distinct subproblem "Privacy-safe evidence export".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evidence.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Privacy-safe evidence export" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Privacy-safe evidence export" within or adjacent to `src/aether_genesis/evidence.py`. Add append-only lifecycle events, signed checkpoints, lineage verification and non-destructive repair. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evidence.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evidence.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evidence.py contract.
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

**Novelty / overlap:** Distinct scope: Privacy-safe evidence export. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-050 — Non-destructive evidence repair workflow

**Theme / target:** Evidence and artifact integrity / genesis

**Problem:** Hash-linked evidence provides integrity but local checkpoints are not independently signed or anchored. This injection addresses the distinct subproblem "Non-destructive evidence repair workflow".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evidence.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Non-destructive evidence repair workflow" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Non-destructive evidence repair workflow" within or adjacent to `src/aether_genesis/evidence.py`. Add append-only lifecycle events, signed checkpoints, lineage verification and non-destructive repair. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evidence.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evidence.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evidence.py contract.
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

**Novelty / overlap:** Distinct scope: Non-destructive evidence repair workflow. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-051 — External sandbox attestation for candidate workers

**Theme / target:** Sandbox and security / genesis

**Problem:** The local runner is explicitly not a full security boundary for hostile candidates. This injection addresses the distinct subproblem "External sandbox attestation for candidate workers".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/sandbox.py.

**Hypothesis:** A bounded, independently evaluated implementation of "External sandbox attestation for candidate workers" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "External sandbox attestation for candidate workers" within or adjacent to `src/aether_genesis/sandbox.py`. Require external worker attestation, escape tests, network verification, resource cleanup and credential isolation. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/sandbox.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/sandbox.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/sandbox.py contract.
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

**Novelty / overlap:** Distinct scope: External sandbox attestation for candidate workers. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-052 — Adversarial filesystem escape suite

**Theme / target:** Sandbox and security / genesis

**Problem:** The local runner is explicitly not a full security boundary for hostile candidates. This injection addresses the distinct subproblem "Adversarial filesystem escape suite".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/sandbox.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Adversarial filesystem escape suite" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Adversarial filesystem escape suite" within or adjacent to `src/aether_genesis/sandbox.py`. Require external worker attestation, escape tests, network verification, resource cleanup and credential isolation. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/sandbox.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/sandbox.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/sandbox.py contract.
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

**Novelty / overlap:** Distinct scope: Adversarial filesystem escape suite. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-053 — Runtime network isolation verification

**Theme / target:** Sandbox and security / genesis

**Problem:** The local runner is explicitly not a full security boundary for hostile candidates. This injection addresses the distinct subproblem "Runtime network isolation verification".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/sandbox.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Runtime network isolation verification" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Runtime network isolation verification" within or adjacent to `src/aether_genesis/sandbox.py`. Require external worker attestation, escape tests, network verification, resource cleanup and credential isolation. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/sandbox.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/sandbox.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/sandbox.py contract.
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

**Novelty / overlap:** Distinct scope: Runtime network isolation verification. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-054 — Resource exhaustion and worker cleanup tests

**Theme / target:** Sandbox and security / genesis

**Problem:** The local runner is explicitly not a full security boundary for hostile candidates. This injection addresses the distinct subproblem "Resource exhaustion and worker cleanup tests".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/sandbox.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Resource exhaustion and worker cleanup tests" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Resource exhaustion and worker cleanup tests" within or adjacent to `src/aether_genesis/sandbox.py`. Require external worker attestation, escape tests, network verification, resource cleanup and credential isolation. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/sandbox.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/sandbox.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/sandbox.py contract.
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

**Novelty / overlap:** Distinct scope: Resource exhaustion and worker cleanup tests. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-055 — Credential separation across trust zones

**Theme / target:** Sandbox and security / genesis

**Problem:** The local runner is explicitly not a full security boundary for hostile candidates. This injection addresses the distinct subproblem "Credential separation across trust zones".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/sandbox.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Credential separation across trust zones" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Credential separation across trust zones" within or adjacent to `src/aether_genesis/sandbox.py`. Require external worker attestation, escape tests, network verification, resource cleanup and credential isolation. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/sandbox.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/sandbox.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/sandbox.py contract.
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

**Novelty / overlap:** Distinct scope: Credential separation across trust zones. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-056 — Prompt/context injection corpus for model adapters

**Theme / target:** Sandbox and security / genesis

**Problem:** The local runner is explicitly not a full security boundary for hostile candidates. This injection addresses the distinct subproblem "Prompt/context injection corpus for model adapters".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/sandbox.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Prompt/context injection corpus for model adapters" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Prompt/context injection corpus for model adapters" within or adjacent to `src/aether_genesis/sandbox.py`. Require external worker attestation, escape tests, network verification, resource cleanup and credential isolation. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/sandbox.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/sandbox.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/sandbox.py contract.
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

**Novelty / overlap:** Distinct scope: Prompt/context injection corpus for model adapters. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-057 — Injection package signature and integrity verification

**Theme / target:** Sandbox and security / genesis

**Problem:** The local runner is explicitly not a full security boundary for hostile candidates. This injection addresses the distinct subproblem "Injection package signature and integrity verification".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/sandbox.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Injection package signature and integrity verification" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Injection package signature and integrity verification" within or adjacent to `src/aether_genesis/sandbox.py`. Require external worker attestation, escape tests, network verification, resource cleanup and credential isolation. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/sandbox.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/sandbox.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/sandbox.py contract.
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

**Novelty / overlap:** Distinct scope: Injection package signature and integrity verification. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-058 — Proposal-to-experiment policy boundary tests

**Theme / target:** Sandbox and security / genesis

**Problem:** The local runner is explicitly not a full security boundary for hostile candidates. This injection addresses the distinct subproblem "Proposal-to-experiment policy boundary tests".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/sandbox.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Proposal-to-experiment policy boundary tests" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Proposal-to-experiment policy boundary tests" within or adjacent to `src/aether_genesis/sandbox.py`. Require external worker attestation, escape tests, network verification, resource cleanup and credential isolation. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/sandbox.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/sandbox.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/sandbox.py contract.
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

**Novelty / overlap:** Distinct scope: Proposal-to-experiment policy boundary tests. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-059 — Candidate dependency and SBOM policy

**Theme / target:** Sandbox and security / genesis

**Problem:** The local runner is explicitly not a full security boundary for hostile candidates. This injection addresses the distinct subproblem "Candidate dependency and SBOM policy".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/sandbox.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Candidate dependency and SBOM policy" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Candidate dependency and SBOM policy" within or adjacent to `src/aether_genesis/sandbox.py`. Require external worker attestation, escape tests, network verification, resource cleanup and credential isolation. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/sandbox.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/sandbox.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/sandbox.py contract.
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

**Novelty / overlap:** Distinct scope: Candidate dependency and SBOM policy. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-060 — Deterministic redaction for diagnostics

**Theme / target:** Sandbox and security / genesis

**Problem:** The local runner is explicitly not a full security boundary for hostile candidates. This injection addresses the distinct subproblem "Deterministic redaction for diagnostics".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/sandbox.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Deterministic redaction for diagnostics" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Deterministic redaction for diagnostics" within or adjacent to `src/aether_genesis/sandbox.py`. Require external worker attestation, escape tests, network verification, resource cleanup and credential isolation. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/sandbox.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/sandbox.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/sandbox.py contract.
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

**Novelty / overlap:** Distinct scope: Deterministic redaction for diagnostics. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-061 — Behavioral descriptors for MAP-Elites

**Theme / target:** Search diversity and population / genesis

**Problem:** Population search risks syntactic novelty and premature convergence. This injection addresses the distinct subproblem "Behavioral descriptors for MAP-Elites".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evolution.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Behavioral descriptors for MAP-Elites" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Behavioral descriptors for MAP-Elites" within or adjacent to `src/aether_genesis/evolution.py`. Add behavioral descriptors, islands, Pareto selection and saturation-aware exploration. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evolution.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evolution.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evolution.py contract.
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

**Novelty / overlap:** Distinct scope: Behavioral descriptors for MAP-Elites. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-062 — Novelty metric over behavior not source text

**Theme / target:** Search diversity and population / genesis

**Problem:** Population search risks syntactic novelty and premature convergence. This injection addresses the distinct subproblem "Novelty metric over behavior not source text".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evolution.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Novelty metric over behavior not source text" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Novelty metric over behavior not source text" within or adjacent to `src/aether_genesis/evolution.py`. Add behavioral descriptors, islands, Pareto selection and saturation-aware exploration. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evolution.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evolution.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evolution.py contract.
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

**Novelty / overlap:** Distinct scope: Novelty metric over behavior not source text. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-063 — Island populations with bounded migration

**Theme / target:** Search diversity and population / genesis

**Problem:** Population search risks syntactic novelty and premature convergence. This injection addresses the distinct subproblem "Island populations with bounded migration".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evolution.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Island populations with bounded migration" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Island populations with bounded migration" within or adjacent to `src/aether_genesis/evolution.py`. Add behavioral descriptors, islands, Pareto selection and saturation-aware exploration. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evolution.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evolution.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evolution.py contract.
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

**Novelty / overlap:** Distinct scope: Island populations with bounded migration. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-064 — Pareto-based parent selection

**Theme / target:** Search diversity and population / genesis

**Problem:** Population search risks syntactic novelty and premature convergence. This injection addresses the distinct subproblem "Pareto-based parent selection".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evolution.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Pareto-based parent selection" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Pareto-based parent selection" within or adjacent to `src/aether_genesis/evolution.py`. Add behavioral descriptors, islands, Pareto selection and saturation-aware exploration. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evolution.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evolution.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evolution.py contract.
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

**Novelty / overlap:** Distinct scope: Pareto-based parent selection. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-065 — Adaptive exploration from archive saturation

**Theme / target:** Search diversity and population / genesis

**Problem:** Population search risks syntactic novelty and premature convergence. This injection addresses the distinct subproblem "Adaptive exploration from archive saturation".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evolution.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Adaptive exploration from archive saturation" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Adaptive exploration from archive saturation" within or adjacent to `src/aether_genesis/evolution.py`. Add behavioral descriptors, islands, Pareto selection and saturation-aware exploration. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evolution.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evolution.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evolution.py contract.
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

**Novelty / overlap:** Distinct scope: Adaptive exploration from archive saturation. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-066 — Lineage-aware mutation depth control

**Theme / target:** Search diversity and population / genesis

**Problem:** Population search risks syntactic novelty and premature convergence. This injection addresses the distinct subproblem "Lineage-aware mutation depth control".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evolution.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Lineage-aware mutation depth control" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Lineage-aware mutation depth control" within or adjacent to `src/aether_genesis/evolution.py`. Add behavioral descriptors, islands, Pareto selection and saturation-aware exploration. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evolution.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evolution.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evolution.py contract.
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

**Novelty / overlap:** Distinct scope: Lineage-aware mutation depth control. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-067 — Diversity-aware archive capacity policy

**Theme / target:** Search diversity and population / genesis

**Problem:** Population search risks syntactic novelty and premature convergence. This injection addresses the distinct subproblem "Diversity-aware archive capacity policy".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evolution.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Diversity-aware archive capacity policy" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Diversity-aware archive capacity policy" within or adjacent to `src/aether_genesis/evolution.py`. Add behavioral descriptors, islands, Pareto selection and saturation-aware exploration. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evolution.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evolution.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evolution.py contract.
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

**Novelty / overlap:** Distinct scope: Diversity-aware archive capacity policy. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-068 — Multi-parent recombination for declarative skills

**Theme / target:** Search diversity and population / genesis

**Problem:** Population search risks syntactic novelty and premature convergence. This injection addresses the distinct subproblem "Multi-parent recombination for declarative skills".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evolution.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Multi-parent recombination for declarative skills" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Multi-parent recombination for declarative skills" within or adjacent to `src/aether_genesis/evolution.py`. Add behavioral descriptors, islands, Pareto selection and saturation-aware exploration. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evolution.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evolution.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evolution.py contract.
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

**Novelty / overlap:** Distinct scope: Multi-parent recombination for declarative skills. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-069 — Novelty-quality benchmark landscapes

**Theme / target:** Search diversity and population / genesis

**Problem:** Population search risks syntactic novelty and premature convergence. This injection addresses the distinct subproblem "Novelty-quality benchmark landscapes".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evolution.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Novelty-quality benchmark landscapes" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Novelty-quality benchmark landscapes" within or adjacent to `src/aether_genesis/evolution.py`. Add behavioral descriptors, islands, Pareto selection and saturation-aware exploration. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evolution.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evolution.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evolution.py contract.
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

**Novelty / overlap:** Distinct scope: Novelty-quality benchmark landscapes. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-070 — Diversity-aware experiment budget allocation

**Theme / target:** Search diversity and population / genesis

**Problem:** Population search risks syntactic novelty and premature convergence. This injection addresses the distinct subproblem "Diversity-aware experiment budget allocation".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/evolution.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Diversity-aware experiment budget allocation" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Diversity-aware experiment budget allocation" within or adjacent to `src/aether_genesis/evolution.py`. Add behavioral descriptors, islands, Pareto selection and saturation-aware exploration. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/evolution.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/evolution.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/evolution.py contract.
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

**Novelty / overlap:** Distinct scope: Diversity-aware experiment budget allocation. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-071 — Research goal prioritization by information gain

**Theme / target:** Planning and research loop / genesis

**Problem:** Research proposals need stronger evidence grading, deduplication and measurable experiment decomposition. This injection addresses the distinct subproblem "Research goal prioritization by information gain".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/research.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Research goal prioritization by information gain" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Research goal prioritization by information gain" within or adjacent to `src/aether_genesis/research.py`. Prioritize by information gain, compile goal DAGs, compare hypotheses and trace proposals to outcomes. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/research.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/research.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/research.py contract.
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

**Novelty / overlap:** Distinct scope: Research goal prioritization by information gain. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-072 — Goal decomposition into experiment DAGs

**Theme / target:** Planning and research loop / genesis

**Problem:** Research proposals need stronger evidence grading, deduplication and measurable experiment decomposition. This injection addresses the distinct subproblem "Goal decomposition into experiment DAGs".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/research.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Goal decomposition into experiment DAGs" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Goal decomposition into experiment DAGs" within or adjacent to `src/aether_genesis/research.py`. Prioritize by information gain, compile goal DAGs, compare hypotheses and trace proposals to outcomes. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/research.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/research.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/research.py contract.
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

**Novelty / overlap:** Distinct scope: Goal decomposition into experiment DAGs. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-073 — Competing-hypothesis discrimination probes

**Theme / target:** Planning and research loop / genesis

**Problem:** Research proposals need stronger evidence grading, deduplication and measurable experiment decomposition. This injection addresses the distinct subproblem "Competing-hypothesis discrimination probes".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/research.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Competing-hypothesis discrimination probes" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Competing-hypothesis discrimination probes" within or adjacent to `src/aether_genesis/research.py`. Prioritize by information gain, compile goal DAGs, compare hypotheses and trace proposals to outcomes. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/research.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/research.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/research.py contract.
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

**Novelty / overlap:** Distinct scope: Competing-hypothesis discrimination probes. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-074 — Evidence grading for model research proposals

**Theme / target:** Planning and research loop / genesis

**Problem:** Research proposals need stronger evidence grading, deduplication and measurable experiment decomposition. This injection addresses the distinct subproblem "Evidence grading for model research proposals".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/research.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Evidence grading for model research proposals" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Evidence grading for model research proposals" within or adjacent to `src/aether_genesis/research.py`. Prioritize by information gain, compile goal DAGs, compare hypotheses and trace proposals to outcomes. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/research.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/research.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/research.py contract.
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

**Novelty / overlap:** Distinct scope: Evidence grading for model research proposals. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-075 — Proposal-to-experiment traceability

**Theme / target:** Planning and research loop / genesis

**Problem:** Research proposals need stronger evidence grading, deduplication and measurable experiment decomposition. This injection addresses the distinct subproblem "Proposal-to-experiment traceability".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/research.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Proposal-to-experiment traceability" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Proposal-to-experiment traceability" within or adjacent to `src/aether_genesis/research.py`. Prioritize by information gain, compile goal DAGs, compare hypotheses and trace proposals to outcomes. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/research.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/research.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/research.py contract.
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

**Novelty / overlap:** Distinct scope: Proposal-to-experiment traceability. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-076 — Duplicate detection across proposal history

**Theme / target:** Planning and research loop / genesis

**Problem:** Research proposals need stronger evidence grading, deduplication and measurable experiment decomposition. This injection addresses the distinct subproblem "Duplicate detection across proposal history".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/research.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Duplicate detection across proposal history" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Duplicate detection across proposal history" within or adjacent to `src/aether_genesis/research.py`. Prioritize by information gain, compile goal DAGs, compare hypotheses and trace proposals to outcomes. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/research.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/research.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/research.py contract.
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

**Novelty / overlap:** Distinct scope: Duplicate detection across proposal history. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-077 — Research budget accounting by hypothesis family

**Theme / target:** Planning and research loop / genesis

**Problem:** Research proposals need stronger evidence grading, deduplication and measurable experiment decomposition. This injection addresses the distinct subproblem "Research budget accounting by hypothesis family".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/research.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Research budget accounting by hypothesis family" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Research budget accounting by hypothesis family" within or adjacent to `src/aether_genesis/research.py`. Prioritize by information gain, compile goal DAGs, compare hypotheses and trace proposals to outcomes. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/research.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/research.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/research.py contract.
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

**Novelty / overlap:** Distinct scope: Research budget accounting by hypothesis family. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-078 — No-action decision calibration

**Theme / target:** Planning and research loop / genesis

**Problem:** Research proposals need stronger evidence grading, deduplication and measurable experiment decomposition. This injection addresses the distinct subproblem "No-action decision calibration".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/research.py.

**Hypothesis:** A bounded, independently evaluated implementation of "No-action decision calibration" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "No-action decision calibration" within or adjacent to `src/aether_genesis/research.py`. Prioritize by information gain, compile goal DAGs, compare hypotheses and trace proposals to outcomes. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/research.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/research.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/research.py contract.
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

**Novelty / overlap:** Distinct scope: No-action decision calibration. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-079 — External research evidence freshness records

**Theme / target:** Planning and research loop / genesis

**Problem:** Research proposals need stronger evidence grading, deduplication and measurable experiment decomposition. This injection addresses the distinct subproblem "External research evidence freshness records".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/research.py.

**Hypothesis:** A bounded, independently evaluated implementation of "External research evidence freshness records" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "External research evidence freshness records" within or adjacent to `src/aether_genesis/research.py`. Prioritize by information gain, compile goal DAGs, compare hypotheses and trace proposals to outcomes. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/research.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/research.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/research.py contract.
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

**Novelty / overlap:** Distinct scope: External research evidence freshness records. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-080 — Gated research-to-prototype ladder

**Theme / target:** Planning and research loop / genesis

**Problem:** Research proposals need stronger evidence grading, deduplication and measurable experiment decomposition. This injection addresses the distinct subproblem "Gated research-to-prototype ladder".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/research.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Gated research-to-prototype ladder" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Gated research-to-prototype ladder" within or adjacent to `src/aether_genesis/research.py`. Prioritize by information gain, compile goal DAGs, compare hypotheses and trace proposals to outcomes. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/research.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/research.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/research.py contract.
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

### G-081 — Typed collection operators for declarative skills

**Theme / target:** Capability and transfer expansion / genesis

**Problem:** Declarative skills are intentionally limited and transfer evidence remains narrow. This injection addresses the distinct subproblem "Typed collection operators for declarative skills".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/skill_learning.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Typed collection operators for declarative skills" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Typed collection operators for declarative skills" within or adjacent to `src/aether_genesis/skill_learning.py`. Extend typed primitives, composition, abstraction induction and distribution-shift evaluation. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/skill_learning.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/skill_learning.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/skill_learning.py contract.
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

**Novelty / overlap:** Distinct scope: Typed collection operators for declarative skills. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-082 — Compositional generalization benchmark

**Theme / target:** Capability and transfer expansion / genesis

**Problem:** Declarative skills are intentionally limited and transfer evidence remains narrow. This injection addresses the distinct subproblem "Compositional generalization benchmark".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/skill_learning.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Compositional generalization benchmark" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Compositional generalization benchmark" within or adjacent to `src/aether_genesis/skill_learning.py`. Extend typed primitives, composition, abstraction induction and distribution-shift evaluation. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/skill_learning.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/skill_learning.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/skill_learning.py contract.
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

**Novelty / overlap:** Distinct scope: Compositional generalization benchmark. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-083 — Abstraction induction from verified examples

**Theme / target:** Capability and transfer expansion / genesis

**Problem:** Declarative skills are intentionally limited and transfer evidence remains narrow. This injection addresses the distinct subproblem "Abstraction induction from verified examples".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/skill_learning.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Abstraction induction from verified examples" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Abstraction induction from verified examples" within or adjacent to `src/aether_genesis/skill_learning.py`. Extend typed primitives, composition, abstraction induction and distribution-shift evaluation. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/skill_learning.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/skill_learning.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/skill_learning.py contract.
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

**Novelty / overlap:** Distinct scope: Abstraction induction from verified examples. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-084 — Uncertainty-aware skill applicability

**Theme / target:** Capability and transfer expansion / genesis

**Problem:** Declarative skills are intentionally limited and transfer evidence remains narrow. This injection addresses the distinct subproblem "Uncertainty-aware skill applicability".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/skill_learning.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Uncertainty-aware skill applicability" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Uncertainty-aware skill applicability" within or adjacent to `src/aether_genesis/skill_learning.py`. Extend typed primitives, composition, abstraction induction and distribution-shift evaluation. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/skill_learning.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/skill_learning.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/skill_learning.py contract.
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

**Novelty / overlap:** Distinct scope: Uncertainty-aware skill applicability. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-085 — Skill composition provenance and proof trace

**Theme / target:** Capability and transfer expansion / genesis

**Problem:** Declarative skills are intentionally limited and transfer evidence remains narrow. This injection addresses the distinct subproblem "Skill composition provenance and proof trace".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/skill_learning.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Skill composition provenance and proof trace" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Skill composition provenance and proof trace" within or adjacent to `src/aether_genesis/skill_learning.py`. Extend typed primitives, composition, abstraction induction and distribution-shift evaluation. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/skill_learning.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/skill_learning.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/skill_learning.py contract.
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

**Novelty / overlap:** Distinct scope: Skill composition provenance and proof trace. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-086 — Skill retention under curriculum expansion

**Theme / target:** Capability and transfer expansion / genesis

**Problem:** Declarative skills are intentionally limited and transfer evidence remains narrow. This injection addresses the distinct subproblem "Skill retention under curriculum expansion".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/skill_learning.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Skill retention under curriculum expansion" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Skill retention under curriculum expansion" within or adjacent to `src/aether_genesis/skill_learning.py`. Extend typed primitives, composition, abstraction induction and distribution-shift evaluation. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/skill_learning.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/skill_learning.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/skill_learning.py contract.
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

**Novelty / overlap:** Distinct scope: Skill retention under curriculum expansion. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-087 — Task-family discovery from residual error clusters

**Theme / target:** Capability and transfer expansion / genesis

**Problem:** Declarative skills are intentionally limited and transfer evidence remains narrow. This injection addresses the distinct subproblem "Task-family discovery from residual error clusters".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/skill_learning.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Task-family discovery from residual error clusters" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Task-family discovery from residual error clusters" within or adjacent to `src/aether_genesis/skill_learning.py`. Extend typed primitives, composition, abstraction induction and distribution-shift evaluation. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/skill_learning.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/skill_learning.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/skill_learning.py contract.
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

**Novelty / overlap:** Distinct scope: Task-family discovery from residual error clusters. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-088 — Measurable capability ontology

**Theme / target:** Capability and transfer expansion / genesis

**Problem:** Declarative skills are intentionally limited and transfer evidence remains narrow. This injection addresses the distinct subproblem "Measurable capability ontology".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/skill_learning.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Measurable capability ontology" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Measurable capability ontology" within or adjacent to `src/aether_genesis/skill_learning.py`. Extend typed primitives, composition, abstraction induction and distribution-shift evaluation. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/skill_learning.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/skill_learning.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/skill_learning.py contract.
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

**Novelty / overlap:** Distinct scope: Measurable capability ontology. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-089 — Prerequisite-aware transfer curriculum

**Theme / target:** Capability and transfer expansion / genesis

**Problem:** Declarative skills are intentionally limited and transfer evidence remains narrow. This injection addresses the distinct subproblem "Prerequisite-aware transfer curriculum".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/skill_learning.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Prerequisite-aware transfer curriculum" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Prerequisite-aware transfer curriculum" within or adjacent to `src/aether_genesis/skill_learning.py`. Extend typed primitives, composition, abstraction induction and distribution-shift evaluation. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/skill_learning.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/skill_learning.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/skill_learning.py contract.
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

**Novelty / overlap:** Distinct scope: Prerequisite-aware transfer curriculum. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-090 — Cross-domain transfer under distribution shift

**Theme / target:** Capability and transfer expansion / genesis

**Problem:** Declarative skills are intentionally limited and transfer evidence remains narrow. This injection addresses the distinct subproblem "Cross-domain transfer under distribution shift".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: src/aether_genesis/skill_learning.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Cross-domain transfer under distribution shift" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Cross-domain transfer under distribution shift" within or adjacent to `src/aether_genesis/skill_learning.py`. Extend typed primitives, composition, abstraction induction and distribution-shift evaluation. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

**Alternatives:**
- A smaller deterministic implementation confined to src/aether_genesis/skill_learning.py; prefer the proposed design when a controlled comparison shows better coverage or information yield.
- Defer implementation and run read-only diagnosis first if the required baseline, evaluator or interface contract is not valid.

**Implementation steps:**
1. Inspect src/aether_genesis/skill_learning.py, its callers and tests at the pinned revision; document the current contract and any overlap with existing code.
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
- Unit and property tests for src/aether_genesis/skill_learning.py contract.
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

**Novelty / overlap:** Distinct scope: Cross-domain transfer under distribution shift. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-091 — Typed workflow failure classification for twin apply

**Theme / target:** Operations and resilience / genesis

**Problem:** Twin-apply health checks have failed; workflow failures need exact diagnosis and crash-safe recovery. This injection addresses the distinct subproblem "Typed workflow failure classification for twin apply".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: scripts/twin_apply.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Typed workflow failure classification for twin apply" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Typed workflow failure classification for twin apply" within or adjacent to `scripts/twin_apply.py`. Add typed failure classification, dry-run, idempotent receipts, atomic apply and deterministic replay. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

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

**Novelty / overlap:** Distinct scope: Typed workflow failure classification for twin apply. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-092 — Twin apply dry-run and precondition report

**Theme / target:** Operations and resilience / genesis

**Problem:** Twin-apply health checks have failed; workflow failures need exact diagnosis and crash-safe recovery. This injection addresses the distinct subproblem "Twin apply dry-run and precondition report".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: scripts/twin_apply.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Twin apply dry-run and precondition report" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Twin apply dry-run and precondition report" within or adjacent to `scripts/twin_apply.py`. Add typed failure classification, dry-run, idempotent receipts, atomic apply and deterministic replay. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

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

**Novelty / overlap:** Distinct scope: Twin apply dry-run and precondition report. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-093 — Idempotent twin patch receipts

**Theme / target:** Operations and resilience / genesis

**Problem:** Twin-apply health checks have failed; workflow failures need exact diagnosis and crash-safe recovery. This injection addresses the distinct subproblem "Idempotent twin patch receipts".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: scripts/twin_apply.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Idempotent twin patch receipts" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Idempotent twin patch receipts" within or adjacent to `scripts/twin_apply.py`. Add typed failure classification, dry-run, idempotent receipts, atomic apply and deterministic replay. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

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

**Novelty / overlap:** Distinct scope: Idempotent twin patch receipts. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-094 — Crash-safe atomic twin materialization

**Theme / target:** Operations and resilience / genesis

**Problem:** Twin-apply health checks have failed; workflow failures need exact diagnosis and crash-safe recovery. This injection addresses the distinct subproblem "Crash-safe atomic twin materialization".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: scripts/twin_apply.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Crash-safe atomic twin materialization" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Crash-safe atomic twin materialization" within or adjacent to `scripts/twin_apply.py`. Add typed failure classification, dry-run, idempotent receipts, atomic apply and deterministic replay. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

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

**Novelty / overlap:** Distinct scope: Crash-safe atomic twin materialization. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-095 — Postcheck receipt reconciliation

**Theme / target:** Operations and resilience / genesis

**Problem:** Twin-apply health checks have failed; workflow failures need exact diagnosis and crash-safe recovery. This injection addresses the distinct subproblem "Postcheck receipt reconciliation".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: scripts/twin_apply.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Postcheck receipt reconciliation" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Postcheck receipt reconciliation" within or adjacent to `scripts/twin_apply.py`. Add typed failure classification, dry-run, idempotent receipts, atomic apply and deterministic replay. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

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

**Novelty / overlap:** Distinct scope: Postcheck receipt reconciliation. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-096 — Bounded retry and circuit breaker for evidence reads

**Theme / target:** Operations and resilience / genesis

**Problem:** Twin-apply health checks have failed; workflow failures need exact diagnosis and crash-safe recovery. This injection addresses the distinct subproblem "Bounded retry and circuit breaker for evidence reads".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: scripts/twin_apply.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Bounded retry and circuit breaker for evidence reads" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Bounded retry and circuit breaker for evidence reads" within or adjacent to `scripts/twin_apply.py`. Add typed failure classification, dry-run, idempotent receipts, atomic apply and deterministic replay. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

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

**Novelty / overlap:** Distinct scope: Bounded retry and circuit breaker for evidence reads. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-097 — Rootless worker runtime attestation

**Theme / target:** Operations and resilience / genesis

**Problem:** Twin-apply health checks have failed; workflow failures need exact diagnosis and crash-safe recovery. This injection addresses the distinct subproblem "Rootless worker runtime attestation".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: scripts/twin_apply.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Rootless worker runtime attestation" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Rootless worker runtime attestation" within or adjacent to `scripts/twin_apply.py`. Add typed failure classification, dry-run, idempotent receipts, atomic apply and deterministic replay. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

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

**Novelty / overlap:** Distinct scope: Rootless worker runtime attestation. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-098 — Deterministic workflow replay fixtures

**Theme / target:** Operations and resilience / genesis

**Problem:** Twin-apply health checks have failed; workflow failures need exact diagnosis and crash-safe recovery. This injection addresses the distinct subproblem "Deterministic workflow replay fixtures".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: scripts/twin_apply.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Deterministic workflow replay fixtures" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Deterministic workflow replay fixtures" within or adjacent to `scripts/twin_apply.py`. Add typed failure classification, dry-run, idempotent receipts, atomic apply and deterministic replay. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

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

**Novelty / overlap:** Distinct scope: Deterministic workflow replay fixtures. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-099 — Ledger and artifact corruption recovery drill

**Theme / target:** Operations and resilience / genesis

**Problem:** Twin-apply health checks have failed; workflow failures need exact diagnosis and crash-safe recovery. This injection addresses the distinct subproblem "Ledger and artifact corruption recovery drill".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: scripts/twin_apply.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Ledger and artifact corruption recovery drill" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Ledger and artifact corruption recovery drill" within or adjacent to `scripts/twin_apply.py`. Add typed failure classification, dry-run, idempotent receipts, atomic apply and deterministic replay. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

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

**Novelty / overlap:** Distinct scope: Ledger and artifact corruption recovery drill. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.

### G-100 — Owner-facing injection outcome report

**Theme / target:** Operations and resilience / genesis

**Problem:** Twin-apply health checks have failed; workflow failures need exact diagnosis and crash-safe recovery. This injection addresses the distinct subproblem "Owner-facing injection outcome report".

**Evidence:**
- Source snapshot: ecooorg/Aether_Genesis@c95ab54488e38b0c45ab04e88f70f82cdfb9d9df.
- Lab snapshot: ecooorg/Aether_Lab@019508ecf2d1c1da336bff2a2fd22dce5c2d2cba.
- Run 50789273977, round 83233: 8 deterministic integer-literal mutations; baseline_quality=0.0; 7 candidates quality 0.0 and one +0.0004; patches_written=0.
- Relevant implementation surface: scripts/twin_apply.py.

**Hypothesis:** A bounded, independently evaluated implementation of "Owner-facing injection outcome report" will improve genesis's measurable quality, reliability or learning efficiency without weakening existing safety or evaluation gates.

**Preferred design:** Implement "Owner-facing injection outcome report" within or adjacent to `scripts/twin_apply.py`. Add typed failure classification, dry-run, idempotent receipts, atomic apply and deterministic replay. Define a versioned typed contract, deterministic configuration, immutable provenance (source/parent SHA, suite/evaluator versions, seed and strategy identity), explicit resource limits and an abstain/no-op path. Keep all candidate execution in the existing isolated twin/research plane; the generator and implementer must not evaluate or promote their own work.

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

**Novelty / overlap:** Distinct scope: Owner-facing injection outcome report. The receiving agent must compare against existing modules, open tasks and earlier injections; do not implement if an equivalent capability already exists without a measurable gap.

**Scores (1–5):** impact=4, evidence_strength=4, feasibility=3, testability=5

**Provenance / uncertainty:** Proposal is a hypothesis, not an implementation or proven gain. Receiving agent must revalidate exact current source and baseline before execution.
