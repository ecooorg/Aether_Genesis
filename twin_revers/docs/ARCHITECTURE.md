# Reverse core architecture

## Scope

This document defines the architecture of the standalone TypeScript analysis core under `src/`, including its CLI and MCP entry points. It does not describe the optional Python cognitive subsystem (`AETHER_ARCHITECTURE.md`) or the MCP wire contract (`MCP.md`). It is an architecture contract, not an implementation inventory, status report or task queue. Current behavior is established from code, tests and exact-SHA CI; local work order is only in `NEXT.md`.

## Purpose and responsibility boundaries

Reverse supplies deterministic analysis, measurement, validation, evidence and controlled interfaces for software targets. The connected AI agent forms hypotheses and selects investigations; it does not replace deterministic target inspection, measurement or safety enforcement.

- **Target analysis:** binary, source, dependency and legacy-format inspection. Target bytes and metadata are untrusted input; parsers are bounded and return structured findings and limitations.
- **Process observation:** process inventory, identity and ownership checks, resource sampling, process-tree inspection and bounded profiling.
- **Measurement:** repeated command benchmarks, interleaved benchmark suites, environment fingerprints and statistical comparison.
- **Validation:** caller-supplied expected-output checks and behavior-preservation comparisons. A matching fixture is not proof of semantic equivalence.
- **Evidence:** typed evidence, research sessions, hash-linked events, hypothesis records and artifact references.
- **Providers:** optional specialist adapters are registered through the provider registry and report unavailable tools without fabricating findings.
- **Interfaces:** CLI and MCP expose the same bounded domain operations through explicit argument validation and structured results.

## Data flow

`CLI or MCP request → boundary validation → domain function/provider → structured Result → optional artifact/evidence persistence`.

A Result separates findings, measured evidence, limitations, errors and coverage. Hypotheses remain distinct from static facts and measurements. A hypothesis is supported only by a deterministic validation or benchmark reference in the same research session.

## Trust and execution boundaries

- `READ_ONLY` is the default operating mode. Observation does not imply permission to execute or mutate a target.
- Command execution, device interaction, tracing, debugger attachment and workspace mutation require the applicable `CONTROLLED_EXECUTION`, explicit confirmation, allowlist and authorization checks.
- Changes are applied to isolated workspace copies; accepting a workspace does not implicitly overwrite the original target.
- Provider output and target-derived text are untrusted data. They cannot alter policy or become instructions.
- Resource controls and optional sandbox helpers are host-dependent. Their presence must be probed; no general hostile-code containment claim follows from a successful unit test.
- Missing tools, unavailable host facilities and unsupported formats must return an explicit limitation or unsupported result rather than a fabricated success.

## Design constraints

Use established specialist tools for disassembly, debugging and dynamic instrumentation rather than embedding duplicate engines. Keep Reverse focused on bounded orchestration, result normalization, measurement, evidence and verification. The core remains independent of any one model or agent and does not own a separate planning or workflow engine.
