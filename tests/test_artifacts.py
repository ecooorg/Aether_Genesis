from __future__ import annotations

import pytest

from aether_genesis.artifacts import ArtifactStore


def test_artifacts_are_content_addressed_and_deduplicated(tmp_path) -> None:
    store = ArtifactStore(tmp_path / "artifacts")
    first = store.put(b"candidate source")
    second = store.put(b"candidate source")
    assert first == second
    assert store.get(first.sha256) == b"candidate source"
    assert store.verify(first.sha256)

def test_artifact_corruption_is_detected(tmp_path) -> None:
    store = ArtifactStore(tmp_path / "artifacts")
    reference = store.put(b"original")
    (store.root / reference.relative_path).write_bytes(b"changed")
    assert not store.verify(reference.sha256)
    with pytest.raises(ValueError, match="SHA-256"):
        store.get(reference.sha256)

def test_put_refuses_to_trust_corrupt_existing_object(tmp_path) -> None:
    store = ArtifactStore(tmp_path / "artifacts")
    reference = store.put(b"original")
    (store.root / reference.relative_path).write_bytes(b"corrupt")
    with pytest.raises(ValueError, match="corrupt"):
        store.put(b"original")
