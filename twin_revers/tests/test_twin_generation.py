from __future__ import annotations

import json
import subprocess
from datetime import UTC, datetime, timedelta
from pathlib import Path

from scripts.sync_twin_pair import publish_snapshot, tracked_source_files
from scripts.twin_generation import is_due

BASE = "a = 1\n\n\n\n\nb = 2\n"


def _commit(repo: Path, files: dict[str, str]) -> str:
    for name, text in files.items():
        (repo / name).write_text(text, encoding="utf-8")
    git = ["git", "-C", str(repo), "-c", "user.name=T", "-c", "user.email=t@example.com"]
    subprocess.run([*git, "add", "-A"], check=True)
    subprocess.run([*git, "commit", "-qm", "x"], check=True)
    return subprocess.check_output([*git, "rev-parse", "HEAD"], text=True).strip()


def _publish(parent: Path, twin: Path, commit: str) -> None:
    publish_snapshot(twin.name, "o/r", commit, tracked_source_files(parent), twin, parent)


def _improve(twin: Path, name: str, text: str) -> None:
    """Change a twin file the way twin_apply does: content and current hash, not the base."""
    import hashlib

    (twin / name).write_text(text, encoding="utf-8")
    manifest = json.loads((twin / "MANIFEST.json").read_text())
    for row in manifest["files"]:
        if row["path"] == name:
            row["bytes"] = len(text.encode())
            row["sha256"] = hashlib.sha256(text.encode()).hexdigest()
    manifest["total_bytes"] = sum(row["bytes"] for row in manifest["files"])
    (twin / "MANIFEST.json").write_text(json.dumps(manifest))


def test_next_generation_keeps_improvements_and_takes_parent_changes(tmp_path: Path):
    parent = tmp_path / "parent"
    parent.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=parent, check=True)
    first = _commit(parent, {"merge.py": BASE, "clash.py": "x = 1\n", "AGENTS.md": "old rules\n"})
    twin = tmp_path / "repo" / "twin_genesis"
    twin.parent.mkdir()
    _publish(parent, twin, first)
    _improve(twin, "merge.py", BASE.replace("a = 1", "a = 10"))
    _improve(twin, "clash.py", "x = 2\n")
    _improve(twin, "AGENTS.md", "twin rules\n")
    second = _commit(parent, {
        "merge.py": BASE.replace("b = 2", "b = 20"),
        "clash.py": "x = 3\n", "AGENTS.md": "new rules\n",
    })
    _publish(parent, twin, second)

    both = BASE.replace("a = 1", "a = 10").replace("b = 2", "b = 20")
    assert (twin / "merge.py").read_text() == both
    assert (twin / "clash.py").read_text() == "x = 3\n"
    assert (twin / "AGENTS.md").read_text() == "new rules\n"
    record = json.loads((tmp_path / "repo/twin_generations/twin_genesis/gen-0002.json").read_text())
    assert record["carried"] == ["merge.py"]
    assert [item["path"] for item in record["superseded"]] == ["clash.py"]
    records = tmp_path / "repo/twin_generations"
    assert "+x = 2" in (records / record["superseded"][0]["patch"]).read_text()

    # A carried improvement is still carried in the following generation.
    _publish(parent, twin, second)
    assert "a = 10" in (twin / "merge.py").read_text()


def test_generation_is_due_after_a_week(tmp_path: Path):
    now = datetime(2026, 12, 24, tzinfo=UTC)
    (tmp_path / "MANIFEST.json").write_text(json.dumps({"generation_started": now.isoformat()}))
    assert not is_due(tmp_path, now + timedelta(days=6))
    assert is_due(tmp_path, now + timedelta(days=7))
