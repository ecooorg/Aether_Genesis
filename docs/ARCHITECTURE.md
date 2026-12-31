# Aether Genesis — Architecture of the original

This is the frozen original in `src/aether_genesis/`. The half of the champion in `champion/` belongs to the closed line of number sequences; its description is in private `Aether-data` (`archive/documentation-cleanup/2026-12-29/Aether/docs/`).

Architecture decisions that change these boundaries require an evidence-backed decision record.

## 1. System boundary

Aether Genesis is standalone. Predecessor repositories are reference implementations and optional future integration sources, not runtime dependencies.

Three trust zones:
1. **Trusted control plane:** orchestration, policy enforcement, experiment records, evaluator interfaces and promotion decisions.
2. **Untrusted research plane:** generated hypotheses, candidate code, tools and experiments. Runs in isolated workspaces with explicit resource budgets.
3. **Evidence plane:** experiment records, evaluator outputs, artifact hashes, lineage and audit events.

No research-plane component may grant itself permissions or write directly to the trusted runtime.

## 2. High-level flow

Observe → Detect capability gap → Generate goals → Form competing hypotheses → Select experiment → Generate candidate → Sandbox execution → Independent evaluation → Compare with parent and baseline → Archive or reject → Consolidate evidence → Schedule next cycle.

Archiving and promotion are separate operations.

## 3. Bounded contexts

| Context | Responsibility | Initial boundary |
|---|---|---|
| Cognitive Runtime | Coordinate reasoning and task execution | No direct source mutation |
| Event & Evidence Contracts | Typed, versioned records | Schema validation |
| Self-Observation | Collect outcomes, failures, costs and uncertainty | Read-only telemetry |
| Capability Assessment | Detect persistent capability gaps | Emits hypotheses, not patches |
| Goal & Hypothesis Engine | Propose measurable objectives | Falsifiable tests required |
| Research Orchestrator | Schedule experiments and budgets | Enforces quotas and cancellation |
| Learning Engine | Acquire and verify reusable skills | Checker-backed acceptance |
| Evolution Engine | Generate candidate variants | Isolated workspaces only |
| Population Archive | Preserve lineages and diverse candidates | Content-addressed artifacts |
| Novelty Search | Explore behaviorally distinct candidates | Cannot bypass quality gates |
| Evaluation Engine | Correctness, generalization and regression tests | Independent of generator |
| Evolution Memory | Learn from prior attempts and lineages | Evidence-linked retrieval |
| Governance | Policy, approval, rollback and audit | Fail closed |
| Integration Adapters | Models, tools, repositories and storage | Least privilege |

## 4. Candidate lifecycle

PROPOSED → GENERATED → SANDBOXED → EVALUATED → ARCHIVED or REJECTED.

ARCHIVED → PROMOTION_REVIEW → CANARY → OWNER_AUTHORIZED_DEPLOYMENT.

Candidates cannot skip states. Failed, timed-out or incomplete evaluations are never successes.

## 5. Evaluation model

Compare every candidate with its parent, a stable baseline, protected regression suites, held-out tasks and resource budgets.

Metrics: correctness, generalization, transfer, regression, robustness, efficiency, reproducibility and behavioral novelty. Thresholds are task-family-specific and versioned. Aggregate scores must not hide severe regressions.

## 6. Evolution strategy

Support lineage-aware parent selection and quality-diversity exploration. Start with simple deterministic strategies. Add islands, MAP-Elites, novelty metrics, adaptive sampling and meta-evolution only behind interfaces and evaluate them against baselines.

## 7. Memory model

- Episodic: events and experiment trajectories.
- Semantic: evidence-backed claims and relationships.
- Procedural: verified skills and executable procedures.
- Evolutionary: candidate lineages, interventions and outcomes.
- Working: short-lived context for an active cycle.

Every durable claim links to provenance, timestamps, schema version and evidence hashes. Unverified model output is never silently promoted to trusted knowledge.

## 8. Implementation authority and specialized contracts

This document defines stable system boundaries, control flow and architectural invariants. It does not maintain an implementation sequence, capability inventory or current implementation-status report.

- The stages of the project are defined only by the [development plan](https://github.com/ecooorg/Aether/blob/main/docs/DEVELOPMENT_PLAN.md).
- Tasks are only in [AETHER_PROGRESS.json](https://github.com/ecooorg/Aether/blob/main/AETHER_PROGRESS.json) of ecooorg/Aether; the root [NEXT.md](../NEXT.md) points there and keeps no list.
- Current implementation behavior is established from source code, configuration, schemas, workflows, tests and exact-SHA CI/evidence—not from architecture prose.

Specialized technical contracts own their respective details:

| Area | Technical contract |
|---|---|
| Evidence ledger, artifact provenance and evaluation | [EVIDENCE_AND_EVALUATION.md](EVIDENCE_AND_EVALUATION.md) |
| Provider adapters, model profiles and request boundaries | [MODEL_PROVIDERS.md](MODEL_PROVIDERS.md) |
| Declarative skill learning and transfer | [LEARNING_AND_TRANSFER.md](LEARNING_AND_TRANSFER.md) |
| Strategy experiments and meta-learning | [META_LEARNING.md](META_LEARNING.md) |
| Candidate execution and security gates | [AUTONOMOUS_SECURITY_GATES.md](AUTONOMOUS_SECURITY_GATES.md) |

These documents define bounded technical contracts; none is a second roadmap, task queue or implementation-status ledger.

## 9. Non-goals

Unrestricted self-modification; autonomous changes to production repositories; self-granted credentials or permissions; treating self-reported confidence as evidence; dependence on one model vendor, agent framework or database.
