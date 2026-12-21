# Genesis Arena target snapshot

This directory is the **legacy Arena evaluation target snapshot** for Aether_Genesis. It is not the live source tree and must never be treated as the authoritative implementation.

The canonical isolated project snapshots used by strategic evolution are:
- `twin_genesis/` — pinned source snapshot of Aether_Genesis.
- `twin_revers/` — pinned source snapshot of Aether_Reverse.

This directory is retained only for the older Lab Arena patch/apply workflow (`twin-sync.yml`, `twin-apply.yml`, and `scripts/twin_apply.py`). Those workflows explicitly target `arena_target/`. Candidate execution must occur in disposable workspaces and pass Lab validation; do not edit the live source tree through this snapshot.
