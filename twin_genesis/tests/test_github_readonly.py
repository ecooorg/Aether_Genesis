from __future__ import annotations

import base64
import hashlib
import json

import pytest

from aether_genesis.artifacts import ArtifactStore
from aether_genesis.evidence import EvidenceLedger
from aether_genesis.integrations.github_readonly import (
    ComponentImportManifest,
    ComponentImportStager,
    GitHubReadOnlyAdapter,
)

COMMIT = "a" * 40
REPOSITORY = "ecooorg/Aether_Reverse"
SOURCE_PATH = "aether/llm/client.py"


class FakeResponse:
    def __init__(self, body: bytes) -> None:
        self.body = body

    def __enter__(self) -> FakeResponse:
        return self

    def __exit__(self, *args: object) -> None:
        return None

    def read(self, amount: int = -1) -> bytes:
        return self.body if amount < 0 else self.body[:amount]


def _github_file_response(content: bytes) -> bytes:
    blob_sha = hashlib.sha1(
        b"blob " + str(len(content)).encode("ascii") + b"\0" + content
    ).hexdigest()
    return json.dumps(
        {
            "type": "file",
            "path": SOURCE_PATH,
            "encoding": "base64",
            "content": base64.b64encode(content).decode("ascii"),
            "sha": blob_sha,
        }
    ).encode("utf-8")


def test_read_only_adapter_fetches_a_commit_pinned_file() -> None:
    content = b"def solve(value):\n    return value + 1\n"
    seen: list[object] = []

    def opener(request: object, timeout: float) -> FakeResponse:
        seen.append(request)
        assert timeout == 15.0
        return FakeResponse(_github_file_response(content))

    source = GitHubReadOnlyAdapter(opener).fetch_file(REPOSITORY, SOURCE_PATH, COMMIT)
    assert source.content == content
    assert source.sha256 == hashlib.sha256(content).hexdigest()
    assert source.commit_sha == COMMIT
    assert f"ref={COMMIT}" in seen[0].full_url
    assert seen[0].get_header("Authorization") is None


def test_read_only_adapter_rejects_unapproved_repositories_refs_and_paths() -> None:
    adapter = GitHubReadOnlyAdapter(lambda *args, **kwargs: FakeResponse(b"{}"))
    with pytest.raises(ValueError, match="allowlisted"):
        adapter.fetch_file("someone/else", SOURCE_PATH, COMMIT)
    with pytest.raises(ValueError, match="immutable commit"):
        adapter.fetch_file(REPOSITORY, SOURCE_PATH, "main")
    with pytest.raises(ValueError, match="normalized relative"):
        adapter.fetch_file(REPOSITORY, "../secret.py", COMMIT)
    with pytest.raises(ValueError, match="file type"):
        adapter.fetch_file(REPOSITORY, ".env", COMMIT)


def test_adapter_rejects_symlinks_and_invalid_git_blob_hashes() -> None:
    adapter = GitHubReadOnlyAdapter(
        lambda *args, **kwargs: FakeResponse(
            json.dumps({"type": "symlink", "encoding": "base64", "content": ""}).encode()
        )
    )
    with pytest.raises(ValueError, match="regular file"):
        adapter.fetch_file(REPOSITORY, SOURCE_PATH, COMMIT)

    adapter = GitHubReadOnlyAdapter(
        lambda *args, **kwargs: FakeResponse(
            json.dumps(
                {
                    "type": "file",
                    "path": SOURCE_PATH,
                    "encoding": "base64",
                    "content": base64.b64encode(b"content").decode(),
                    "sha": "0" * 40,
                }
            ).encode()
        )
    )
    with pytest.raises(ValueError, match="blob SHA"):
        adapter.fetch_file(REPOSITORY, SOURCE_PATH, COMMIT)


def test_adapter_sanitizes_github_http_errors() -> None:
    def opener(request: object, timeout: float) -> FakeResponse:
        raise OSError("private transport details")

    adapter = GitHubReadOnlyAdapter(opener)
    with pytest.raises(RuntimeError, match="OSError") as caught:
        adapter.fetch_file(REPOSITORY, SOURCE_PATH, COMMIT)
    assert "private" not in str(caught.value)


def test_reviewed_component_is_staged_as_verified_artifact(tmp_path) -> None:
    content = b"def solve(value):\n    return value + 1\n"
    adapter = GitHubReadOnlyAdapter(
        lambda *args, **kwargs: FakeResponse(_github_file_response(content))
    )
    manifest = ComponentImportManifest(
        repository=REPOSITORY,
        source_commit_sha=COMMIT,
        source_path=SOURCE_PATH,
        source_sha256=hashlib.sha256(content).hexdigest(),
        target_path="src/aether_genesis/integrations/reviewed/increment.py",
        review_status="approved",
        review_reference="ADR-0007",
    )
    artifacts = ArtifactStore(tmp_path / "artifacts")
    ledger = EvidenceLedger(tmp_path / "events.sqlite3")
    staged = ComponentImportStager(adapter, artifacts, ledger).stage(manifest)
    assert artifacts.get(staged.artifact.sha256) == content
    event = ledger.events()[-1]
    assert event["event_type"] == "integration.component.staged"
    assert event["payload"]["trusted_tree_modified"] is False
    assert ledger.verify() == []


def test_component_staging_requires_approval_and_matching_digest(tmp_path) -> None:
    content = b"reviewed source"
    adapter = GitHubReadOnlyAdapter(
        lambda *args, **kwargs: FakeResponse(_github_file_response(content))
    )
    ledger = EvidenceLedger(tmp_path / "events.sqlite3")
    stager = ComponentImportStager(adapter, ArtifactStore(tmp_path / "artifacts"), ledger)
    pending = ComponentImportManifest(
        repository=REPOSITORY,
        source_commit_sha=COMMIT,
        source_path=SOURCE_PATH,
        source_sha256=hashlib.sha256(content).hexdigest(),
        target_path="src/aether_genesis/integrations/reviewed/client.py",
        review_status="pending",
        review_reference="",
    )
    with pytest.raises(PermissionError, match="approved"):
        stager.stage(pending)
    approved_wrong_digest = ComponentImportManifest(
        repository=REPOSITORY,
        source_commit_sha=COMMIT,
        source_path=SOURCE_PATH,
        source_sha256="0" * 64,
        target_path="src/aether_genesis/integrations/reviewed/client.py",
        review_status="approved",
        review_reference="ADR-0008",
    )
    with pytest.raises(ValueError, match="does not match"):
        stager.stage(approved_wrong_digest)


def test_import_manifest_rejects_targets_outside_reviewed_namespace() -> None:
    with pytest.raises(ValueError, match="reviewed integrations namespace"):
        ComponentImportManifest(
            repository=REPOSITORY,
            source_commit_sha=COMMIT,
            source_path=SOURCE_PATH,
            source_sha256="a" * 64,
            target_path="src/aether_genesis/evolution.py",
            review_status="approved",
            review_reference="ADR-0009",
        )


def test_read_only_adapter_sends_optional_scoped_token() -> None:
    content = b"{}"
    seen: list[object] = []

    def opener(request: object, timeout: float) -> FakeResponse:
        seen.append(request)
        return FakeResponse(_github_file_response(content))

    adapter = GitHubReadOnlyAdapter(opener, token="read-only-token")
    adapter.fetch_file(REPOSITORY, SOURCE_PATH, COMMIT)
    assert seen[0].get_header("Authorization") == "Bearer read-only-token"
    with pytest.raises(ValueError, match="malformed"):
        GitHubReadOnlyAdapter(opener, token="token with spaces")
