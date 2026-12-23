"""Artifact data stores (Core C2: no data branches): newest artifact, else the Lab copy."""

import io
import json
import zipfile
from pathlib import Path

from scripts import fetch_artifact_store as store


def _zip(files):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        for name, text in files.items():
            z.writestr(name, text)
    return buf.getvalue()


def test_newest_unexpired_artifact_is_unpacked(tmp_path):
    listing = {
        "artifacts": [
            {"id": 1, "created_at": "2026-12-19T01:00:00Z"},
            {"id": 3, "created_at": "2026-12-19T03:00:00Z", "expired": True},
            {"id": 2, "created_at": "2026-12-19T02:00:00Z"},
        ]
    }
    blobs = {2: _zip({"archive/t.json": "{}", "generations.jsonl": "x\n", "../escape.txt": "no"})}

    def api(path):
        if "artifacts?name=" in path:
            return json.dumps(listing).encode()
        return blobs[int(path.split("/")[-2])]

    out = tmp_path / "out"
    result = store.fetch("o/r", "genesis-population", out, "data/x", api, lambda p, o: 99)
    assert result == {"source": "artifact", "artifact_id": 2, "files": 2}
    assert (tmp_path / "out" / "archive" / "t.json").exists()
    assert not (tmp_path / "escape.txt").exists()


def test_falls_back_to_the_lab_copy_then_to_empty(tmp_path):
    def api(path):
        return json.dumps({"artifacts": []}).encode()

    def lab(path, out: Path):
        (out / "README.md").write_text("population")
        return 1

    lab_copy = store.fetch("o/r", "n", tmp_path / "a", "data/evolution/genesis", api, lab)
    assert lab_copy["source"] == "lab"
    assert store.fetch("o/r", "n", tmp_path / "b", "", api, lab) == {"source": "empty", "files": 0}
    assert (tmp_path / "b").is_dir()
