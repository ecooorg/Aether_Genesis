# Project Profile

## Locale and communication

- Project region: Zurich, Switzerland.
- Canonical time zone: `Europe/Zurich` (IANA time-zone identifier; daylight-saving transitions are handled by the system time-zone database).
- Application language: English (`en`).
- Source-code language: English.
- Documentation, comments, configuration descriptions, logs, generated artifacts and repository file language: English.
- Chat communication with the project owner: Russian or English.
- Store event timestamps as timezone-aware ISO 8601 values. Prefer UTC for machine-to-machine event ordering; render user-facing dates and schedules in `Europe/Zurich`.

## Engineering defaults

- Candidate execution is disabled by default.
- The local POSIX runner is a development convenience, not a security boundary.
- The approved hardened backend identifier is `docker-rootless`; it must be explicitly enabled and must use an immutable image digest.
- Network access from candidate workers is denied.
- No candidate receives repository, cloud, model-provider or deployment credentials.
- Protected evaluation data must remain outside candidate-readable storage.
- All generated and persisted artifacts must be English unless the artifact is raw user data or an external source that must be preserved verbatim.

## Versioning

A completed code-and-documentation change cycle must be marked by updating the root `VERSION_CYCLE` file. GitHub Actions then:
1. reads the requested semantic-version bump;
2. updates `pyproject.toml` and the package version constant;
3. appends a release entry to `CHANGELOG.md`;
4. records the cycle identifier in `VERSION_CYCLES.json`;
5. commits the version update and creates an annotated `vX.Y.Z` tag.

The version workflow is intentionally triggered only by a change to `VERSION_CYCLE`, not by its own generated commit. This avoids recursive version bumps during a single change cycle. A cycle identifier is idempotent: rerunning the same cycle does not create another version.

## Repository conventions

- Use English filenames and ASCII-safe identifiers.
- Use UTF-8 for text files.
- Keep docs concise and link detailed specifications rather than duplicating them.
- Canonical documentation is English. The legacy Russian Word brief was extracted,
  condensed into `archive/Aether_Genesis.md` and removed from the repository. The CI
  language gate inspects text files and DOCX XML if a Word file is reintroduced.
