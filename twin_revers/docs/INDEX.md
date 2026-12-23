# Documentation map

Read AGENTS.md first. It is the sole agent instruction entry point and defines precedence, safety, repository boundaries and workflow. This is a subordinate documentation map and records the local documentation conventions enforced by tests; it does not define project authority or runtime status. The synchronized self-improvement specification set is the sole normative source for self-improvement architecture; historical launch plans and snapshots are archived in private Aether-data.

## Rules (enforced by tests/aether/test_docs_budget.py)

1. Every live docs/*.md file is listed below and has a size limit. Prefer editing an existing topic document.
2. One topic, one authoritative document. Task status lives only in NEXT.md; other files link task IDs without duplicating status.
3. Every release has one CHANGELOG.md entry (max 2500 characters; 4.x only). Project-local run IDs/evidence belong in NEXT.md or workflow state, not duplicated across local docs. Cross-project requirement snapshots belong only in Aether's canonical `SELF_IMPROVEMENT_TRACEABILITY_MATRIX.md`; shared-publication digests and verification runs belong only in Aether's `SYNC_EVIDENCE.json`.
4. Superseded full documents are moved to private `ecooorg/Aether-data/archive/superseded-docs/Aether_Reverse/` before removal from this repository. Never keep local historical copies under `archive/`; do not use private historical copies as current instructions.
5. Do not paste logs or long evidence into docs; record run ID and SHA.
6. Keep links valid, documents within budget, and task state consistent with NEXT.md and exact-SHA evidence.

## Status words

working · implemented, not accepted · planned · experimental · blocked. Task state belongs in NEXT.md; runtime status belongs to code, configuration and exact-SHA workflow evidence.

## Map

| Need | Read |
|---|---|
| Assistant rules | [AGENTS.md](../AGENTS.md) |
| Task queue and current execution evidence | [NEXT.md](../NEXT.md) |
| Release history | [CHANGELOG.md](../CHANGELOG.md) |
| Reverse TypeScript core architecture, capability boundaries and MCP wire/tool contract | [ARCHITECTURE.md](ARCHITECTURE.md), [CAPABILITIES.md](CAPABILITIES.md), [MCP.md](MCP.md) |
| Security, benchmarks and TRACE concept | [AGENTS.md](../AGENTS.md) (security rules), [BENCHMARKS.md](BENCHMARKS.md), [TRACE.md](TRACE.md) |
| Strategic proposal evidence (non-normative) | [STRATEGIC_EVOLUTION_INJECTIONS.md](STRATEGIC_EVOLUTION_INJECTIONS.md) |
| Delivery and verification | [GITHUB.md](GITHUB.md) |
| Optional Python cognitive subsystem architecture and chat/UI | [AETHER_ARCHITECTURE.md](AETHER_ARCHITECTURE.md), [AETHER_CHAT_GUIDE.md](AETHER_CHAT_GUIDE.md), [AETHER_UI.md](AETHER_UI.md), [aether-api/README.md](../aether-api/README.md) |
| Aether evolution pipeline and gates | [AETHER_EVOLUTION.md](AETHER_EVOLUTION.md) |
| Motivation and Research Goals design | [AETHER_MOTIVATION.md](AETHER_MOTIVATION.md) |
| GROUND technical contract and decisions | [AETHER_GROUNDING_SPEC.md](AETHER_GROUNDING_SPEC.md), [AETHER_GROUNDING_DECISIONS.md](AETHER_GROUNDING_DECISIONS.md) |
| TRACE technical contract, decisions and scorecard | [AETHER_TRACE_SPEC.md](AETHER_TRACE_SPEC.md), [AETHER_TRACE_DECISIONS.md](AETHER_TRACE_DECISIONS.md), [AETHER_TRACE_SCORECARD.md](AETHER_TRACE_SCORECARD.md) |
| Self-improvement specifications and registry | [SELF_IMPROVEMENT_SYSTEM_SPECIFICATION.md](SELF_IMPROVEMENT_SYSTEM_SPECIFICATION.md), [AI_MODEL_ORCHESTRATION.md](AI_MODEL_ORCHESTRATION.md), [AI_AGENT_ROLES_AND_RESPONSIBILITIES.md](AI_AGENT_ROLES_AND_RESPONSIBILITIES.md), [SELF_IMPROVEMENT_LIFECYCLE.md](SELF_IMPROVEMENT_LIFECYCLE.md), [CAPABILITY_EVALUATION.md](CAPABILITY_EVALUATION.md), [EVOLUTION_MEMORY_AND_KNOWLEDGE.md](EVOLUTION_MEMORY_AND_KNOWLEDGE.md), [DOCUMENTATION_COMPLIANCE.md](DOCUMENTATION_COMPLIANCE.md), [SELF_IMPROVEMENT_REQUIREMENTS.json](SELF_IMPROVEMENT_REQUIREMENTS.json) |
| Self-improvement traceability and four-repository synchronization | [SELF_IMPROVEMENT_TRACEABILITY_MATRIX.md](SELF_IMPROVEMENT_TRACEABILITY_MATRIX.md), [SELF_IMPROVEMENT_SYNC.md](SELF_IMPROVEMENT_SYNC.md), [SELF_IMPROVEMENT_SYNC.json](SELF_IMPROVEMENT_SYNC.json) |
| Generated strategic-injection evidence payloads (not prose docs; excluded from prose byte budget) | [SEI-BIDIRECTIONAL-2026-12-21-TEST02.md](../../docs/strategic-injections/SEI-BIDIRECTIONAL-2026-12-21-TEST02.md), [SEI-REVERSE-2026-12-21-TEST01.md](../../docs/strategic-injections/SEI-REVERSE-2026-12-21-TEST01.md) |
| Historical full documents and frozen originals | Private `ecooorg/Aether-data/archive/superseded-docs/Aether_Reverse/` — non-authoritative archive |


Last reviewed against product version **4.175.0**.
