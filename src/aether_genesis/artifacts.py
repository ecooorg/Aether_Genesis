"""Content-addressed artifact storage for reproducible experiments."""
from __future__ import annotations

import hashlib
import os
import tempfile
from dataclasses import dataclass
from pathlib import Path


def _fsync_directory(path: Path) -> None:
    """Persist directory-entry changes after atomic link/replace operations."""
    descriptor = os.open(path, os.O_RDONLY | getattr(os, "O_DIRECTORY", 0))
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


@dataclass(frozen=True, slots=True)
class ArtifactRef:
    sha256: str
    size_bytes: int
    relative_path: str
    def to_dict(self) -> dict[str, str | int]:
        return {
            "sha256": self.sha256,
            "size_bytes": self.size_bytes,
            "relative_path": self.relative_path,
        }

class ArtifactStore:
    """Store immutable artifacts under paths derived from their SHA-256 digest."""
    def __init__(self, root: str | Path) -> None:
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)

    @staticmethod
    def _digest(data: bytes) -> str:
        return hashlib.sha256(data).hexdigest()

    def _path(self, digest: str) -> Path:
        if len(digest) != 64 or any(char not in "0123456789abcdef" for char in digest):
            raise ValueError("digest must be a lowercase SHA-256 hex string")
        return self.root / digest[:2] / digest[2:]

    def put(self, data: bytes) -> ArtifactRef:
        digest = self._digest(data)
        target = self._path(digest)
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists():
            if self._digest(target.read_bytes()) != digest:
                raise ValueError(f"existing artifact at {target} is corrupt")
        else:
            descriptor, temporary_name = tempfile.mkstemp(prefix=".artifact-", dir=target.parent)
            try:
                with os.fdopen(descriptor, "wb") as stream:
                    stream.write(data)
                    stream.flush()
                    os.fsync(stream.fileno())
                created = False
                try:
                    os.link(temporary_name, target)
                    created = True
                except FileExistsError:
                    pass
                if self._digest(target.read_bytes()) != digest:
                    raise ValueError(f"artifact collision or corruption at {target}")
                if created:
                    _fsync_directory(target.parent)
            finally:
                Path(temporary_name).unlink(missing_ok=True)
        return ArtifactRef(
            digest,
            len(data),
            target.relative_to(self.root).as_posix(),
        )

    def get(self, digest: str) -> bytes:
        data = self._path(digest).read_bytes()
        if self._digest(data) != digest:
            raise ValueError(f"artifact {digest} failed SHA-256 verification")
        return data

    def restore(
        self, digest: str, destination: str | Path, *, overwrite: bool = False
    ) -> Path:
        """Restore a verified artifact atomically into a trusted recovery workspace."""
        data = self.get(digest)
        target = Path(destination)
        target.parent.mkdir(parents=True, exist_ok=True)
        descriptor, temporary_name = tempfile.mkstemp(
            prefix=".artifact-restore-", dir=target.parent
        )
        try:
            with os.fdopen(descriptor, "wb") as stream:
                stream.write(data)
                stream.flush()
                os.fsync(stream.fileno())
            if overwrite:
                os.replace(temporary_name, target)
                _fsync_directory(target.parent)
            else:
                try:
                    os.link(temporary_name, target)
                except FileExistsError as exc:
                    raise FileExistsError(f"restore target already exists: {target}") from exc
                _fsync_directory(target.parent)
        finally:
            Path(temporary_name).unlink(missing_ok=True)
        return target

    def verify(self, digest: str) -> bool:
        try:
            self.get(digest)
        except (OSError, ValueError):
            return False
        return True
