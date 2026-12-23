# Reverse cognitive subsystem architecture

## Scope

This document describes the optional Python cognitive subsystem under `aether/` within the independent Reverse research platform. It is distinct from the standalone TypeScript analysis core in `ARCHITECTURE.md` and from the MCP wire contract in `MCP.md`. This is a design contract, not a release-status report or task queue; implementation state comes from source, configuration, tests and exact-SHA CI.

## Cognitive cycle

1. CoreMemory retains persona, Owner context and a bounded active-focus set.
2. Owner, homeostasis, anomaly and curiosity codelets propose signals.
3. Signal arbitration ranks candidates using urgency, novelty and drive alignment; only the configured capacity enters the Global Workspace.
4. SQLite stores episodes, reflections, issue conversations, evolution history and API-budget accounting.
5. The knowledge hypergraph stores nodes and multi-node edges with strength, confidence and short-term importance.
6. Spreading activation traverses a bounded neighborhood; high-confidence contradictions are surfaced rather than silently overwritten.
7. The Critic evaluates path, historical, evidence and policy risks before a proposal can proceed.

## Motivation and Research Goals

Motivation combines evidence-grounded signals such as knowledge gaps, information gain, noise-aware prediction error, novelty, goal relevance, actionability, cost and risk. Research Goals are proposals in an Owner/System/Development/Research hierarchy; they may resolve to `no_action` when no useful safe task exists. Scores and goals do not grant execution or source-mutation authority.

## Memory, sleep and reflection

Memory actions are validated against explicit field, size and replacement rules before persistence. Sleep-time consolidation may summarize SQLite history, index Reverse source, checkpoint the WAL and create a reflection. A reflection is an archival hypothesis or lesson, not a verified fact or authorization to change source.

## Hypotheses and Critic

A ConsciousHypothesis identifies one target component, one intervention, an expected effect and explicit risks. The Critic checks protected paths, configured allowlists and historical risk. Approval of a proposal is not permission to edit source; execution requires the separate source-evolution protocol and explicit authorization.

## Resource budget

The configured per-pulse budget is **98-request and 84,000-token**. Its canonical values are `runtime.max_api_calls_per_pulse` and `runtime.max_tokens_per_pulse` in `aether/config/settings.yaml`; consumers must read configuration rather than duplicate numeric defaults.

## Safety boundary

Evolution is a separate, fail-closed protocol. The runtime configuration is authoritative for whether it is enabled. Motivation, memory, reflection, model output, a green diagnostic or a research goal cannot change protected paths, allowlists, Critic thresholds, autonomy levels, rollback policy or resource budgets.
