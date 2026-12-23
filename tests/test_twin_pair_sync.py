from __future__ import annotations

import hashlib
import json
from pathlib import Path

from scripts.sync_twin_pair import copy_peer, publish_snapshot


def test_peer_snapshot_is_copied_only_after_manifest_verification(tmp_path: Path):
    peer = tmp_path / "peer" / "twin_revers"
    peer.mkdir(parents=True)
    source = peer / "aether/core/planner.py"
    source.parent.mkdir(parents=True)
    source.write_text("def plan(): return 1\n", encoding="utf-8")
    data = source.read_bytes()
    manifest = {
        "schema": "arena-twin-manifest@1",
        "repository": "ecooorg/Aether_Reverse",
        "source_commit": "a" * 40,
        "snapshot": "twin_revers",
        "total_bytes": len(data),
        "files": [{
            "path": "aether/core/planner.py",
            "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
        }],
    }
    (peer / "MANIFEST.json").write_text(json.dumps(manifest), encoding="utf-8")
    destination = tmp_path / "repo" / "twin_revers"
    copy_peer(tmp_path / "peer", "twin_revers", destination, "ecooorg/Aether_Reverse")
    assert (destination / "aether/core/planner.py").read_text() == source.read_text()
    assert json.loads((destination / "MANIFEST.json").read_text())["source_commit"] == "a" * 40


def test_peer_snapshot_rejects_tampered_file(tmp_path: Path):
    peer = tmp_path / "peer" / "twin_revers"
    peer.mkdir(parents=True)
    source = peer / "x.py"
    source.write_text("trusted = True\n", encoding="utf-8")
    manifest = {
        "repository": "ecooorg/Aether_Reverse", "source_commit": "a" * 40,
        "snapshot": "twin_revers", "files": [{
            "path": "x.py", "bytes": source.stat().st_size, "sha256": "0" * 64,
        }],
    }
    (peer / "MANIFEST.json").write_text(json.dumps(manifest), encoding="utf-8")
    import pytest
    with pytest.raises(ValueError, match="peer_file_integrity_failure"):
        copy_peer(tmp_path / "peer", "twin_revers", tmp_path / "out", "ecooorg/Aether_Reverse")
