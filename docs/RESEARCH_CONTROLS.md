# Research Controls: Readiness, Novelty, Saturation and Model Proposals

## Task readiness gate

`TaskReadinessGate` is an explicit pre-scheduling gate for public training suites. It checks suite identity against a pinned baseline report, a configurable minimum case count, distinct input diversity, a trusted reference solver against every expected answer, a minimum baseline score and measurable headroom. It can append the full decision and rejection reasons to the evidence ledger. Call `require_ready(...)` before enqueueing a research direction. Protected suites are rejected as acquisition inputs.

The reference solver is trusted code supplied by the experiment owner. The gate does not execute untrusted candidate source and does not claim that public fixtures are an independent hidden evaluator.

## Global candidate-attempt registry

`EvolutionEngine` now records every source digest before candidate evaluation. The registry covers rejected candidates as well as accepted candidates, and it reconstructs historical attempts from earlier `evolution.candidate.compared` events. A second submission of the same source bytes is rejected across experiments, parents and seeds. Duplicate submissions are themselves recorded so their rate is measurable.

A started attempt with no terminal event remains reserved after a crash. This is deliberate fail-closed recovery: do not silently rerun it. Investigate the ledger and use a separately reviewed retry procedure. The registry is content-based, so whitespace or other source changes produce a new digest; semantic equivalence is not inferred.

## Search saturation and parking

`SearchSaturationController` records bounded windows of candidate digests, unique count, accepted count and best quality delta. Consecutive windows with no accepted improvement automatically park the direction. Parked directions reject further windows. Resumption requires explicit owner authorization and a non-empty reason, which is recorded in the ledger. The thresholds are constructor-configurable and should be preregistered per study.

Parking is a search-budget control, not proof that a research direction is impossible. A new task family, stronger baseline or changed hypothesis should receive a new direction identity or an explicitly authorized resume.

## ACE curriculum import and transfer splits

`AceCurriculumAdapter` accepts only a bounded JSON export pinned to `ecooorg/Cognitive_Lab` and a full immutable 40-character source commit SHA. It validates the schema and every task case, records source-document and resulting suite digests, and never imports or executes predecessor Python code. The adapter is intentionally an interchange format; it does not fetch arbitrary repository paths or infer a trusted export from unverified files.

`split_cases` deterministically partitions by canonical input digest, preventing identical inputs from appearing in both partitions. The holdout remains public data: this split supports reproducible transfer measurement but is not a secret or an independent evaluator. `TaskSuite.holdout` is part of the suite digest; skill acquisition/refinement, curriculum planning, readiness admission and candidate evolution reject holdout suites. `SkillLearningEngine.evaluate_transfer()` uses the explicit transfer-only checker path. Report that this is not a hidden or independent evaluator.

## Gemini model-generated code proposals

`GeminiCodeProposalGenerator` requests a JSON response containing source and rationale, validates strict response shape, Python syntax, a single `solve(value)` function and a denylist of obvious dangerous constructs, then returns a SHA-256-pinned inert proposal. It never executes, writes, archives as trusted code, or applies the proposal. AST screening is not a security boundary and cannot establish that a Python program is safe. Execution remains disabled unless separately approved and performed in the approved isolated worker after independent review.

Provider credentials and raw responses are not written to the ledger by this adapter. The returned model/key-slot/token metadata may be recorded by a caller as bounded provenance.

## Evidence and operational limits

All state transitions append to the existing hash-linked ledger. A valid hash chain proves event integrity, not the truth of task labels, independence of an evaluator or safety of generated code. CI and local tests should cover both normal transitions and fail-closed behavior. External human security review and independent infrastructure testing remain mandatory before any Stage B enablement.

## Running the inert Gemini proposal lane

The manual-only workflow `.github/workflows/gemini-code-proposal.yml` accepts a parent module path under `src/aether_genesis`, an objective and optional task context. It stores a JSON artifact under the workflow run's artifacts; it does not commit to the repository, run tests against generated code, invoke the candidate runner or enable Stage B. The equivalent local command is:

```sh
python scripts/propose_gemini_candidate.py \
  --parent src/aether_genesis/skill_learning.py \
  --objective "Propose a bounded generalization improvement"
```

The output directory is restricted to `artifacts/candidate-proposals`, and the parent path is restricted to the Genesis source tree. Review the artifact as untrusted input. The proposal generator's AST checks are only an early filter.

## Batch-level saturation integration

Pass a stable `direction_id` to `EvolutionEngine.trial_batch()` or `trial_batch_queued()` to record the batch as a saturation window. The same batch ID is the window ID, making queue recovery replay-safe. Once parked, subsequent batches for that direction are rejected before candidate execution. A resumed direction can be reactivated only through the owner-authorized controller API.

## Progress metrics

`ResearchProgressCollector.collect()` derives candidate novelty, duplicate attempts, accepted/rejected unique source artifacts, negative quality deltas, allocated experiment seconds, transfer accuracy/gap/retention and Gemini proposal token usage from ledger events. It refuses an invalid ledger. A unique source digest is not the same as a semantically unique solution; the current collector reports content uniqueness and does not claim semantic equivalence. The Gemini proposal runner writes token/model metadata to a local evidence database alongside the JSON proposal artifact; the manual workflow uploads both without committing either to the trusted tree.

### Importing the actual ACE skill examples

The adapter also reads the predecessor's native verified skill-record format through the existing read-only GitHub adapter. It fetches only reviewed JSON paths at a full commit SHA, verifies the Git blob and SHA-256, requires ACE status `verified`, converged learning evidence and a reported perfect holdout score, then imports only `training_examples` as training data. The ACE DSL program is hashed for provenance but never parsed or executed. Native ACE JSON contains a holdout summary, not the underlying hidden examples; native ACE training examples are therefore never relabeled as Genesis holdout.

A reproducible snapshot inspected during implementation is pinned at Cognitive_Lab commit `3054c3f06f6e8c12279bfe0967e0002baf537d61`. Example local import:

```sh
python scripts/import_ace_curriculum.py \
  --commit 3054c3f06f6e8c12279bfe0967e0002baf537d61 \
  --partition train
```

The default selection imports `count_above_2`, `sorted_unique`, `sum_even`, `sum_top3_unique`, `top3_desc` and `value_span` from `state/examples/ledger/skills/`. The script writes task-suite JSON, a manifest and an evidence SQLite database under `artifacts/ace-curriculum`. It then acquires each corresponding bounded, allowlisted Genesis skill from the imported training examples and evaluates it against 100 deterministic, generated Genesis holdout cases per task family. The six task operators are implemented in the trusted declarative interpreter; ACE DSL text is not executed. The report explicitly labels this as generated public transfer evaluation, not ACE's hidden holdout. The `.github/workflows/ace-curriculum-import.yml` runs manually or when importer/skill code changes and uploads the result as an artifact; it has read-only repository permissions and does not commit imported data. Do not use `--partition holdout` for native ACE skill records.


The ACE GitHub Actions workflow uses the optional repository secret `COGNITIVE_LAB_READ_TOKEN` when present to authenticate read-only requests to the separate predecessor repository. The token is never written to the evidence ledger or artifacts. Anonymous API requests may be rate-limited by GitHub; configure a fine-grained token restricted to read-only access to `ecooorg/Cognitive_Lab` if the workflow reports HTTP 403.
