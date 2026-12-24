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

Owner decision 2026-12-14: Genesis may submit candidates to `ecooorg/Aether_Lab` (`lab-submission@1`) and read its evidence (`lab-evidence@1`). There is no runtime dependency; Lab evidence is untrusted input and never authorizes promotion or a Stage B launch. The Lab refuses model-generated Genesis candidates until Genesis records Stage B GO, so submissions have the generator kind `search`.

- `.github/workflows/lab-submission.yml` runs hourly. It reads tasks and verdicts from the private store `lab/lab-ledger/` of Aether-data through `AETHER_LAB_LEDGER_DIR` and fails when they are unreadable. The submissions are the artifact `lab-submissions`, which the Lab pulls, newest run first.
- What is searched and how is described in [IDEA_GENERATION.md](IDEA_GENERATION.md).
- Limit of skill acquisition: its list operations accept at most 12 integers in [-9, 9], so it fails on larger examples.

### Health check

`.github/workflows/health-check.yml` runs every three hours with `scripts/health_check.py`, which Aether publishes to all three repositories (`mirror-assets/`). It raises one `health` issue that mentions the owner when the submission chain or CI stops, when submissions go stale, or when the Lab's own health check stops. Exceptions are listed in `.github/health-check.json`.
