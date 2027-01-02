# Documentation map

Read `AGENTS.md` first; it is the sole agent instruction entry point. This file is a subordinate locator for unique technical contracts only and does not define status, permissions or execution order. Tasks are only in [AETHER_PROGRESS.json](https://github.com/ecooorg/Aether/blob/main/AETHER_PROGRESS.json) of ecooorg/Aether, to which root `NEXT.md` points; implementation state is established only from code, configuration, workflows, tests and exact-SHA evidence.

| Topic | Authoritative document |
|---|---|
| Agent instructions and project rules | [AGENTS.md](../AGENTS.md) |
| Architecture | [ARCHITECTURE.md](ARCHITECTURE.md) |
| Accepted architecture decisions | [decisions/0001-project-foundation.md](decisions/0001-project-foundation.md), [decisions/0002-rootless-worker.md](decisions/0002-rootless-worker.md) |
| Where the work is written down | [NEXT.md](../NEXT.md) |
| Threat model and governance | [THREAT_MODEL.md](THREAT_MODEL.md), [SAFETY_AND_GOVERNANCE.md](SAFETY_AND_GOVERNANCE.md) |
| Candidate evidence and evaluation | [EVIDENCE_AND_EVALUATION.md](EVIDENCE_AND_EVALUATION.md) |
| Provider adapters and budgets | [MODEL_PROVIDERS.md](MODEL_PROVIDERS.md) |
| Meta-learning experiments | [META_LEARNING.md](META_LEARNING.md) |
| Declarative skill learning and transfer | [LEARNING_AND_TRANSFER.md](LEARNING_AND_TRANSFER.md) |
| Security policy and Stage B gate | [AUTONOMOUS_SECURITY_GATES.md](AUTONOMOUS_SECURITY_GATES.md), [STAGE_B_AUTOMATED_GATE.md](STAGE_B_AUTOMATED_GATE.md) |
| Independent security audit | [SECURITY_REVIEW_BRIEF.md](SECURITY_REVIEW_BRIEF.md), [INDEPENDENT_AI_SECURITY_AUDIT_TASK.md](INDEPENDENT_AI_SECURITY_AUDIT_TASK.md) |
| Idea generation and search on the Lab tasks | [IDEA_GENERATION.md](IDEA_GENERATION.md) |
| Four-repository synchronization | [SELF_IMPROVEMENT_SYNC.md](SELF_IMPROVEMENT_SYNC.md), [SELF_IMPROVEMENT_SYNC.json](SELF_IMPROVEMENT_SYNC.json) |

## Reading rules

- These documents do not prove implementation, enablement or authorization.
- Use code, configuration, tests, workflows and exact-SHA CI/evidence to establish implementation state.
- For current safety and promotion gates, follow root `AGENTS.md`; this index does not restate them.
- Historical plans, snapshots and retired documents are in private `ecooorg/Aether-data/archive/superseded-docs/Aether_Genesis/` and `archive/documentation-cleanup/`; they are not current instructions. No historical archive directory is kept in this public repository.

## Cross-project strategy

- [Goals](https://github.com/ecooorg/Aether/blob/main/docs/GOALS.md), [development plan](https://github.com/ecooorg/Aether/blob/main/docs/DEVELOPMENT_PLAN.md) and the [state of all work](https://github.com/ecooorg/Aether/blob/main/AETHER_PROGRESS.json) in ecooorg/Aether. This repository is frozen until the agent moves in ([Agent architecture](https://github.com/ecooorg/Aether/blob/main/docs/AGENT_ARCHITECTURE.md), section 5); the work is done in Aether_Lab.

## The champion of the closed line

- `champion/` (Solver and Dreamer) with its memory and journal belongs to the closed line of number sequences; its description is in private `Aether-data` (`archive/documentation-cleanup/2026-12-29/Aether/docs/`).

The technical documents above describe the frozen original in `src/aether_genesis/`: code that stays and is tested, but not run.
