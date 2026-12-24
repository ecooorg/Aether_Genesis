# Documentation map

Read [AGENTS.md](../AGENTS.md) first; it is the sole instruction and authority entry point. This index only maps active documentation. The synchronized self-improvement specification set is normative; historical plans and snapshots belong in private Aether-data.

## Rules

1. List every live `docs/*.md` file below and enforce its byte limit.
2. One topic, one authoritative document. Task status lives only in `NEXT.md`.
3. Git commit history and annotated tags are the authoritative change history. Prepare release notes only when the Owner explicitly requests them; never generate them automatically.
4. Move superseded documents to private `ecooorg/Aether-data/archive/superseded-docs/Aether_Reverse/`; never keep public historical copies.
5. Do not paste logs. Record exact run IDs and SHAs.
6. Keep links valid and documentation status aligned with NEXT.md and exact-SHA evidence.

## Status words

working · implemented, not accepted · planned · experimental · blocked. Task state is in NEXT.md; runtime status comes from code, configuration and exact-SHA workflow evidence.

## Map

| Topic | Documents |
|---|---|
| Rules and execution queue | [AGENTS.md](../AGENTS.md), [NEXT.md](../NEXT.md) |
| Change history | Git commits and annotated release tags; release notes only on explicit Owner request |
| Core architecture and MCP | [ARCHITECTURE.md](ARCHITECTURE.md), [CAPABILITIES.md](CAPABILITIES.md), [MCP.md](MCP.md) |
| Security, benchmarks and TRACE | [AGENTS.md](../AGENTS.md), [BENCHMARKS.md](BENCHMARKS.md), [TRACE.md](TRACE.md) |
| Strategic proposal evidence | [STRATEGIC_EVOLUTION_INJECTIONS.md](STRATEGIC_EVOLUTION_INJECTIONS.md) |
| Delivery and verification | [GITHUB.md](GITHUB.md) |
| Python cognitive subsystem and UI | [AETHER_ARCHITECTURE.md](AETHER_ARCHITECTURE.md), [AETHER_CHAT_GUIDE.md](AETHER_CHAT_GUIDE.md), [AETHER_UI.md](AETHER_UI.md), [aether-api/README.md](../aether-api/README.md) |
| Evolution and motivation | [AETHER_EVOLUTION.md](AETHER_EVOLUTION.md), [AETHER_MOTIVATION.md](AETHER_MOTIVATION.md) |
| GROUND and TRACE contracts | [AETHER_GROUNDING_SPEC.md](AETHER_GROUNDING_SPEC.md), [AETHER_GROUNDING_DECISIONS.md](AETHER_GROUNDING_DECISIONS.md), [AETHER_TRACE_SPEC.md](AETHER_TRACE_SPEC.md), [AETHER_TRACE_DECISIONS.md](AETHER_TRACE_DECISIONS.md), [AETHER_TRACE_SCORECARD.md](AETHER_TRACE_SCORECARD.md) |
| Self-improvement specifications | [SELF_IMPROVEMENT_SYSTEM_SPECIFICATION.md](SELF_IMPROVEMENT_SYSTEM_SPECIFICATION.md), [AI_MODEL_ORCHESTRATION.md](AI_MODEL_ORCHESTRATION.md), [AI_AGENT_ROLES_AND_RESPONSIBILITIES.md](AI_AGENT_ROLES_AND_RESPONSIBILITIES.md), [SELF_IMPROVEMENT_LIFECYCLE.md](SELF_IMPROVEMENT_LIFECYCLE.md), [CAPABILITY_EVALUATION.md](CAPABILITY_EVALUATION.md), [EVOLUTION_MEMORY_AND_KNOWLEDGE.md](EVOLUTION_MEMORY_AND_KNOWLEDGE.md), [DOCUMENTATION_COMPLIANCE.md](DOCUMENTATION_COMPLIANCE.md), [SELF_IMPROVEMENT_REQUIREMENTS.json](SELF_IMPROVEMENT_REQUIREMENTS.json) |
| Traceability and synchronization | [SELF_IMPROVEMENT_TRACEABILITY_MATRIX.md](SELF_IMPROVEMENT_TRACEABILITY_MATRIX.md), [SELF_IMPROVEMENT_SYNC.md](SELF_IMPROVEMENT_SYNC.md), [SELF_IMPROVEMENT_SYNC.json](SELF_IMPROVEMENT_SYNC.json) |
| Historical archive | Private `ecooorg/Aether-data/archive/superseded-docs/Aether_Reverse/` (non-authoritative) |

Generated Markdown renderings of dated injection packages are archived privately; machine-readable package JSON, state and result records remain in active intake paths.

Last reviewed against product version **4.177.0**.
