# Declarative Skill Learning and Transfer

The current implementation learns bounded declarative skills through the trusted interpreter and public deterministic suites described below. The broader Learning Evolution target does not authorize arbitrary generated code, protected-suite access or model-weight changes. Cross-agent or cross-task transfer follows [EVOLUTION_MEMORY_AND_KNOWLEDGE.md](EVOLUTION_MEMORY_AND_KNOWLEDGE.md).


## Scope

The first learning engine is a bounded, provider-neutral research baseline. A skill is a versioned declarative operation, not arbitrary Python, a prompt, a generated patch or a claim of general intelligence. The trusted interpreter accepts a finite allowlist of deterministic operations: identity, increment, constant addition, lowercase, reverse, numeric sorting, and six bounded ACE list operators (`count_above_2`, `sorted_unique`, `sum_even`, `sum_top3_unique`, `top3_desc`, `value_span`). ACE operators accept only non-empty-or-operation-valid lists of at most twelve integers in [-9, 9]; no ACE DSL or candidate source is evaluated.

## Acquisition and verification

1. Define a `SkillDefinition` with an identity, capability, operation, optional numeric parameter and explicit pre/postconditions.
2. Pin a public `TaskSuite` by its content digest and evaluate it with `DeterministicSkillChecker`.
3. Compare outputs with type-sensitive JSON equality. Every mismatch or execution error becomes a counterexample.
4. `SkillLearningEngine.acquire()` records checker identity/version, skill digest, suite digest, accuracy and counterexamples in the append-only evidence ledger.
5. A skill is marked verified only when every public task case passes. Partial accuracy is rejected and cannot be used for transfer.

The checker is trusted in-process code over public fixtures. It is not an independent hidden evaluator or a sandbox. Protected suites are explicitly refused.

## Counterexample-guided refinement

`SkillLearningEngine.refine()` repeats checker evaluation and passes observed counterexamples to a trusted `SkillRefiner`. The included `ConstantOffsetRefiner` derives an `add_constant` parameter only when every numeric counterexample implies the same offset. The loop is bounded to five refinement iterations. It reports `verified`, `stalled` or `unresolved`; no failed or incomplete result is promoted.

The refiner is trusted orchestration code. This baseline does not ask Gemini to write or execute skill programs.

## Curriculum and transfer

`CurriculumPlanner` creates deterministic proposals for weak or unmeasured public task families. Observed suite accuracy drives priority; an unmeasured family receives a bounded exploratory priority. Proposals are recorded in the evidence ledger.

`SkillLearningEngine.evaluate_transfer()` requires an exact skill digest already verified against the declared source suite. It evaluates a different target task family, re-evaluates the source suite afterwards and records transfer gap and retention delta. This is a basic reproducible transfer/retention benchmark; broader generalization requires more task families, repeated seeds and independent holdouts.

## Current limits

- The operation set is intentionally small and deterministic.
- The interpreter never evaluates source strings or imports candidate modules.
- Task fixtures and expected answers are public and visible to the checker.
- A hash-linked ledger provides provenance and integrity, not independent truth.
- No skill is automatically promoted into the cognitive runtime or trusted repository code.
- Model-generated executable skills, protected-suite evaluation and autonomous deployment remain out of scope.


## ACE curriculum interchange

`AceCurriculumAdapter` imports only a bounded JSON curriculum export pinned to `ecooorg/Cognitive_Lab` and an immutable source commit. It records source and suite digests without importing predecessor code. `split_cases()` creates deterministic input-disjoint train and holdout partitions. The holdout is public, not secret: do not use it for acquisition or refinement, and do not describe it as an independent hidden evaluator. See [Research Controls](RESEARCH_CONTROLS.md).


## Executed ACE transfer harness

`scripts/import_ace_curriculum.py` imports the six verified ACE task records at a pinned commit, verifies the source digests, acquires each mapped Genesis declarative skill against ACE's published training examples, and then evaluates transfer on 100 deterministic, seed-7 generated Genesis cases per task. The reference outputs are computed by a separate task-name allowlist in the harness; candidate code is not involved. The resulting transfer metrics and suite digests are included in the manifest and evidence ledger.

These are reproducible generated public transfer cases, not ACE's hidden holdout set and not an independent evaluator. The native ACE JSON's holdout accuracy/size are provenance metadata only; its hidden examples are not available in the imported files. The workflow is read-only and uploads artifacts rather than committing benchmark outputs.
