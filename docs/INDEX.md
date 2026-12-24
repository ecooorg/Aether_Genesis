# Documentation map

Read `AGENTS.md` first; it is the sole agent instruction entry point. This file is a subordinate locator for unique technical contracts only and does not define status, permissions or execution order. The synchronized self-improvement specification set is the sole normative source for self-improvement architecture. Local execution tasks live only in root `NEXT.md`; implementation state is established only from code, configuration, workflows, tests and exact-SHA evidence.

| Topic | Authoritative document |
|---|---|
| Agent instructions and project rules | [AGENTS.md](../AGENTS.md) |
| Architecture | [ARCHITECTURE.md](ARCHITECTURE.md) |
| Accepted architecture decisions | [decisions/0001-project-foundation.md](decisions/0001-project-foundation.md), [decisions/0002-rootless-worker.md](decisions/0002-rootless-worker.md) |
| Local execution queue | [NEXT.md](../NEXT.md) |
| Normative self-improvement architecture and lifecycle | [SELF_IMPROVEMENT_SYSTEM_SPECIFICATION.md](SELF_IMPROVEMENT_SYSTEM_SPECIFICATION.md), [SELF_IMPROVEMENT_LIFECYCLE.md](SELF_IMPROVEMENT_LIFECYCLE.md) |
| Threat model and governance | [THREAT_MODEL.md](THREAT_MODEL.md), [SAFETY_AND_GOVERNANCE.md](SAFETY_AND_GOVERNANCE.md) |
| Candidate evidence and evaluation | [EVIDENCE_AND_EVALUATION.md](EVIDENCE_AND_EVALUATION.md) |
| Provider adapters and budgets | [MODEL_PROVIDERS.md](MODEL_PROVIDERS.md) |
| Meta-learning experiments | [META_LEARNING.md](META_LEARNING.md) |
| Declarative skill learning and transfer | [LEARNING_AND_TRANSFER.md](LEARNING_AND_TRANSFER.md) |
| Offline research loop | [OFFLINE_RESEARCH_LOOP.md](OFFLINE_RESEARCH_LOOP.md) |
| Strategic proposals (non-normative) | [STRATEGIC_EVOLUTION_INJECTIONS.md](STRATEGIC_EVOLUTION_INJECTIONS.md) |
| Security policy and Stage B gate | [AUTONOMOUS_SECURITY_GATES.md](AUTONOMOUS_SECURITY_GATES.md), [STAGE_B_AUTOMATED_GATE.md](STAGE_B_AUTOMATED_GATE.md) |
| Independent security audit | [SECURITY_REVIEW_BRIEF.md](SECURITY_REVIEW_BRIEF.md), [INDEPENDENT_AI_SECURITY_AUDIT_TASK.md](INDEPENDENT_AI_SECURITY_AUDIT_TASK.md) |
| Experiment queue and research controls | [EXPERIMENT_QUEUE.md](EXPERIMENT_QUEUE.md), [RESEARCH_CONTROLS.md](RESEARCH_CONTROLS.md) |
| Idea generation and search on the Lab tasks | [IDEA_GENERATION.md](IDEA_GENERATION.md) |
| Integration and reuse boundaries | [INTEGRATIONS.md](INTEGRATIONS.md), [REUSE_MAP.md](REUSE_MAP.md) |
| Project profile and release process | [PROJECT_PROFILE.md](PROJECT_PROFILE.md), [RELEASE_PROCESS.md](RELEASE_PROCESS.md) |
| Model routing | [AI_MODEL_ORCHESTRATION.md](AI_MODEL_ORCHESTRATION.md) |
| Agent roles | [AI_AGENT_ROLES_AND_RESPONSIBILITIES.md](AI_AGENT_ROLES_AND_RESPONSIBILITIES.md) |
| Improvement lifecycle | [SELF_IMPROVEMENT_LIFECYCLE.md](SELF_IMPROVEMENT_LIFECYCLE.md) |
| Agent capability evaluation | [CAPABILITY_EVALUATION.md](CAPABILITY_EVALUATION.md) |
| Evolution memory and knowledge | [EVOLUTION_MEMORY_AND_KNOWLEDGE.md](EVOLUTION_MEMORY_AND_KNOWLEDGE.md) |
| Documentation compliance | [DOCUMENTATION_COMPLIANCE.md](DOCUMENTATION_COMPLIANCE.md) |
| Machine-readable requirements | [SELF_IMPROVEMENT_REQUIREMENTS.json](SELF_IMPROVEMENT_REQUIREMENTS.json) |
| Requirement-to-code/test matrix | [SELF_IMPROVEMENT_TRACEABILITY_MATRIX.md](SELF_IMPROVEMENT_TRACEABILITY_MATRIX.md) |
| Four-repository synchronization | [SELF_IMPROVEMENT_SYNC.md](SELF_IMPROVEMENT_SYNC.md), [SELF_IMPROVEMENT_SYNC.json](SELF_IMPROVEMENT_SYNC.json) |

## Reading rules

- Read the parent self-improvement specification before a specialized document.
- Each specialized document owns its detailed topic; the parent defines architecture and precedence.
- These specifications define target behavior. They do not prove implementation, enablement or authorization.
- Use code, configuration, tests, workflows and exact-SHA CI/evidence to establish implementation state; `NEXT.md` is task planning, not status evidence.
- For current safety and promotion gates, follow root `AGENTS.md` and `NEXT.md`; this index does not restate them.
- Generated Markdown renderings of dated strategic-injection packages are archived privately; machine-readable package inputs and operational state/results remain in active intake paths. Historical plans, dated snapshots, superseded launch descriptions and completed cycle reports are archived in private `ecooorg/Aether-data/archive/superseded-docs/Aether_Genesis/`; they are not current instructions. No historical archive directory is kept in this public repository.

## Cross-project strategy

- [Aether Development Roadmap](https://github.com/ecooorg/Aether/blob/main/AETHER_DEVELOPMENT_ROADMAP.md) — canonical cross-project milestones and dependencies.
