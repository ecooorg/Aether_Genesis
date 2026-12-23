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


def test_verified_artifact_can_be_restored_into_clean_workspace(tmp_path) -> None:
    store = ArtifactStore(tmp_path / "artifact-store")
    payload = b"known-good baseline bytes"
    reference = store.put(payload)
    clean_workspace = tmp_path / "clean-restore"
    restored = store.restore(reference.sha256, clean_workspace / "baseline.bin")
    assert restored.read_bytes() == payload
    assert store.verify(reference.sha256)


def test_restore_refuses_overwrite_and_verifies_before_writing(tmp_path) -> None:
    store = ArtifactStore(tmp_path / "artifact-store")
    reference = store.put(b"trusted")
    target = tmp_path / "recovery" / "baseline.bin"
    target.parent.mkdir()
    target.write_bytes(b"existing")
    with pytest.raises(FileExistsError, match="already exists"):
        store.restore(reference.sha256, target)
    assert target.read_bytes() == b"existing"

    artifact_path = store.root / reference.relative_path
    artifact_path.write_bytes(b"tampered")
    with pytest.raises(ValueError, match="SHA-256"):
        store.restore(reference.sha256, tmp_path / "recovery" / "must-not-exist.bin")
    assert not (tmp_path / "recovery" / "must-not-exist.bin").exists()


def test_artifact_put_and_restore_fsync_directory_entries(tmp_path, monkeypatch) -> None:
    import aether_genesis.artifacts as artifact_module

    synced: list[str] = []
    monkeypatch.setattr(
        artifact_module,
        "_fsync_directory",
        lambda path: synced.append(str(path)),
    )
    store = ArtifactStore(tmp_path / "artifacts")
    reference = store.put(b"durable bytes")
    store.restore(reference.sha256, tmp_path / "restore" / "item.bin")
    assert len(synced) == 2
    assert all(synced)
