# Strategic Evolution Injections

## Purpose

Strategic Evolution Injections are manually requested batches of high-leverage engineering tasks prepared by a capable external assistant or model. They complement—not replace—the autonomous discovery and mutation processes in Aether_Reverse and Aether_Genesis.

The objective is to surface well-researched, technically specific opportunities beyond small mutations. A proposal is a hypothesis, never evidence of improvement and never permission to bypass an agent's architecture, evaluator, security gates, or owner authorization.

Package preparation is Owner-directed: no automatic research call, recurring schedule, or fixed interval is defined here. After Owner-approved handoff, bounded intake is automated as described below.

## Assistant trigger and default output

When the Owner asks for a new strategic injection batch, follow this document in full. Unless the Owner specifies another size, prepare **one package containing 100 distinct injections**.

The assistant must not fill the quota with shallow paraphrases. If 100 genuinely distinct, evidence-grounded proposals cannot be produced, report the number that meet the quality bar and explain the shortfall; do not pad the package.

A batch may be prepared by one strong assistant or by several independent strong models. If several models contribute, preserve per-proposal authorship/model provenance where available, then deduplicate and critically review the combined set. The model that proposes an item is not its evaluator.

## Required research before drafting

1. Read this protocol and the relevant instructions in the target repository's `AGENTS.md`.
2. Read each target project's `AGENTS.md` for mission, authority and safety boundaries; read its root `NEXT.md` for local task order; use Aether's `AETHER_DEVELOPMENT_ROADMAP.md` only for cross-project milestone sequence. Derive implementation/runtime status from current code, configuration, workflows, tests and exact-SHA evidence. Consult capability or architecture documents only for unique technical context, never as status authority.
3. Review recent cross-evolution and self-evolution evidence available in Aether_Lab, including rejected candidates, failure reasons, baselines, accepted changes, regressions, and open limitations. Use the latest verifiable state, not stale summaries.
4. Identify bottlenecks that explain low-value or repetitive mutations. Distinguish a measured problem from a hypothesis.
5. Consider opportunities at multiple levels: algorithms, representations, memory and retrieval, planning, search, evaluation, causal diagnosis, experiment design, robustness, observability, resource efficiency, and entirely new capabilities.
6. Do not expose, copy, or embed secrets, credentials, private user data, or protected/hidden evaluation material in a public repository or package. Refer to protected evidence by safe identifiers and aggregate findings only.

If current evidence or source access is unavailable, mark the affected claims as unverified and do not invent findings.

## What counts as one injection

Each injection must be a concrete, independently trackable engineering task—not a vague aspiration, feature slogan, generic prompt, or bare code patch. Each record must contain:

- `id`: stable batch-local identifier, e.g. `SI-001`.
- `title`: concise and specific.
- `target`: Reverse, Genesis, Lab-supporting, or separately described target-specific variants.
- `problem_statement`: the observed limitation and its impact.
- `evidence`: file paths, test names, run IDs, metrics, or explicitly labelled inference; distinguish verified facts from hypotheses.
- `hypothesis`: why the proposed change should improve a measurable outcome.
- `primary_design`: a technically detailed preferred solution, including relevant components/interfaces and data flow.
- `alternatives`: at least one credible alternative and why the primary design is preferred; include a materially different approach when appropriate.
- `implementation_steps`: bounded, ordered steps that an agent can execute.
- `acceptance_criteria`: measurable success criteria, baseline comparison, regression floors, and explicit rejection conditions.
- `tests_and_experiments`: unit, integration, adversarial, ablation, or benchmark scenarios needed to establish the claim.
- `risks_and_constraints`: compatibility, security, resource, data, and architecture risks.
- `rollback`: how to revert safely and verify restoration.
- `dependencies`: prerequisites and blocking decisions.
- `novelty_and_overlap`: why this is distinct from other items and existing work.
- `provenance`: preparing assistant/model, preparation date, source revisions inspected, and any uncertainty.

A strong item states what to build, where it belongs, why it is likely to help, how to test it, and what result would disprove the hypothesis.

## Diversity and quality control for a 100-item package

- Make the 100 items meaningfully distinct. Group them into coherent themes, but do not count substeps, parameter variants, or renamed versions as separate injections.
- Cover both incremental improvements and ambitious capability expansions. Include foundational work where it unlocks several later improvements.
- Do not assume every idea should be implemented in both agents. Respect their independent architectures and evolutionary strategies.
- Where a concept is relevant to both agents, provide separate Reverse and Genesis designs or explain the different adaptation paths. Never prescribe a shared internal evolution mechanism.
- Prefer high expected value, testability, feasibility, and strategic leverage over novelty for its own sake.
- Identify dependencies and order-sensitive items. Do not disguise a multi-quarter programme as one small task.
- Include negative hypotheses and measurement improvements where useful; better detection of ineffective changes is itself valuable.
- Deduplicate against existing code, roadmaps, open issues, previous injection batches, and other items in the current batch.
- Conduct a critical review: challenge assumptions, look for simpler solutions, identify likely failure modes, and remove proposals whose benefits cannot be tested.
- Score each item (for example 1–5) for expected impact, evidence strength, feasibility, and testability. Scores prioritize review; they do not authorize execution.

## Package format and handoff

Produce an AI-readable specification plus a machine-readable representation (JSON or JSONL) with the same semantics. Include a manifest containing:

- package ID and preparation date;
- requested and delivered item counts;
- source repositories and exact revisions inspected;
- contributing models/assistants where known;
- item IDs, target assignments, and dependency graph;
- deduplication and quality-review summary;
- known evidence gaps.

The Owner manually hands the package to Aether. The receiving agent must validate the package schema, provenance, target, dependencies, and item integrity before use. Malformed, duplicated, stale, unsupported, or unsafe items are quarantined or rejected with a reason; do not silently repair substantive content.

The package is a proposal queue, not a command to apply all 100 changes. Aether may prioritize, split, defer, adapt, or reject items based on its own architecture and current state. It should retain the original proposal and record any adaptation. No proposal may bypass the existing twin-only cross-evolution trial, candidate isolation, Lab evaluation, size limits, independent review, rollback, or release/promotion gates. An item that would require changing the current authorization boundary must be held for an explicit Owner decision.

## Execution and independent evaluation

- Reverse and Genesis process the injections independently using their own mechanisms and repository rules.
- Do not copy one agent's implementation into the other merely to create symmetry.
- Keep each injection linked to its candidate IDs, source digests, parent/baseline, tests, evaluator and suite versions, seeds/budgets, run IDs, verdicts, and rollback outcome.
- Lab remains the neutral evaluator. The proposer, implementer, and evaluator must not collapse into one self-approval role.
- A proposal is successful only when the required independent evaluation demonstrates improvement over a pinned baseline without violating protected capability floors or safety constraints.
- Rejected, inconclusive, timed-out, malformed, regressive, or unevaluated proposals are not successes. Preserve the reason and do not inflate success rates.
- The package size (100 by default) is a planning default, not an execution batch-size requirement. Agents may process work in safe bounded units under their existing budgets and gates.

## Learning from injections

Aether should learn from the full lifecycle, not merely receive a list of tasks. For every injection, preserve a structured outcome record:

1. Original proposal and provenance.
2. Agent-specific interpretation and implementation plan.
3. Accepted, adapted, deferred, rejected, failed, or inconclusive status.
4. Candidate and baseline identities, test/evaluation evidence, and measured deltas.
5. Failure and rejection reasons, regressions, resource cost, and rollback evidence.
6. Reusable lessons: which assumptions held, which mechanisms worked, which approaches failed, and under what conditions.
7. Links to follow-up experiments or later injections that build on the result.

Feed verified outcomes into Aether's existing learning/evidence stores and future strategy selection. Treat these as evidence-backed experience, not as automatic changes to model weights or proof that a model has become more capable. Aether may update learned policies, skills, search priorities, or memory only through its existing validation and governance paths. Never train on unverified claims as if they were successful outcomes.

Future assistants preparing a batch must review prior injection outcomes to avoid repeating failed ideas, identify successful patterns, and propose principled follow-ups. Preserve negative results: a well-documented failure can prevent repeated wasted experiments.

## Owner review

The Owner chooses when to request a package and inspect results. Review exact candidate/evaluator revisions, baselines, measured deltas, regressions and failure reasons. Never infer improvement from candidate generation or a green intake workflow.

## Non-goals

This protocol does not enable self-modification, weaken gates, grant Lab promotion authority, or require acceptance of any proposal.

## Automatic bidirectional intake

Package creation remains Owner-directed. Once an Owner-approved package is committed to `docs/strategic-injections/`, bounded intake processes tasks and records append-only results. Genesis and Reverse process the same package independently across `twin_genesis/` and `twin_revers/`; task target, twin manifest, executor identity and per-lane execution ID remain explicit. Invalid, stale, malformed, unsafe or failed proposals fail closed and are never counted as improvements.

Current intake is proposal-only: candidate trees are hash-bound isolated snapshots. No candidate execution, receiver application, promotion or live-source mutation is authorized. A green intake run proves only that a proposal was processed and recorded. Full sandbox execution, receiver apply/rollback and independent Lab post-check remain open.

## Relationship to the self-improvement lifecycle

An injection enters at Intake; it cannot bypass hypothesis review, bounded implementation, technical verification, independent evaluation, rollback or promotion gates. See `docs/SELF_IMPROVEMENT_LIFECYCLE.md`.

## Owner architecture decision — four-lane twin evolution (2026-12-23)

This section supersedes all earlier manual-only and `arena_target/` target instructions.
`arena_target/` is retired and must not be synchronized, mutated, or used for new
candidate generation or application. Historical run records may retain the name
as provenance only.

Both agents receive the same strategic package and each processes every applicable
item against both canonical snapshots:

1. Genesis → `twin_genesis/` (own Genesis copy).
2. Genesis → `twin_revers/` (competing Reverse copy).
3. Reverse → `twin_genesis/` (competing Genesis copy).
4. Reverse → `twin_revers/` (own Reverse copy).

The executor must never infer the target from its own identity. The task's explicit
target and the twin manifest determine the target. A `both` task fans out to both
twins. Each lane has a distinct execution ID and immutable provenance/receipt.
The two agents retain independent algorithms and model adapters.

Within a twin, agents may explore broad multi-file and architectural changes.
Candidate trees must be immutable snapshots until receiver validation; the apply
mechanism must support atomic full-tree replacement/patching with strict path
containment, symlink rejection, source-manifest validation, resource ceilings,
pre-apply snapshot, rollback and independent tests in disposable sandboxes.
Untrusted candidate code is never executed on the trusted GitHub runner.

The strategic injection intake currently creates inert proposals. It does not yet
prove that all four lanes have a production-ready apply pipeline. Until receiver
adapters, cross-repository twin distribution, sandbox execution, independent Lab
post-checks and rollback are wired and tested, the lane status is proposal-only.

The ultimate goal is to qualify safe self-improvement, not to enable it prematurely.
Live source trees remain immutable to this mechanism. Permission for agents to
change their own live code is a separate future gate requiring repeated replicated
quality gains, security/privacy regression evidence, adversarial testing, reliable
rollback/recovery, sustained continuity evidence, and explicit Owner authorization.

Finished packages live in Aether-data.
