## 4.176 — Archive retired metadata and align documentation

Archived retired Arena target receipts and manifests, removed generated Markdown proposal renderings from the active docs tree, and corrected documentation indexes and evidence anchors. No runtime autonomy, execution or promotion authority changed.

## 4.175 — Adopt four-lane twin evolution

Retired the arena_target sync/apply lane, added verified twin-pair synchronization for Genesis and Reverse snapshots, and aligned the four executor/target lanes. Live-source self-evolution remains disabled.

## 4.174 — Adopt canonical Aether documentation publication

Updated Shared Core to v8 and replaced the divergent Reverse role/lifecycle copies with the canonical Aether specifications. Reorganized publication ownership around Aether and retained Reverse-specific authority requirements in AGENTS.md. No runtime autonomy or promotion authority changed.

## 4.173 — Unify the local execution queue structure

Moved the shared cross-project milestone checklist to the canonical Aether Development Roadmap. Reorganized Reverse NEXT into the common ten-section structure while preserving all six ordered packages, task IDs, package evidence, safety flags and blockers. Updated the readiness parser and structure contract for nested package headings. No runtime autonomy or promotion authority changed.

## 4.172 — Reconcile verified safety and evaluation status

Updated the active execution checklist only where current source, isolation contracts and exact-SHA evidence support completion. Kept cross-evolution acceptance, operational health, whole-agent evaluation and restore qualification open. No runtime authority or promotion behavior changed.

## 4.171 — Target cross-evolution candidates to measured modules

Run independent bounded candidate batches against the Genesis `ParentSelector` module measured by Lab, instead of spending the candidate budget on unrelated files. Each attempt receives its own seed and critic gate; no live-core code or promotion authority changed.

## 4.170 — Align cross-evolution target evidence

Bind Reverse author reports to the exact `genesis/arena_target` path and keep per-file candidate instructions causally aligned with the measured parent-selection objective. Added focused regression tests; no live-core or promotion authority changed.

## 4.169 — Fix twin-apply CLI package resolution

Made the twin-apply entry point resolve the repository package when executed directly, added a subprocess regression test without `PYTHONPATH`, and trigger the receiver workflow when its implementation changes. The live core remains untouched.

## 4.168 — Correct model-profile manifest conformance test

Corrected the Reverse conformance test to validate canonical manifest-field coverage against the runtime model profile while allowing its additional exact-revision field. No routing behavior or authority changed.

## 4.167 — Add common agent contract manifest and runtime conformance test

Added the canonical Genesis/Reverse agent contract manifest and a test that verifies the Reverse role, model-profile, handoff and lifecycle runtime maps to the shared schema. The implementation remains architecturally independent from Genesis.

## 4.166 — Add committed model-profile registry

Added a strict read-only loader for the committed MR0–MR3 profile registry, including schema validation, immutable model revisions, provenance digests and expiry fields. The registry remains empty until independently measured profiles are committed, so live routing fails closed rather than using unqualified fallback models.

## 4.165 — Bind Aether role adapters to exact qualified Gemini models

Added a routed Gemini API entry point that retries configured credentials only for the exact model selected by evidence-backed routing, without model-cascade downgrade. Added seven distinct role adapters that bind role contracts to JSON-only untrusted outputs. No unmeasured profile is automatically qualified.

## 4.164 — Complete transfer decision rollback receipt schema

Added the rollback result digest and independent verifier identity to the immutable TransferDecision record so the canonical decision digest and private append-only ledger persist all five supported decision states. Corrects the 4.163.0 preflight failures.

## 4.163 — Add receiver-side transfer validation and private decision ledger

Added independent transfer identity, provenance, schema, dependency, path-safety, baseline, environment, test, evaluator and rollback-snapshot checks. Persisted all five decision states in a private Aether-data SQLite ledger with append-only triggers and a SHA-256 hash chain; no public fallback or candidate execution. Updated release review markers.

## 4.162 — Add bounded lifecycle orchestration and align release markers

Added the bounded Coordinator → Researcher → Strategic Architect → Critic → Engineer → Evaluator → Critic → Coordinator lifecycle with receiver-verified handoffs, bounded rework, independent Evaluator/final Critic model-profile exclusion and an external-acceptance terminal state. Updated all release-review markers after the 4.161.0 CI run passed 777 tests but found a stale docs/INDEX.md version reference. No self-evolution or promotion authority is enabled.

## 4.161 — Align the agent instruction version with the product release

Updated the current product-version reference in AGENTS.md and NEXT.md to 4.161.0 after the 4.160.0 exact-SHA run passed 777 tests and exposed the stale 4.159.0 instruction reference. No runtime policy or evolution authority changed.

## 4.160 — Add independent model-routing and role contracts

Added an Aether-specific evidence-backed model registry and fail-closed MR0–MR3 router, seven distinct least-authority role contracts and execution adapters, and digest-bound receiver-verified handoffs. No provider integration, model qualification, self-evolution or promotion authority is enabled by this contract alone.

## 4.159 — Make the two-stream objective explicit and diversify author prompts

The Reverse author prompt now includes its run seed and the calibrated per-stream minimum gain threshold, explicitly forbidding a fresh-set gain that regresses the hidden-anchor stream. The acceptance threshold remains unchanged; the Critic and receiver gates remain authoritative.

## 4.158 — Correct patch-extraction lint and retain failure reasons

Split the patch-extraction reason expression flagged by Ruff while preserving the unique-context algorithm, 16 KiB edit limit and explicit failure reporting. No candidate acceptance threshold or promotion gate changed.

## 4.157 — Preserve unique patch context and report extraction failures

Fixed both native Arena author paths to expand the find context until it is unique within the target file, subject to the existing 16 KiB edit bound. Patch extraction failures are now recorded in the author report instead of silently dropping an accepted candidate. Acceptance thresholds, Critic gates and promotion authority are unchanged.

## 4.156 — Bind both native author reports to source and evaluator provenance

Both Genesis and Reverse native Arena author reports now include the exact workflow source commit and Lab evaluator revision/version. Missing or malformed provenance fails closed. Added regression tests for valid and missing provenance; no acceptance threshold, Critic gate or promotion authority changed.

## 4.155 — Restore the complete Arena author workflow

The 4.154.0 workflow-file trigger was malformed and failed before job execution; no candidate was generated or applied by that run. Restored the full author workflow and retriggered it through its documented push path. This release changes no candidate gates, evaluation thresholds or promotion authority.

## 4.154 — Refresh bounded cross-evolution candidate generation

Triggered the existing read-only Arena author workflow through its documented workflow-file push path after Package 2 receiver/evaluator verification. No candidate was applied to either live tree; acceptance remains subject to Lab evaluation and receiver-side post-check.

## 4.153 — Record Package 2 implementation and receiver-target synchronization

Updated the execution ledger with the Genesis target sync and its passing CI, plus the Lab read-only receipt-continuity verifier and successful phase-0 monitor report. Package 2 remains open until a fresh accepted cross-evolution round is applied and independently post-checked in both directions; no acceptance is inferred from a green monitor with zero applied receipts.

## 4.152 — Accept Package 1 on exact-SHA private-store verification

Package 1 is accepted on Reverse SHA 447f1b67a9303333add5cb92c074a116add9d257. Aether CI, Capabilities, Structure, Supply chain, source-size guard, measurement and sleep checks passed on that SHA. Both private readers, sparse read-only checkouts, symlink/path containment and the public-artifact boundary were verified. Package 2 is now unblocked; its fresh accepted-round requirement remains open.

## 4.151 — Restore all documented evolution task IDs to the active ledger

Added explicit pending-verification rows for EV-02, EV-03, EV-06, EV-07 and EV-08 referenced by the evolution contract, preventing documentation from silently implying verified implementation. Added a regression assertion that these items remain open until code, tests and exact-SHA evidence are recorded. Aligned release metadata to 4.151.0.

## 4.150 — Enforce pending evidence status for pre-sandbox type-check

Added a regression assertion that the CG-13 host-side TypeScript type-check remains explicitly tracked as implemented but pending exact-SHA verification until its full evidence chain is present. Aligned the release metadata to 4.150.0. No runtime behavior or authority changed.

## 4.149 — Restore CG-13 task traceability and enforce active documentation budget

Added the existing host-side TypeScript pre-sandbox type-check and bounded diagnostics-repair implementation to the active task ledger with implementation-pending-CI status. Removed two superseded architecture sections whose full historical text is retained in private Aether-data. No runtime behavior, safety gate, or authority changed.

## 4.148 — Repair documentation ledger assertions and align release metadata

Restored the active task-ledger entries and exact-SHA verification marker required by repository checks, and reduced the Owner Console contract below its enforced documentation budget without changing runtime behavior. Aligned all version carriers to 4.148.0. No security gate, private-data boundary, or evolution authority changed.

## 4.147 — Verify private Lab symlink containment in both readers

Added a regression test proving the initiative reader rejects a symlink that resolves outside the mounted private Lab ledger, matching the existing submission-reader containment test. No access fallback, credential scope, data path, or evolution authority changed.

## 4.146 — Target the isolated Genesis parent selector without widening limits

Native Cross-Evolution now prioritizes `src/aether_genesis/parent_selection.py`, a focused module extracted from the larger Genesis evolution engine. The default 50 KB per-file candidate cap and 20 MiB whole-tree ceiling remain unchanged. Added regression coverage proving priority selection while excluding oversized non-priority files. The receiver snapshot must be synchronized before the next acceptance round. No security gate or promotion authority changed.

## 4.145 — Prioritize the measured Genesis parent-selector target

Native Arena now prioritizes `src/aether_genesis/evolution.py`, the module containing the Lab-measured `ParentSelector`. The exact priority target may be up to 80 KB; all other candidate files retain the 50 KB limit and the 20 MiB project-tree ceiling is unchanged. Added regression coverage for deterministic target priority and disposable candidate isolation. No publication authority or security gate changed.

## 4.144 — Restore four-repository documentation parity

Restored the shared self-improvement system specification and traceability matrix to the exact common revisions present in Genesis, Lab and private Aether-data. Removed shared files from Reverse-only documentation assertions; current Reverse queue and local documentation checks remain enforced. No safety or promotion authority changed.

## 4.143 — Restore current queue-based capability verification

Replaced capability checks that referenced the retired `docs/ROADMAP.md` with checks against active documentation and `NEXT.md`; synchronized repository guidance, documentation references and release metadata with the current queue. No security gate, self-evolution flag or promotion authority changed.

## 4.142 — Include Lab evaluator version source in Arena checkout

The native Cross-Evolution workflow now checks out Lab's `polygon/` package alongside the Arena runner and configuration. This preserves exact evaluator-version provenance during independent candidate post-checks and prevents false `FileNotFoundError` rejections. No evaluation or security gate is bypassed; production self-evolution remains disabled.

## 4.141 — Digest-bound cross-arena receipts

Reverse now binds each applied twin patch to exact Lab result and patch bytes, baseline/result tree digests, and Lab evaluator provenance. The receiver workflow attaches the independent post-check receipt to `APPLIED.json`; missing evaluator provenance fails closed. Live core and self-evolution remain untouched.

## 4.140 — Owner-approved 500 MiB Aether-data ceiling

Raised Reverse's fail-closed Aether-data source-tree guard and configured limit to 500 MiB, aligned with Lab's projected store-write ceiling. This changes only the authorized capacity boundary; it does not prune data, alter retention, or enable self-evolution.

## 4.139 — Authenticated private Lab task and feedback reads

Reverse now reads Lab tasks and judged feedback only from the explicitly mounted private Aether-data store. The submission and initiative paths fail closed when the private store is unavailable and reject path traversal; both workflows use the existing scoped read credential with sparse checkout. No private ledger content is copied into Reverse artifacts or public repositories. Self-evolution remains disabled.

## 4.138 — Repair stale documentation links

Updated architecture and capability documentation to link to the active `NEXT.md` queue instead of the removed ROADMAP file. This repairs the repository Structure gate without restoring a duplicate roadmap.

## 4.137 — Arena target synchronization and rollback paths

Rebuilt the Reverse receiver snapshot at the canonical `arena_target/` path and corrected the independent rollback drill to restore that same target. Added workflow contract tests. No production or test self-evolution was enabled.

## 4.136 — Documentation source-of-truth and archive cleanup
AI-only documentation and tooling cleanup: made `AGENTS.md` the sole instruction entry point and removed the duplicate root README; archived the superseded Aether specification, GROUND/TRACE and product roadmaps, audit log, execution checkpoint, operations guide and retired self-evolution policy in private Aether-data; removed obsolete documents and tests that asserted historical snapshots; made `NEXT.md` the active task queue and changed the readiness dashboard and six-hour digest to read it; aligned Owner authority wording with AI-chat-only decisions; corrected current runtime-state tests to inspect settings/autonomy files rather than prose; fixed links and removed retired workflow references. Shared Core and all safety gates remain unchanged; no self-evolution or promotion authority was enabled.

## 4.135 — Diagnostics freshness and workflow signal quality
The collector now flags stale private Lab status snapshots, ignores skipped self-heal runs and its own collector run when identifying current activity, and only raises workflow warnings for actionable failures.

## 4.134 — Snapshot after successful Worker deployment
The diagnostics collector now publishes an initial snapshot after a successful authenticated Worker deployment; subsequent refreshes remain owner-session-triggered and rate-limited.

## 4.133 — Initial diagnostics snapshot on deployment
The read-only diagnostics collector now also runs after an owner-authored change to its workflow file, providing a first snapshot immediately after initial deployment; ongoing refresh remains owner-session-triggered and rate-limited.

## 4.132 — Follow Control Center asset redirects
The Worker smoke test now follows the expected static-asset redirect before validating the Control Center document and its final response code.

## 4.131 — Worker deployment verification
Added explicit status diagnostics to the Worker smoke checks so the private diagnostics API and Control Center static asset are independently verified.

## 4.130 — Control Center hardening
Corrected collector workflow secret interpolation, made rollback counts explicit, and added Reverse's latest attempt to the event timeline. The v1 dashboard remains read-only.

## 4.129 — Aether Control Center v1
Owner-only read-only diagnostics for Reverse, Genesis and Lab; authenticated Worker API; on-demand snapshot collector; encrypted short-lived cache; overview, agent metrics, private Lab aggregates, consistency warnings and experiment timeline. No agent execution or state mutation.

## 4.128 — Archive guard test
Docs only: added regression checks that superseded launch plans stay out of active paths and instructions.

## 4.127 — Documentation cleanup
Docs only: kept NEXT.md within its UTF-8 budget; no runtime changes.

## 4.126 — Checkpoint cleanup
Docs only: restored checkpoint headings without duplicating task status.

## 4.125 — Test cleanup
Docs only: removed test dependency on an archived plan.

## 4.124 — Reference cleanup
Docs only: removed active links to archived plans.

## 4.123 — Archive superseded documents
Docs only: moved stale plans and dated snapshots to private Aether-data.

## 4.122 — Documentation map size correction

Docs only: condensed the navigation index to comply with its existing size budget. No runtime changes.

**Verification:** exact-SHA checks pending.

## 4.121 — Model-tier terminology clarification

Docs only: use MR0–MR3 for model requirements, distinct from Reverse's L0–L3 preservation scale. No runtime changes.

## 4.120 — Self-improvement documentation

Docs only: added system, routing, roles, lifecycle, capability, memory and compliance specifications plus the requirements registry. No runtime changes.

## 4.119 — Initiative trace (shadow)

- Historical release details are retained in Git commit history.

## 4.118 — Shared Core v5

- Historical release details are retained in Git commit history.

## 4.117 — memory.db merge driver; nightly sleep no longer cancelled

- Historical release details are retained in Git commit history.

## 4.116 — Shared Core v4

- Historical release details are retained in Git commit history.

## 4.115 — main is the only permanent branch (Core C2)

- Historical release details are retained in Git commit history.

## 4.114 — AGENTS.md: Shared Core v2 and current evolution state

- Historical release details are retained in Git commit history.

## 4.113 — AGENTS.md: shared core plus project rules

- Historical release details are retained in Git commit history.

## 4.112 — Owner rule 1: data retention

- Historical release details are retained in Git commit history.

## 4.111 — Chat records kept permanently; OIDC-only export

- Historical release details are retained in Git commit history.

## 4.110 — A2 report retried; chat test race

- Historical release details are retained in Git commit history.

## 4.109 — Event-driven A2 and a continuous test-evolution chain

- Historical release details are retained in Git commit history.

## 4.108 — A1 shadow run and rollback drill toward live evolution

- Historical release details are retained in Git commit history.

## 4.107 — Chat history without key enumeration

- Historical release details are retained in Git commit history.

## 4.106 — Caller-attributed CPU profile in prompts; core-util admitted

- Historical release details are retained in Git commit history.

## 4.105 — Retained evolution lineage, wider targets, live initiative

- Historical release details are retained in Git commit history.

## 4.104 — Chat API audit fixes: bounded bodies, real storage errors, per-record writes, atomic send limit

- Historical release details are retained in Git commit history.

## 4.103 — External scheduler starts recognised by who started them

- Historical release details are retained in Git commit history.

## 4.102 — Audit fixes: lab submissions run the commit they name, transient npm signature retry, explicit rollback refusals

- Historical release details are retained in Git commit history.

## 4.101 — Grounding probe passes the controlled-execution path gate again

- Historical release details are retained in Git commit history.

## 4.100 — Chains no longer idle for their slot

- Historical release details are retained in Git commit history.

## 4.99 — Owner rules: direct-to-main and Actions-minutes economy

- Historical release details are retained in Git commit history.

## 4.98 — Nightly sleep no longer fails on a memory.db rebase conflict

- Historical release details are retained in Git commit history.

## 4.97 — Lab adapter spreads over tasks; sleep summary survives a slow API

- Historical release details are retained in Git commit history.

## 4.96 — Lab adapter retries lost slots on another task

- Historical release details are retained in Git commit history.

## 4.95 — Lab adapter submits 6 candidates per hour

- Historical release details are retained in Git commit history.

## 4.94 — Lab adapter states the lab's task properties

- Historical release details are retained in Git commit history.

## 4.93 — C5 sampler kept identical to Aether_Genesis

- Historical release details are retained in Git commit history.

## 4.92 — C5 sampler counts guard-skipped runs as skipped

- Historical release details are retained in Git commit history.

## 4.91 — Health check watches the lab chain

- Historical release details are retained in Git commit history.

## 4.90 — Sandbox enforces memory and CPU limits

- Historical release details are retained in Git commit history.

## 4.89 — Lab adapter actually runs

- Historical release details are retained in Git commit history.

## 4.88 — Lab submission chain guard fixed

- Historical release details are retained in Git commit history.

## 4.87 — MIT license

- Historical release details are retained in Git commit history.

## 4.86 — Memory database budget 16 MiB

- Historical release details are retained in Git commit history.

## 4.85 — Aether_Lab adapter uses Reverse's own mechanisms

- Historical release details are retained in Git commit history.

## 4.84 — Lab submission chain never forks

- Historical release details are retained in Git commit history.

