# Offline Research Loop

## Scope

The core research loop is deliberately proposal-autonomous, not self-modifying. It consumes evidence-backed observations, detects repeated capability gaps, creates measurable goals and competing hypotheses, proposes bounded offline experiments, and schedules a subset under a total budget. It cannot execute generated source code, access the network, change evaluator policy or write to predecessor repositories.

An optional Gemini adapter can generate additional research hypotheses in a separate GitHub Actions job. This is an external research input, not an evaluator or candidate worker. Model output remains untrusted and is stored as a versioned artifact for later human review.

## Components

- `SelfObservation` records outcomes tied to experiment identifiers in the append-only ledger. Inconclusive observations are retained but excluded from the completed-sample denominator.
- `CapabilityGapDetector` requires repeated evidence and configurable failure-rate / score thresholds. A single failure cannot trigger an evolution goal. It fingerprints the underlying observation set so identical evidence yields a stable goal identity.
- `GoalGenerator` produces a measurable target and bounded budget.
- `HypothesisGenerator` proposes three competing intervention families. They are proposals, not asserted causal explanations.
- `BudgetScheduler` deterministically selects proposals under total time and count limits and records its allocation.
- `ResearchOrchestrator` links these stages and persists every goal, hypothesis, proposal and cycle summary. Re-running on unchanged evidence is idempotent; new evidence creates a new goal identity.
- Evaluation reports can be ingested back into SelfObservation with evaluator identity, candidate digest, task-suite version and seed provenance.
- `providers/gemini.py` implements a direct Google Gemini REST adapter. It reads `GEMINI_API_KEY` and `GEMINI_API_KEY_1` through `GEMINI_API_KEY_9`, deduplicates repeated values, and tries each key's complete configured model cascade before moving to the next key. Authentication failures skip the remaining models for that key. The primary request is capped at twenty attempts (ten keys × two models). If the returned text is malformed or fails schema validation, one JSON-only repair request is allowed with at most four additional attempts. Thus a cycle is capped at twenty-four provider attempts. Error messages include only key-slot names, model identifiers and generic status categories; key values and provider response bodies are never logged.
- `scripts/run_gemini_research.py` requests three to five falsifiable research proposals, validates their bounded JSON shape and writes a provenance-bearing artifact. It never creates patches, executes code or writes repository refs.

## Gemini automation and trust boundary

The `Gemini Autonomous Research Proposals` workflow runs on a twelve-hour UTC schedule, on relevant source changes and manually. It passes the ten GitHub Actions secrets only to the proposal-generation step and grants the workflow `contents: read` with checkout credentials disabled. It stores the model, successful key-slot name, attempt count, token count, timestamp and proposal content in a 30-day artifact.

The provider API key is sent in the `x-goog-api-key` HTTP header to Google's official Generative Language API endpoint, not in a URL or prompt. No key value is emitted in logs or artifacts. The Gemini process is a trusted workflow step, not a candidate worker. No generated source is applied or executed, and the artifact is not evidence that a proposal is correct.

## Benchmark boundary

`TaskSuite` and `DeterministicEvaluator` provide reproducible offline fixtures. The evaluator accepts an in-process callable supplied by trusted test code. It is not a sandbox and must never load or execute candidate-generated Python. Protected fixture suites are versioned and digestible, but are not secret benchmark data.

The evaluator currently measures exact-output accuracy on deterministic fixtures. It provides repeated-seed summaries with sample standard deviation and an approximate normal 95% confidence interval. Small-sample calibration and paired candidate-versus-baseline uncertainty remain open. It does not provide hidden holdouts, process isolation, hard wall-clock interruption, cross-platform reproducibility or evaluator signing; those controls remain required before accepting arbitrary generated candidates.

## Current autonomous cycle

1. Record at least the configured minimum number of completed observations.
2. Detect gaps only when the measured failure rate or mean score crosses a threshold.
3. Generate one goal and competing hypotheses for each gap.
4. Persist candidate experiments as offline-only proposals.
5. Allocate a subset under the cycle's total time budget.
6. Persist a cycle summary for audit and later feedback.
7. On a separate schedule, ask Gemini for three to five additional falsifiable research proposals, allow one bounded JSON repair if needed, and retain the validated response as an untrusted artifact.
8. Run the Stage A matrix across five data-domain profiles and five deterministic random seeds, adding eight generated integer fixtures per scenario for fifty candidate trials.

The research-planning loop still stops after scheduling unless an evaluation report is explicitly ingested. Gemini proposals do not close that gap: they are not executed, evaluated or automatically fed into the evidence ledger. A later increment should compare model proposals with prior evidence, deduplicate them, and route selected ideas into deterministic offline experiments before any model-generated source is considered.

## Candidate evolution boundary

- Candidate source is supplied as immutable bytes and pinned by SHA-256.
- Each run gets a fresh temporary workspace and a minimal environment. On POSIX, CPU, address-space, file-size, descriptor and wall-clock limits are applied.
- Common network, subprocess, process-creation and outside-workspace file operations are denied by a Python audit hook. This is defense-in-depth, not a complete containment mechanism.
- The runner is disabled by default. Its explicit opt-in is for development experiments only; do not use it for hostile code or on hosts with secrets.
- `PopulationArchive` stores source artifacts content-addressably and records parent/child lineage in the evidence ledger. `ParentSelector`, `NoveltySearch` and `MapElitesArchive` provide a simple reproducible search baseline.
- `EvolutionEngine` compares a child report with a pinned baseline, records acceptance/rejection reasons and archives only accepted candidates. An optional archive-write kill switch allows comparison evidence without population mutation.
- `DockerRootlessRunner` requires an immutable image digest and rootless Docker; it does not pull images or expose host mounts. Its policy contract still requires real target-host verification.
- `RunManifest` records code/configuration, worker, evaluator, suites, seeds, budgets and candidate digests for replay.

The detailed mandatory tasks and launch gates are in `PRE_EVOLUTION_PLAN.md`.
