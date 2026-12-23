# Release and Version Cycle Process

## Version source of truth

The package version is stored in both:
- `pyproject.toml` under `[project].version`;
- `src/aether_genesis/__init__.py` as `__version__`.

The two values must remain identical. Semantic version tags use the `vX.Y.Z` format.

## Completing a change cycle

A cycle consists of a coherent, tested set of code and documentation changes. After
all edits and CI fixes for that cycle are complete, update the root `VERSION_CYCLE`
file with exactly two fields:

```ini
cycle_id=unique-ascii-cycle-identifier
bump=patch
```

Allowed bump values are `patch`, `minor` and `major`. Use patch for backward-
compatible fixes and documentation/implementation cycles, minor for new compatible
capabilities, and major for incompatible contract changes.

Changing `VERSION_CYCLE` on `main` triggers `.github/workflows/version-cycle.yml`.
The workflow updates package versions, `CHANGELOG.md`, and `VERSION_CYCLES.json`,
then commits the release metadata and creates an annotated tag.

## Idempotency and safety

- Each `cycle_id` can be versioned only once.
- The workflow is triggered only by a change to `VERSION_CYCLE`; its own release
  commit does not trigger another bump.
- Existing tags are never overwritten.
- The workflow requires `contents: write`; repository Actions policy or branch
  protection may prevent the push. In that case, the release remains pending and
  must be resolved by a repository administrator. Do not create a duplicate tag.
- Release automation does not run candidate code and has no candidate-worker role.

## Time and language

Release dates are generated using `Europe/Zurich`. All release metadata and
changelog entries are written in English.
