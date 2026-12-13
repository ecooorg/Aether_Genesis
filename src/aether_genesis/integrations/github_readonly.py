"""Read-only predecessor repository access and review-gated component staging."""
from __future__ import annotations

import base64
import hashlib
import json
import re
import urllib.error
import urllib.parse
import urllib.request
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import PurePosixPath
from typing import Any

from ..artifacts import ArtifactRef, ArtifactStore
from ..contracts import ResearchEvent
from ..evidence import EvidenceLedger

PREDECESSOR_REPOSITORIES = frozenset({
    "ecooorg/Aether_Reverse",
    "ecooorg/Evolution_Lab",
    "ecooorg/Cognitive_Lab",
})
_ALLOWED_SOURCE_SUFFIXES = frozenset({
    ".py", ".md", ".rst", ".txt", ".toml", ".yaml", ".yml", ".json"
})
_ALLOWED_TARGET_SUFFIXES = frozenset({".py", ".md", ".toml", ".yaml", ".yml", ".json"})
_COMMIT_SHA = re.compile(r"^[0-9a-f]{40}$")
_SHA256 = re.compile(r"^[0-9a-f]{64}$")


def _validate_repository_path(path: str, suffixes: frozenset[str]) -> None:
    if (
        not path
        or path.startswith("/")
        or "\\" in path
        or any(part in {"", ".", ".."} for part in path.split("/"))
    ):
        raise ValueError("repository path must be a normalized relative path")
    name = PurePosixPath(path).name.casefold()
    if any(marker in name for marker in ("secret", "credential", "private_key", "id_rsa")):
        raise ValueError("credential-like repository paths are not allowed")
    if PurePosixPath(path).suffix not in suffixes:
        raise ValueError("repository file type is not allowed")


@dataclass(frozen=True, slots=True)
class RepositoryFile:
    repository: str
    commit_sha: str
    path: str
    git_blob_sha: str
    sha256: str
    content: bytes


class GitHubReadOnlyAdapter:
    """Fetch allowlisted predecessor text files from immutable commit references."""

    def __init__(
        self,
        opener: Callable[..., Any] | None = None,
        *,
        timeout_seconds: float = 15.0,
        max_bytes: int = 1_000_000,
        token: str | None = None,
    ) -> None:
        if timeout_seconds <= 0 or max_bytes <= 0 or max_bytes > 2_000_000:
            raise ValueError("read-only adapter limits are invalid")
        self._opener = opener or urllib.request.urlopen
        self.timeout_seconds = timeout_seconds
        if token is not None and (
            not isinstance(token, str) or not token.strip() or len(token) > 4096
            or any(character.isspace() for character in token)
        ):
            raise ValueError("GitHub read-only token is malformed")
        self.max_bytes = max_bytes
        self.token = token

    def fetch_file(self, repository: str, path: str, commit_sha: str) -> RepositoryFile:
        if repository not in PREDECESSOR_REPOSITORIES:
            raise ValueError("repository is not an allowlisted predecessor")
        if not _COMMIT_SHA.fullmatch(commit_sha):
            raise ValueError("source ref must be a full immutable commit SHA")
        _validate_repository_path(path, _ALLOWED_SOURCE_SUFFIXES)
        encoded_path = urllib.parse.quote(path, safe="/")
        url = (
            f"https://api.github.com/repos/{repository}/contents/{encoded_path}"
            f"?ref={commit_sha}"
        )
        headers = {
            "Accept": "application/vnd.github+json",
            "User-Agent": "Aether-Genesis-read-only-adapter",
            "X-GitHub-Api-Version": "2022-11-28",
        }
        if self.token is not None:
            headers["Authorization"] = f"Bearer {self.token}"
        request = urllib.request.Request(
            url,
            headers=headers,
            method="GET",
        )
        try:
            with self._opener(request, timeout=self.timeout_seconds) as response:
                raw = response.read(self.max_bytes * 2 + 16_384)
        except urllib.error.HTTPError as exc:
            raise RuntimeError(f"GitHub read-only fetch failed: HTTP_{exc.code}") from None
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            raise RuntimeError(
                f"GitHub read-only fetch failed: {type(exc).__name__}"
            ) from None
        try:
            document = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            raise ValueError("GitHub returned a malformed file response") from None
        if not isinstance(document, dict) or document.get("type") != "file":
            raise ValueError("GitHub response is not a regular file")
        if document.get("path") != path:
            raise ValueError("GitHub file response path does not match the requested path")
        content_field = document.get("content")
        if document.get("encoding") != "base64" or not isinstance(content_field, str):
            raise ValueError("GitHub file response is not base64 encoded")
        encoded_content = "".join(content_field.split())
        try:
            content = base64.b64decode(encoded_content, validate=True)
        except ValueError:
            raise ValueError("GitHub file content is not valid base64") from None
        if len(content) > self.max_bytes:
            raise ValueError("predecessor file exceeds the configured size limit")
        git_blob_sha = hashlib.sha1(
            b"blob " + str(len(content)).encode("ascii") + b"\0" + content
        ).hexdigest()
        if document.get("sha") != git_blob_sha:
            raise ValueError("GitHub file blob SHA does not match its content")
        return RepositoryFile(
            repository=repository,
            commit_sha=commit_sha,
            path=path,
            git_blob_sha=git_blob_sha,
            sha256=hashlib.sha256(content).hexdigest(),
            content=content,
        )


@dataclass(frozen=True, slots=True)
class ComponentImportManifest:
    repository: str
    source_commit_sha: str
    source_path: str
    source_sha256: str
    target_path: str
    review_status: str
    review_reference: str

    def __post_init__(self) -> None:
        if self.repository not in PREDECESSOR_REPOSITORIES:
            raise ValueError("manifest repository is not an allowlisted predecessor")
        if not _COMMIT_SHA.fullmatch(self.source_commit_sha):
            raise ValueError("manifest source must pin a full commit SHA")
        _validate_repository_path(self.source_path, _ALLOWED_SOURCE_SUFFIXES)
        _validate_repository_path(self.target_path, _ALLOWED_TARGET_SUFFIXES)
        if not self.target_path.startswith("src/aether_genesis/integrations/reviewed/"):
            raise ValueError("target path must be under the reviewed integrations namespace")
        if not _SHA256.fullmatch(self.source_sha256):
            raise ValueError("manifest source_sha256 must be a lowercase SHA-256 digest")
        if self.review_status not in {"pending", "approved", "rejected"}:
            raise ValueError("review_status must be pending, approved or rejected")
        if self.review_status == "approved" and not self.review_reference.strip():
            raise ValueError("approved imports require a review reference")

    def to_dict(self) -> dict[str, str]:
        return {
            "repository": self.repository,
            "source_commit_sha": self.source_commit_sha,
            "source_path": self.source_path,
            "source_sha256": self.source_sha256,
            "target_path": self.target_path,
            "review_status": self.review_status,
            "review_reference": self.review_reference,
        }

    @property
    def manifest_sha256(self) -> str:
        encoded = json.dumps(
            self.to_dict(), sort_keys=True, separators=(",", ":"), ensure_ascii=False
        )
        return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class StagedComponentImport:
    manifest_sha256: str
    artifact: ArtifactRef
    repository: str
    source_commit_sha: str
    source_path: str
    target_path: str


class ComponentImportStager:
    """Stage reviewed predecessor bytes as immutable artifacts; never edit source files."""

    def __init__(
        self,
        adapter: GitHubReadOnlyAdapter,
        artifacts: ArtifactStore,
        ledger: EvidenceLedger,
    ) -> None:
        self.adapter = adapter
        self.artifacts = artifacts
        self.ledger = ledger

    def stage(self, manifest: ComponentImportManifest) -> StagedComponentImport:
        if manifest.review_status != "approved":
            raise PermissionError("component staging requires an approved review manifest")
        source = self.adapter.fetch_file(
            manifest.repository, manifest.source_path, manifest.source_commit_sha
        )
        if source.sha256 != manifest.source_sha256:
            raise ValueError("predecessor source digest does not match the reviewed manifest")
        artifact = self.artifacts.put(source.content)
        if self.artifacts.get(artifact.sha256) != source.content:
            raise ValueError("staged component artifact failed read-back verification")
        self.ledger.append(
            ResearchEvent(
                event_type="integration.component.staged",
                payload={
                    "manifest_sha256": manifest.manifest_sha256,
                    "repository": source.repository,
                    "source_commit_sha": source.commit_sha,
                    "source_path": source.path,
                    "git_blob_sha": source.git_blob_sha,
                    "source_sha256": source.sha256,
                    "target_path": manifest.target_path,
                    "artifact_sha256": artifact.sha256,
                    "artifact_size_bytes": artifact.size_bytes,
                    "review_reference": manifest.review_reference,
                    "source_files_modified": False,
                    "trusted_tree_modified": False,
                },
                provenance={
                    "source_repository": source.repository,
                    "source_commit_sha": source.commit_sha,
                    "artifact_sha256": artifact.sha256,
                },
            )
        )
        return StagedComponentImport(
            manifest_sha256=manifest.manifest_sha256,
            artifact=artifact,
            repository=source.repository,
            source_commit_sha=source.commit_sha,
            source_path=source.path,
            target_path=manifest.target_path,
        )
