# ADR 0001: Standalone project and clean architecture

- **Status:** Accepted
- **Date:** 2026-12-13

## Context

Three predecessor repositories contain valuable but independently evolving capabilities. Directly merging their codebases would couple release cycles and import existing constraints into a system whose purpose is autonomous, evidence-based evolution.

## Decision

Create Aether Genesis as a standalone implementation. Treat predecessor repositories as sources of reviewed designs and components, not mandatory runtime dependencies. Establish explicit trust zones, versioned contracts, independent evaluation, candidate lineage and human-governed promotion from the beginning.

## Consequences

Positive:
- Existing projects remain stable and independently usable.
- New architecture has consistent contracts and trust boundaries.
- Components can be ported selectively after review and tests.
- Research workers cannot directly modify the trusted control plane.

Costs:
- Some mechanisms need reimplementation or adaptation.
- Initial progress is slower than copying entire repositories.
- Compatibility adapters and migration evidence must be maintained.

## Rejected alternatives

- Directly merging all three repositories.
- Making one predecessor repository the permanent core.
- Enabling unrestricted self-modification as the initial milestone.
