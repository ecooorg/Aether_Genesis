"""memory.db merge driver: both sides' new rows survive a rebase conflict (sleep acceptance lost them, 2026-12-19)."""

import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "merge_memory_db.py"


def _db(path):
    db = sqlite3.connect(path)
    db.executescript(
        "CREATE TABLE observations(id TEXT PRIMARY KEY, repo_sha TEXT, status TEXT);"
        "CREATE TABLE telemetry_reports(id INTEGER PRIMARY KEY, outcome TEXT NOT NULL, content TEXT NOT NULL);"
        "CREATE TABLE budget(day TEXT PRIMARY KEY, calls INTEGER);"
        "INSERT INTO observations VALUES ('o1','a','completed');"
        "INSERT INTO telemetry_reports(outcome, content) VALUES ('ok','base');"
        "INSERT INTO budget VALUES ('d1', 1);"
    )
    db.commit()
    db.close()


def _rows(path, sql):
    db = sqlite3.connect(path)
    try:
        return db.execute(sql).fetchall()
    finally:
        db.close()


def test_rows_of_both_sides_survive(tmp_path):
    base, ours, theirs = tmp_path / "base.db", tmp_path / "ours.db", tmp_path / "theirs.db"
    _db(base)
    shutil.copyfile(base, ours)
    shutil.copyfile(base, theirs)
    with sqlite3.connect(ours) as db:  # main moved on: test evolution wrote its rows
        db.execute("INSERT INTO observations VALUES ('o2','b','completed')")
        db.execute("INSERT INTO telemetry_reports(outcome, content) VALUES ('ok','evolution')")
        db.execute("UPDATE budget SET calls=5 WHERE day='d1'")
    with sqlite3.connect(theirs) as db:  # the sleep run being rebased
        db.execute("INSERT INTO observations VALUES ('o3','c','completed')")
        db.execute("INSERT INTO telemetry_reports(outcome, content) VALUES ('ok','sleep')")
        db.execute("UPDATE budget SET calls=9 WHERE day='d1'")  # both changed: ours (main) wins
        db.execute("UPDATE observations SET status='superseded' WHERE id='o1'")  # only they changed it
    done = subprocess.run([sys.executable, str(SCRIPT), str(base), str(ours), str(theirs)], capture_output=True)
    assert done.returncode == 0, done.stderr
    assert {r[0] for r in _rows(ours, "SELECT id FROM observations")} == {"o1", "o2", "o3"}
    assert sorted(r[0] for r in _rows(ours, "SELECT content FROM telemetry_reports")) == ["base", "evolution", "sleep"]
    assert _rows(ours, "SELECT calls FROM budget") == [(5,)]
    assert _rows(ours, "SELECT status FROM observations WHERE id='o1'") == [("superseded",)]


def test_a_schema_difference_is_a_conflict(tmp_path):
    base, ours, theirs = tmp_path / "base.db", tmp_path / "ours.db", tmp_path / "theirs.db"
    _db(base)
    shutil.copyfile(base, ours)
    shutil.copyfile(base, theirs)
    with sqlite3.connect(theirs) as db:
        db.execute("ALTER TABLE budget ADD COLUMN extra TEXT")
    before = ours.read_bytes()
    done = subprocess.run([sys.executable, str(SCRIPT), str(base), str(ours), str(theirs)], capture_output=True)
    assert done.returncode == 1 and ours.read_bytes() == before


def test_workflows_register_the_driver():
    attributes = (ROOT / ".gitattributes").read_text(encoding="utf-8")
    assert "aether/memory/memory.db merge=aether-sqlite" in attributes
    for name in ("aether_sleep.yml", "aether_measure.yml"):
        text = (ROOT / ".github" / "workflows" / name).read_text(encoding="utf-8")
        assert "merge.aether-sqlite.driver" in text, name
