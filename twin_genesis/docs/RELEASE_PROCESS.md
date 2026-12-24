# Release and Version Cycle Process

## Canonical version

The SemVer adoption baseline for Aether_Genesis is `1.0.0` as of 2026-12-24. Earlier cycle records are retained as legacy history and are not retroactively reinterpreted.

The root `VERSION` file is the sole source of the current repository version and follows SemVer 2.0.0. `pyproject.toml`, `src/aether_genesis/__init__.py`, and the final record in `VERSION_CYCLES.json` are derived metadata/history and must match it. Historical records before 2026-12-24 are retained without retroactive reinterpretation.

## Applying a version cycle

After a coherent change is complete and tested, update root `VERSION_CYCLE` with exactly two fields:

```ini
cycle_id=unique-ascii-cycle-identifier
bump=patch
```

Allowed bump values are `patch`, `minor`, and `major`. Use MAJOR for incompatible public contracts, MINOR for backward-compatible functionality, and PATCH for backward-compatible behavior fixes. Do not bump for docs-only, test-only, or CI-only changes that do not affect shipped behavior.

A push to `VERSION_CYCLE` runs the verification workflow and, if successful, applies the selected bump to root `VERSION`, `pyproject.toml`, `src/aether_genesis/__init__.py`, and appends a historical record to `VERSION_CYCLES.json`. The workflow does not create Git tags or GitHub Releases. Those require explicit Owner authorization after CI passes. This rule also applies to the 1.0.0 adoption baseline: no historical or release tag is fabricated.

## Safety and idempotency

- Each `cycle_id` is applied at most once.
- The root `VERSION` must match the last history record before a new cycle can run.
- Existing history and tags are never rewritten.
- The workflow commits only the version metadata allowlist.
- Release notes and CHANGELOG are not generated automatically; create them only on the Owner's explicit request.
- A failed verification leaves the version unchanged.
