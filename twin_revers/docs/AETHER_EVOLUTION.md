# Cognitive subsystem source-evolution protocol

## Scope and authority

This protocol governs the optional Python cognitive subsystem inside the independent Reverse research platform. It does not define a production deployment path, a Genesis integration or Lab promotion authority. Lab evaluates evidence; it does not authorize source mutation. Current enablement is determined only from `aether/config/settings.yaml` and the runtime policy state.

Motivation scores, Research Goals, reflections, model output and Critic approval are proposals or diagnostic evidence. None can enable evolution, change protected paths, alter allowlists, lower thresholds, change autonomy levels or authorize a commit. A separate explicit Owner decision is required before any source-mutation activation.

## Candidate proposal contract

A proposal identifies exactly one allowlisted target file, one intervention, an expected effect and explicit risks. The Critic evaluates the target against protected paths, the configured allowlist and historical-risk policy. Its acceptance threshold is read from configuration; callers cannot substitute `approved: true` for the numeric check.

## Patch and workspace boundary

- Accept only one target-bound unified diff for the prevalidated allowlisted file.
- Normalize the documented JSON patch field, Gemini content-part wrapper, raw/fenced unified diff and supported target-bound hunk form.
- Reject malformed hunk counts, ambiguous wrappers, file creation/deletion, rename, binary or mode changes, path traversal, multiple files and any target that does not resolve to the prevalidated file.
- Apply the patch only inside a detached Git worktree. The patch file must be inside the sandbox-visible worktree, checked before application and removed afterward; failed application restores the authorized target.
- Candidate commands run in a networkless Docker sandbox with no host secrets or Git metadata, bounded writable storage, memory/CPU/process limits, hard timeout and bounded output.

## Validation gates

Baseline and candidate run the same dependency installation, build, test and relevant Python validation commands in the isolated environment. Compare candidate behavior and validation runtime against the baseline. No protected path, workflow, configuration gate or authorization policy may be modified by a candidate. Remote rollback mechanics must be independently verified before any source-mutation activation.

## Publication and rollback

Publication is a fast-forward-only direct child of the inspected `main` SHA. Before push, re-check that `origin/main` has not moved. No pull request or long-lived branch is created. After publication, dispatch the required CI, Capabilities, Structure and Supply Chain workflows and wait for results bound to the exact published SHA.

Missing, failed, stale or timed-out checks fail closed. A failed post-push gate triggers a narrowly scoped rollback request; the result is `rolled_back` only after the revert is observed. Distinguish `applied`, `applied_unverified` and `applied_unlogged` from verified rollback. Never label an ambiguous push as a local rollback.

## Evidence and recovery

Every proposal, candidate diff, validation, remote workflow and rollback record binds the repository, exact base/candidate/published SHA, target path, evidence IDs and artifact digests. Hash-chain or signature checks establish integrity only within their declared trust boundary. A local bare-remote test does not substitute for a disposable GitHub failure drill.

## Non-goals

This protocol does not authorize live-core promotion, change the default execution mode, make the model a security boundary or guarantee hostile-code containment beyond the tested sandbox properties. The runtime configuration and Owner authorization remain controlling.
