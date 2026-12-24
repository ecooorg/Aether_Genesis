# Version Management

The repository root `VERSION` file is the only source of the current Aether_Genesis version.

Use SemVer 2.0.0 (`MAJOR.MINOR.PATCH`). A version change is deliberate: edit only `VERSION` as part of the same change that it describes. Do not use release-cycle markers, version history ledgers, package constants, or automated inference from commits/tasks.

The build backend reads `VERSION` directly through Hatchling's dynamic version configuration. No second version value is maintained in Python source or project metadata.

GitHub Actions validates the format and runs the normal project checks. It does not increment versions, rewrite files, create tags, or publish releases. Tags/releases require explicit Owner authorization. Release notes and CHANGELOG are generated only when explicitly requested.

Historical version-cycle records have been retained in the private Aether-data archive and are not active project metadata.
