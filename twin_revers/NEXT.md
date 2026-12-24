# Aether Reverse — NEXT

## 1. Strategic alignment

## Current Owner decision — four-lane twin trial (2026-12-23)

The legacy `arena_target/` model and its scheduled sync/apply/author workflows are retired. Reverse and Genesis each process the same strategic packages against both `twin_genesis/` and `twin_revers/`. Reverse twin-pair sync rebuilds its own snapshot and verifies/copies Genesis's pinned snapshot. Historical run records below may mention `arena_target/`; they are provenance only, not current targets. Candidate generation remains proposal-only until the full sandbox/apply/rollback/Lab loop is wired. Live source code remains protected.


- Consolidated cross-project task/status register: [AETHER_EXECUTION_REGISTER.json](https://github.com/ecooorg/Aether/blob/main/AETHER_EXECUTION_REGISTER.json). This is the single ecosystem-wide status view; this file remains the detailed local execution record.

- Cross-project milestone sequence: [AETHER_DEVELOPMENT_ROADMAP.md](https://github.com/ecooorg/Aether/blob/main/AETHER_DEVELOPMENT_ROADMAP.md).
- Ownership and traceability contract: [EXECUTION_ARCHITECTURE.md](https://github.com/ecooorg/Aether/blob/main/docs/EXECUTION_ARCHITECTURE.md).
- Reverse's mission, independent architecture, authority and safety boundaries: this repository's `AGENTS.md`.
- Genesis and Reverse share the objective of developing mechanisms for AI-system self-improvement from different architectural foundations. Reverse's program/code-analysis capabilities are additional properties of its foundation, not a separate strategic mission.
- This file is Reverse's authoritative local execution queue. The central Roadmap defines common milestones; it does not replace package order, task IDs, local status or exact-SHA evidence.
- Work packages remain ordered. Do not begin a later package before the earlier package is accepted.

## 2. Current state

Updated: 2026-12-24. Product release: root VERSION. Run-by-run entries below are historical evidence snapshots, not live state; current behavior must be checked against current main source and fresh exact-SHA workflows.

- The 4.154.0 author-workflow trigger failed before job execution because the workflow file was truncated; the complete workflow was restored and retriggered in 4.155.0. No candidate was applied by the failed run.

- Both native author reports now bind the workflow source SHA and Lab evaluator revision/version; missing provenance fails closed. Last completed candidate runs: Reverse `51121113336` (8 candidates, 0 patches; one fresh-set gain was rejected for a small anchor regression) and Genesis `51121231450` (8 candidates, 0 patches). New provenance-bound runs are pending.

- Genesis author run `51123234128` (source `6c0d18d1e62591163d388863bb594aa33c4f3449`, Lab evaluator `f09cf3f3148cb43ab50bc63ad9aae3c96f8c4101` / `0.14.18`) scored one candidate above the two-stream threshold (minimum gain `+0.106575` vs threshold `0.006802`) but emitted zero patches because its find context was not unique. Both author patch extractors now expand context until unique, retain the 16 KiB bound, and report extraction failures; exact-SHA CI and new author runs pending; the 4.157 CI lint finding in the failure-reason expression was corrected in 4.158.0.

- Reverse author run `51124915483` produced 8 candidates and 0 patches; candidate 0 improved fresh by `+0.016329` but regressed anchor by `-0.000526`, below the unchanged `+0.010104` per-stream threshold. The author prompt now binds each run seed and explicitly requires both streams to clear that threshold, without relaxing acceptance. Genesis author run `51124725703` completed 8 candidates with no accepted candidate.

The 4.160.0 Aether CI run `51143811252` passed 777 tests and failed one documentation version assertion because AGENTS.md still named 4.159.0; the assertion is corrected in 4.161.0.

The 4.161.0 Aether CI run `51144945803` passed 777 tests and failed the final docs-version assertion because `docs/INDEX.md` still named 4.159.0; the stale marker is aligned in 4.162.0. The new bounded eight-stage lifecycle requires exact-SHA CI before it is considered verified.

This is the active queue, rebuilt from current code, settings, workflows, tests and the latest available run evidence. The previous package plan, owner authorizations and attempt history are preserved in private `ecooorg/Aether-data/archive/superseded-docs/Aether_Reverse/NEXT_legacy_2026-12-22.md`; they are not current instructions.

### Receiver-validation progress

- `aether/core/transfer_validation.py` validates transfer source/receiver identity, revision, artifact digest/schema/path safety, target baseline, environment, dependencies, tests, independent evaluator, evidence and rollback snapshot.
- Supports ACCEPTED, ACCEPTED_WITH_LIMITATIONS, REJECTED, NEEDS_REVIEW and receipt-backed ROLLED_BACK states. Decisions are written only to the mounted private Aether-data directory named by `AETHER_LAB_LEDGER_DIR`, with SQLite append-only triggers and a SHA-256 hash chain. No public fallback or candidate execution is permitted. Exact-SHA CI for 4.163.0 remains pending.

The 4.163.0 exact-SHA run failed seven transfer-ledger tests because rollback receipt fields were omitted from the decision dataclass; the fields are added in 4.164.0.

## Provider-routing integration progress

- `aether/llm/gemini_client.py` now exposes `generate_routed`, which sends requests only to the exact model selected by the evidence-backed router while permitting key rotation without model downgrade. `GeminiRoleAdapter` binds one of seven role contracts to JSON-only untrusted provider output, and `build_gemini_role_handlers` creates seven distinct adapters. The router still blocks when no measured profile is available; no production qualification profiles are fabricated.
- Exact-SHA Aether CI run `51149114247` passed on `51c6d0fc07e2a7c1df8dd0a0fab290013acf9469` before this provider adapter addition. New exact-SHA CI is required for 4.165.0.

### Persistent model-profile registry

Added `config/model_profiles.json` and `ModelRegistry.from_file` to load only committed, provenance-qualified model profiles. The committed registry is deliberately empty until independent measurement records exist, so the MR router blocks all live model selection rather than using unverified model cascades. The exact-model Gemini adapter is available for qualified profiles; no unmeasured profile is fabricated.

### Shared Genesis/Reverse contract manifest

Added `config/agent-contract-manifest.json` defining common role IDs and tier floors, canonical model-profile and handoff fields, lifecycle sequence, transfer decision states and trust invariants. Runtime-specific field mappings preserve the independent Genesis and Reverse implementations. Lab will compare the committed manifests at exact main SHAs; this is not yet an end-to-end integration proof.

### Current control state

- `aether/config/settings.yaml`: `security.evolution_enabled: false` and `security.test_evolution_enabled: false`.
- `aether/state/autonomy.json`: `level: A2`, `evolution_authority: false`, `published: []`. A2 is runtime autonomy, not self-evolution.
- No `.github/workflows/aether_test_evolution.yml` exists and no current workflow invokes `aether/scripts/run_test_evolution.py`. The retained `aether/state/test_evolution_trial.json` is historical state/evidence, not proof of an active run.
- Cross-Evolution Trial is the only permitted evolution-related activity. Genesis Stage B is NO-GO; Stage B shadow execution and all self-evolution remain disabled.
- End-to-end Cross-Evolution is not qualified: `qualified_72h=false`. A successful candidate-author run is not an accepted patch or a 72-hour green cycle.

### Verified operational evidence

- Reverse author run `51165429038` on 4.170 source SHA `d8ca719dbe518216bbdc80a69f18007e54b1be74` produced 8 candidate attempts: 7 rejected with zero gain on both Lab streams and 1 generation failure. Only `src/aether_genesis/parent_selection.py` is loaded by the Genesis-family Lab evaluator; the other 7 file targets were not evaluator-relevant. Release 4.171.0 therefore runs eight independent one-file attempts against that measured module, each with a distinct seed and its own critic gate.
- Genesis author run `51165949733` on source SHA `32f1b6260773af717a1930b25b1b6fde46929355` produced 8 deterministic mutations on unrelated Reverse files; all quality deltas were `0.0`. Genesis 0.12.18 targets the two files actually loaded by the Reverse-family Lab evaluator (`aether/core/outcome_predictor.py` and `aether/core/evolution_fitness.py`) in bounded two-candidate batches. Its exact-SHA CI and new author run are pending.
- Reverse Aether CI `51164236166`, Capabilities `51164235965`, Structure `51164236169`, Source payload size guard `51164235961`, Supply chain `51164235935`, Aether sleep `51164235999`, Aether measurement `51164236135` and Twin apply `51164236115` all passed on exact product SHA `be92f6041cbb71b98ead2fd34b1a4eebde9890da`. Twin apply wrote `none_accepted` receipts for Lab rounds `20261222T185048Z` and `20261222T194107Z`; it made no target-tree changes, so the independent post-check was correctly skipped.
- The current Genesis `arena_target/APPLIED.json` still has no receipts for those two rounds. The last Lab continuity monitor (`51130561224`) was RED with `missing_receipt` in both directions and `qualified_72h=false`; it predates the new Reverse receipts and must be rerun after Genesis processes the same rounds.
- Release 4.170.0 corrects Reverse author-report target metadata from the retired `genesis/twin` label to the exact `genesis/arena_target` path and makes the per-file intervention explicitly causal to the measured parent-selection objective. The push path triggers a fresh bounded Reverse author run; acceptance is not presumed.
- Reverse Twin apply run `51126016451` on source SHA `0f95f731a39774152b82d31a31c985679bfbd824` failed before any target mutation: direct execution of `scripts/twin_apply.py` could not import the repository-local `aether` package. Release 4.169.0 adds a script-root import bootstrap, a subprocess regression test with `PYTHONPATH` removed, and a push trigger for the receiver workflow when its implementation or workflow changes. Exact-SHA CI and receiver-workflow verification are pending.
- Lab CI run `51151604493` passed on exact Lab SHA `53b0fee80d43e1831df10569ed280249d1acfff7`. Lab Arena run `51151858935` completed on that SHA; its fresh Genesis and Reverse round results (`round-genesis-20261222T194107Z.json`, `round-reverse-20261222T194107Z.json`) both contain empty patch sets, so no accepted candidate or receiver post-check exists yet.
- Reverse Aether CI run `51152275426` on source SHA `ea1a98dfc024bd2b3219d69f6aa94e467841a30a` reported 792 passed, 1 failed and 1 skipped. The sole failure was an over-strict shared-manifest test that required the canonical field map to equal every runtime dataclass field; Reverse's `ModelProfile` also has a runtime `revision` field. Release 4.168.0 changes the assertion to verify canonical-field coverage and valid runtime mappings while retaining the explicit `revision` field; exact-SHA CI rerun is pending.
- Exact-SHA workflow verification remains required before describing private-store integration as operational; the accepted CI run must name the current product SHA.
- Reverse task/feedback readers use the mounted private `Aether-data/lab/lab-ledger/` store; public raw-URL fallback is removed. Submission run `51091870112` completed successfully at source SHA `938fc020b9f5f7e2f81b0676e3f03cc25939decc`, including the authenticated private-store checkout step; full CI on the current product SHA remains pending.
- The prior Lab Arena run `50996662738` failed with `manifest_unreadable` for the retired `reverse/twin/MANIFEST.json` path. The receiver sync workflow now populates `arena_target/` and regenerates its manifest; exact-SHA Arena verification remains pending.
- Cross-arena continuity run `50967815421` returned HTTP 404 / `UNKNOWN`, with `green_checks=0`, `continuous_seconds=0` and `qualified_72h=false`.
- Lab Health Check run `50992826386` reported 13 problems in 32 checks. The evidence-ledger hash chain still verified 1,763 records.
- Aether-data source-payload and Lab store-write guards are separate fail-closed 500 MiB limits. The current private-tree inventory is authoritative only in Aether-data root `MANIFEST.json` and exact source-payload guard evidence; do not duplicate changing byte/file totals here, prune evidence, or raise either limit automatically.
- Reverse source-payload guard run `51068868647` verified the private Aether-data tree at 213.884 MiB against the 500 MiB ceiling, with no guard reasons; this confirms `ECOOORG_DATA_TOKEN` can read the private repository API.
- Four-repository self-improvement documentation parity was rechecked: shared system specification blob `f78330a6af0b0de0e16a1448231dedb61f9b5a13` and traceability matrix blob `9657bc583c5a4a4297b4beae58ccbc9c9c717992` match Genesis, Lab, Aether-data and Reverse; `SELF_IMPROVEMENT_SYNC.json` blob `5d5010d9c80483c4a26c3aee1301000af28a253b` is identical across all four mirrors. Canonical publication commit: Aether `ae5202fed7dbf3099ffbf21a0f69ab28de56851d`.
- Cross-Evolution target selection audit found that the measured `ParentSelector` lives in `src/aether_genesis/evolution.py` (68,257 bytes), but the previous generic 50,000-byte per-file filter excluded it. Native Arena now prioritizes that exact target and permits it up to 80,000 bytes; all other source targets retain the 50,000-byte cap and the 20 MiB whole-tree ceiling is unchanged.
- Genesis extracted the Lab-measured `ParentSelector` and `NoveltySearch` into `src/aether_genesis/parent_selection.py` (source commit `cdb567b19dbff41bdb13335b02c34a8fe2e7b9e7`); Reverse now prioritizes that small module while retaining the 50,000-byte per-file cap. Genesis version-cycle CI passed on source SHA `99f34a543cb599304c35a73f40884b2ad1364acc` and released version `0.12.10`; `arena_target/` was synchronized on commit `aa5884f61212f5994962b50657dbd325c446fa14`, with manifest bound to source commit `60217cde43d924767882bb9d8b052fcb78b2d3e0`; Genesis CI `51114059140` passed.
- Reverse Capabilities run `51097646707` passed on SHA `2142de4121a55fe362adec19dc7532ba51c11320`; the Aether CI run for that same code SHA was queued at last check. The current `main` also contains a later state-only self-heal commit.
- Native Cross-Evolution author run `51093853978` completed successfully on Reverse SHA `a9995c4aa1dc6894716576999a64bfcfa51ba5fe` after the Lab sparse-checkout fix. Lab post-checks used evaluator `fcd478b3581253d59282a42a3397584d78ec3fdf` / `0.14.11`; all 8 candidates were evaluated on anchor and fresh streams, all had zero gain and were rejected, and `patches_written=0`. This verifies evaluator execution, not an accepted evolution.
- Historical regression: Capabilities run `51093853720` on SHA `a9995c4aa1dc6894716576999a64bfcfa51ba5fe` failed because stale assertions still expected retired `docs/ROADMAP.md` and an older `NEXT.md` release. This was subsequently corrected; the active suite now rejects references to the retired roadmap, and the later Capabilities run `51248399613` passed. The old failure is diagnostic history, not a current blocker.
- Lab CI run `51068538063` completed successfully, including pytest and ACE lint/tests. Genesis CI run `51069382318` and its signed security-evidence attestation completed successfully; Genesis source-size guard run `51069382238` also passed at the 500 MiB limit.
- Reverse Aether CI run `51068408154` passed npm tests, Docker sandbox build, benchmark acceptance and isolated-candidate sandbox, then failed preflight on an undefined `yaml` import in `tests/aether/test_docs_budget.py`. The missing import is fixed. Aether CI run `51113045764` passed on exact product SHA `447f1b67a9303333add5cb92c074a116add9d257`. The 500 MiB value is an application-level source-payload ceiling, not a change to GitHub's physical storage quota.
- A full Aether-data restore rehearsal has not been recorded.
- The Lab evaluation report dated 2026-12-21 at version 0.14.3 is a historical snapshot, not current evaluation evidence. Lab source has since advanced to version 0.14.32; regenerate the report against current code and evidence before using it as a current evaluation.
- The current requirements matrix still marks MR0–MR3 model routing, no-silent-downgrade enforcement, agent-level capability evaluation and Evolution Capability Index as not implemented; provenance-bound knowledge, fair comparison and lifecycle integration remain partial.

### Safety baseline

Keep both evolution flags false. Do not run the legacy test-evolution runner, enable Stage B, promote candidates to `main`, or prune private data. T2-04+ residual safety work is decomposed into nine read-only scenarios; all remain `not_started` with `execution_authorized=false`. The Owner authorized a 500 MiB Aether-data source-payload ceiling; all other fail-closed checks remain. A2 does not override these restrictions. Do not copy private Aether-data contents into public repositories.

## 3. Current development phase

- Package 1 is accepted.
- Package 2 is implemented in part; fresh accepted-round evidence and both-direction receiver post-check evidence remain outstanding.
- Packages 3–6 remain queued behind the ordered package dependencies.
- Both self-evolution flags remain false. The Cross-Evolution Trial is the only permitted evolution-related activity; no live-core or `main` mutation is authorized.
- The current cross-evolution continuity state is not qualified: `qualified_72h=false`.

## 4. Active work packages

### Package 1 — Restore private Lab task and feedback access

**Priority:** P0. **Status:** accepted on exact product SHA `447f1b67a9303333add5cb92c074a116add9d257`; authenticated private checkout and fail-closed regression suite verified.

- [x] A-01: completed in code — both readers use `AETHER_LAB_LEDGER_DIR` mounted from private Aether-data; absent store, path escape and read errors fail closed.
- [x] A-02: completed in workflow configuration — both submission and pulse workflows use the existing `ECOOORG_DATA_TOKEN` secret for sparse, read-only checkout; submission run `51091870112` verified the credential and private mount at source SHA `938fc020b9f5f7e2f81b0676e3f03cc25939decc`.
- [x] A-03: regression tests cover private path resolution, permission denial, missing records, path escape (including symlink escape in both readers) and fail-closed behavior; exact-SHA Aether CI passed in run `51113045764`.

**Acceptance:** no code path requests `Aether_Lab/data/lab-ledger/`; task and feedback reads use the documented private store; exact-SHA CI passes; private content never enters public artifacts.

### Package 2 — Unify the cross-evolution target and receipt contract

**Priority:** P0. **Status:** canonical twin-pair workflows and regression coverage are in place; fresh accepted candidate and both-direction post-check evidence remain pending. Both agents now target only `twin_genesis/` and `twin_revers/`; legacy `arena_target/` workflows are retired. Current exact-SHA component verification is recorded in §9.1; successful workflow dispatch or a non-empty submission batch is not by itself a receiver-accepted evolution round.

- [x] A-04: Genesis and Reverse twin-pair synchronization workflows maintain isolated `twin_genesis/` and `twin_revers/` copies with source/target manifests; `arena_target/` is retired and must not be recreated.
- [x] A-05: Lab result and post-check reports now carry exact evaluator revision/version; the shared target-tree digest excludes `APPLIED.json` to avoid self-reference.
- [x] A-06: implemented in both receivers — `APPLIED.json` records exact patch and Lab-result SHA-256, baseline/result tree SHA-256, round identity and evaluator provenance; missing provenance and unsafe patch names fail closed.
- [x] A-07: implemented — both receiver workflows attach the independent Lab post-check report and canonical report digest to `APPLIED.json`; Lab's read-only `ops/arena/receipt_continuity.py` verifies target manifests/current tree digests, APPLIED chains, private patch/result hashes, evaluator provenance and post-check digest. Lab Arena run `51117067400` on SHA `9a146e8479d1c9342b3f01c10d046a9862df9946` emitted a GREEN hash-only report (two legacy non-applied Genesis receipts; zero applied receipts). The existing `ops/continuity_monitor.py` continues to verify workflow freshness and 72-hour qualification. Lab CI passed on exact SHA `53b0fee80d43e1831df10569ed280249d1acfff7` (run `51151604493`); fresh accepted-round/both-direction post-check evidence remains pending.

**Acceptance:** both executor lanes resolve the same two canonical twin targets; manifests and any application receipts verify; no legacy `arena_target/` path is used; no live `main` tree is modified.

### Package 3 — Resolve Aether-data capacity and restore readiness

**Priority:** P0. **Status:** capacity configuration implemented; restore rehearsal and final write verification remain open.

- [x] A-08: implemented — Lab `ops/store.py` and Arena result writer, Reverse and Genesis source-tree guards, and Lab/agent size-limit configs now enforce 500 MiB. Do not prune evidence or move private data to public storage.
- [ ] A-09: run and record a full restore rehearsal for Lab/ACE ledgers, Reverse memory, manifests and evidence-chain checkpoints.

**Acceptance:** authorized writes succeed without weakening fail-closed checks; manifests and hash chains verify; a restore rehearsal is reproducible and recorded.

### Package 4 — Restore operational health and qualify 72 hours

**Priority:** P0. **Status:** blocked external; depends on Packages 1–3.

- [ ] A-10: resolve the 13/32 Health Check problems, including stale workflow freshness checks and ledger/ACE workflow continuity.
- [ ] A-11: repair the Arena and continuity monitor failures, then run a continuous 72-hour observation window.

**Acceptance:** Health Check is 32/32; both cross-evolution directions and receipts are verified; continuity report is GREEN with `qualified_72h=true`; no missing artifacts or failed runs during the full window.

### Package 5 — Refresh neutral evaluation and agent-level capability evidence
| Task | Scope | Status |
| --- | --- | --- |
| CG-09 | `aether/core/e4_producer.py` deterministic E4 evidence producer; shadow-only, no publication or execution authority | implemented_shadow_only |
| CG-13 | Host-side TypeScript `tsc --noEmit` gate before sandbox execution, with bounded diagnostics repair | implemented_verified_pending_package_order |
| EV-02 | Admission-prefilter forecast integration; implementation and test evidence not yet independently verified in this ledger | documented_pending_verification |
| EV-03 | E4-measurable target filtering; implementation and test evidence not yet independently verified in this ledger | documented_pending_verification |
| EV-06 | Candidate process/quality evidence attribution; implementation and test evidence not yet independently verified in this ledger | documented_pending_verification |
| EV-07 | Deterministic operation-count evidence; implementation and test evidence not yet independently verified in this ledger | documented_pending_verification |
| EV-08 | E4 baseline operation attribution and candidate filtering; implementation and test evidence not yet independently verified in this ledger | documented_pending_verification |

**Priority:** P1. **Status:** not started.

- [ ] A-12: regenerate the Lab evaluation report against the current Lab 0.14.31 code and current evidence; do not reuse the 0.14.3 snapshot as current.
- [ ] A-13: add agent-level capability evaluation, model-routing coverage, no-silent-downgrade checks and a calibrated Evolution Capability Index. Keep implementation claims evidence-backed in the requirements matrix.

**Acceptance:** a current signed report is reproducible from current evidence; capability comparisons are calibrated and cover the agent, not only candidate code or benchmark outcomes.

### Package 6 — Complete cross-agent transfer and provenance proof

**Priority:** P2. **Status:** not started.

- [ ] Add cross-agent knowledge-transfer validation with provenance-bound inputs, destination-side verification and rollback evidence.
- [ ] Complete lifecycle integration and fair capability comparison; update the requirements matrix only when code and exact-SHA tests demonstrate implementation.

**Acceptance:** transfer tests prove provenance, compatibility, destination behavior and rollback; partial requirements remain explicitly marked partial until proven.

### Execution rules

- Work packages in order from 1 through 6; do not pull future-package tasks forward.
- Do not mark a package complete without code, tests, exact-SHA CI and the required evidence artifacts.
- Keep the Lab neutral: it evaluates and records evidence but does not promote either agent.
- Preserve all private evidence. No cleanup, retention change, cap change or autonomy change without explicit owner authorization.

Historical execution notes moved to private `ecooorg/Aether-data/archive/superseded-docs/Aether_Reverse/NEXT_legacy_2026-12-22.md`.

## 5. Execution backlog

The actionable backlog is the set of task IDs and checkboxes inside Packages 1–6. Preserve existing IDs A-01–A-13, CG-09, CG-13 and EV-02/03/06/07/08. Do not create a second task ledger or duplicate status in technical documents.

## 6. Cross-project dependencies

- **Genesis:** synchronized `twin_genesis/` and `twin_revers/` experimental copies, source/target manifests and receiver-side validation. Keep both evolution mechanisms independent.
- **Lab:** neutral candidate evaluation, evaluator provenance, receipt continuity and independent post-check. Lab has no promotion authority.
- **Aether-data:** private Lab/ACE ledgers, Reverse memory, Arena artifacts, logs and archives. Use documented authenticated mounts only; never copy private contents into public repositories.
- **Aether:** canonical cross-project milestone sequence and shared normative document publication.

## 7. Acceptance criteria

- Each package's explicit acceptance criteria must be met before advancing.
- Implementation, negative behavior, tests, exact-SHA CI and evidence must agree.
- Cross-evolution receipts bind exact source, target, patch, evaluator and post-check digests.
- Receiver application, when separately authorized and implemented, is restricted to isolated `twin_genesis/` and `twin_revers/` copies; no live `main` mutation.
- A 72-hour GREEN qualification requires uninterrupted, fresh, both-direction evidence; a successful component workflow or empty patch set is not qualification.
- Private data remains private and all size/retention guards remain unchanged.

## 8. Risks and blockers

- A full Aether-data restore rehearsal is not recorded.
- The latest previously available Lab evaluation report is stale relative to current Lab code; regenerate from current evidence.
- Fresh accepted candidates and both-direction post-check receipts are outstanding.
- The 72-hour continuity qualification is not met.
- Whole-agent capability evaluation, calibrated ECI and full cross-agent knowledge-transfer proof remain incomplete.
- Keep `evolution_enabled: false` and `test_evolution_enabled: false`; do not run legacy test-evolution, enable Stage B, promote candidates to `main` or prune private data.
- A2 describes runtime autonomy only and grants no self-evolution authority.

## 9. Evidence and verification

- Documentation baseline before this queue restructure: `27d327522ec7f77574db2c3064ea49d8fcb300d2`.
- Prior package and CI evidence is retained in the package descriptions above; historical execution notes remain in private `ecooorg/Aether-data/archive/superseded-docs/Aether_Reverse/NEXT_legacy_2026-12-22.md`.
- The current NEXT restructure requires the Structure, Capabilities and Supply chain workflows to pass on its exact SHA. A green workflow on an older SHA is not evidence for this commit.
- Run IDs and exact SHAs belong here only when they change an active task's acceptance evidence; do not paste full logs.
- CG-13 targeted verification on source SHA `f559b5cf69ed9951c4df6d8049c1cc76ad6e9dc6`: the Aether CI `Run Gemini and SIIE regression tests` step passed with `tests/aether/test_candidate_generation.py` included; Capabilities run `51384271468` attempt 2 passed. This verifies the host-side `tsc --noEmit`/bounded-diagnostics tests. Keep the task in progress until Package 5 is reached under the required Package 1–4 execution order.

### 9.1 Current verification snapshot — 2026-12-23 18:10 UTC

- Current `main` HEAD: `1a956229c430453ab6d66a02846f04290556197b` (latest commit persists cognitive state). The latest full code/workflow verification SHA is `61fcb0ac9e85b7d7bf26be50736db494ef42cee8`.
- On that code SHA, Aether CI `51391465417`, Structure `51391465224`, Supply chain `51391465198`, Capabilities `51391465192`, Source payload size guard `51391465185` and Twin pair sync `51391465454` all passed.
- Lab submission run `51403229784` completed on current HEAD and wrote 6 submissions (artifact `17691709836`). This confirms submission production/upload only; it does not establish Lab acceptance, receiver application, an accepted round or 72-hour qualification.
- Genesis Lab submission run `51403229037` wrote 0 submissions because the Lab task manifest was not published. Therefore a balanced paired batch is not yet available.
- Keep Packages 2–5 open where acceptance requires fresh accepted candidates, both-direction post-check receipts, current neutral evaluation and independent continuity evidence. `qualified_72h=false` remains mandatory.
- Historical references above to `arena_target/` describe retired runs and must not be interpreted as current targets. `twin_genesis/` and `twin_revers/` are canonical.
## 10. Next transition

Complete Package 2's remaining fresh accepted-round and both-direction post-check evidence. Do not start Package 3 until Package 2's explicit acceptance criteria are met. Continue only within the existing isolated-target and fail-closed safety boundaries.
