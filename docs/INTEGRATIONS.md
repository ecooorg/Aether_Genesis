# Governed Predecessor Integrations

## Read-only source boundary

The optional `GitHubReadOnlyAdapter` can fetch text files only from:
- `ecooorg/Aether_Reverse`
- `ecooorg/Evolution_Lab`
- `ecooorg/Cognitive_Lab`

Every read requires a full 40-character commit SHA. Branch names and tags are rejected. Paths must be normalized relative paths with an allowlisted text suffix; traversal, hidden environment files, symlinks, non-file responses and oversized content are rejected. Requests use no token, set no authorization header and expose no write operation. The adapter verifies the Git blob SHA-1 returned by GitHub and computes an independent SHA-256 content digest.

## Review-gated staging

A `ComponentImportManifest` pins the source repository, commit, path, SHA-256 and intended target path. The target must be under `src/aether_genesis/integrations/reviewed/`. A manifest with `review_status != approved` cannot be staged; an approved manifest must include a review reference. The status and reference are operator-supplied governance fields, not cryptographic proof of review; only trusted orchestration should construct an approved manifest.

`ComponentImportStager` fetches the pinned source, verifies its SHA-256 against the reviewed manifest, stores it in the content-addressed artifact store, reads it back to verify integrity and appends a provenance event to the evidence ledger.

Staging is deliberately not source integration:
- No file is copied into the trusted checkout.
- No predecessor repository is modified.
- Staged bytes are inert artifacts and are not imported or executed.
- A future source integration still requires focused tests, CI and a separate change review.

## Operational limits

The adapter has bounded timeout and response size. It is unauthenticated and subject to GitHub API rate limits. It is an optional integration, not a runtime dependency. Missing, stale or inaccessible predecessor repositories must not block standalone Genesis operation.

## Aether_Lab (shared proving ground)

Owner decision 2026-12-14: Genesis may submit candidates to `ecooorg/Aether_Lab` (`lab-submission@1`) and read its evidence (`lab-evidence@1`). No runtime dependency; lab evidence is untrusted input and never authorizes promotion or a Stage B launch. Model-generated Genesis candidates are refused by the lab until Genesis records Stage B GO. Adapter (Aether_Lab phase L3): `scripts/lab_submit.py` runs a deterministic call-chain search over each task's allowed calls (depth at most 3, typed by the task output), never executes anything, never resubmits an expression the judge has seen, and stops on a task once Genesis has an accepted candidate there. `.github/workflows/lab-submission.yml` commits the `lab-submission@1` files hourly to the `lab-submissions` branch, which the lab pulls read-only. Since 2026-12-15 (owner: widen the search as far as possible) the adapter also runs `program-schema-search` (`scripts/lab_programs.py`): loop programs over each speed task's own names, calls and methods, and parametric schemas for solve tasks (window aggregate, longest run or subsequence under a predicate, k-th order statistic, pair counting, best segment, run encoding, bracket matching with inferred pairs, minimum item count to a target). The schemas are a hand-written library maintained by the assistant; Genesis's search only fills their parameters, predicates, containers and return forms, and submits a program only if it passes the task's published policy (parsed, not executed), reproduces the public examples, keeps the declared properties and does not fail on empty or one-element lists. The adapter evaluates trusted closures with the same meaning, never the generated text; `tests/test_lab_programs.py` proves that each source and closure agree. Results from this strategy measure the schema library plus Genesis's search and budget allocation, not learned skills.

### Genesis mechanisms on the lab (2026-12-14)

The adapter now applies Genesis's own mechanisms, not only a search: M4 checker-backed skill acquisition (chains of at most two `SkillDefinition` operations run by the trusted declarative interpreter on the task's public examples; only a chain matching every example is translated to Python and submitted) and M5 budget allocation (`AdaptiveBudgetAllocator`, cost-normalized UCB) between `call-chain-search` and `skill-acquisition` from their lab outcomes. Nothing model-generated is executed. Limit: the ACE list operations accept at most 12 integers in [-9, 9], so acquisition fails on larger examples; that is a property of the current skill interpreter and part of what the lab measures.

### Review fixes (2026-12-14)

Stage B gate: every evidence role is bound to exactly one trusted producer workflow (`ci.yml`, `rootless-docker-integration.yml`, `independent-ai-security-audit.yml`, and the not yet existing `adversarial.yml`, `recovery.yml`, `holdout.yml`, `evaluator.yml`), and an empty CI check list is not a pass. The independent AI audit now also reviews `evolution.py`, `benchmark.py`, `experiment_queue.py`, `scheduler.py` and `research_controls.py`. The lab submission chain continues after a cron-started run as well.

### Health check (2026-12-14)

`.github/workflows/health-check.yml` runs hourly with the shared `scripts/health_check.py` (byte-identical to Aether_Lab and Aether_Reverse). It alerts through one `health` issue mentioning the owner when the lab submission chain or CI stops, when `lab-submissions` goes stale, or when Aether_Lab's own health check stops. `ignore_red` skips the Independent AI Security Audit (red by design until Stage B evidence exists) and a stale path-named entry of the rootless Docker workflow.
