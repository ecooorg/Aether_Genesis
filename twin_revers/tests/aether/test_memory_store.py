import sqlite3
import subprocess
from pathlib import Path

import pytest

from scripts import memory_store as store  # noqa: F401  (imported for the module-level paths in the tests below)


def git(cwd, *args):
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout


def make_db(path: Path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path)
    db.execute("CREATE TABLE IF NOT EXISTS obs (id INTEGER PRIMARY KEY, note TEXT)")
    db.executemany("INSERT INTO obs (note) VALUES (?)", [(r,) for r in rows])
    db.commit()
    db.close()


def notes(path: Path):
    db = sqlite3.connect(path)
    try:
        return sorted(r[0] for r in db.execute("SELECT note FROM obs"))
    finally:
        db.close()


@pytest.fixture
def world(tmp_path, monkeypatch):
    remote_work = tmp_path / "seed"
    git(tmp_path, "init", "-q", "-b", "main", str(remote_work))
    git(remote_work, "config", "user.email", "t@t")
    git(remote_work, "config", "user.name", "t")
    make_db(remote_work / "reverse/memory.db", ["one"])
    git(remote_work, "add", "-A")
    git(remote_work, "commit", "-q", "-m", "seed")
    bare = tmp_path / "remote.git"
    git(tmp_path, "clone", "-q", "--bare", str(remote_work), str(bare))
    git(bare, "config", "receive.denyCurrentBranch", "ignore")
    repo = tmp_path / "repo"
    git(tmp_path, "init", "-q", "-b", "main", str(repo))
    git(repo, "config", "user.email", "t@t")
    git(repo, "config", "user.name", "t")
    (repo / ".gitignore").write_text("aether/memory/memory.db\n")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "init")
    monkeypatch.setenv("MEMORY_STORE_URL", str(bare))
    monkeypatch.setattr(store, "ROOT", repo)
    monkeypatch.setattr(store, "DB", repo / "aether/memory/memory.db")
    monkeypatch.setattr(store, "WORK", tmp_path / "work")
    return repo, bare, tmp_path


def remote_notes(bare, tmp_path):
    check = tmp_path / "check"
    subprocess.run(["rm", "-rf", str(check)])
    git(tmp_path, "clone", "-q", str(bare), str(check))
    return notes(check / "reverse/memory.db")


def test_fetch_loads_the_live_database_and_stage_saves_it_without_a_commit_in_main(world):
    repo, bare, tmp = world
    assert store.fetch() == 0
    assert notes(store.DB) == ["one"]  # the live copy was loaded
    make_db(store.DB, ["two"])
    store.stage()
    assert remote_notes(bare, tmp) == ["one", "two"]
    assert git(repo, "status", "--porcelain").strip() == ""  # the live copy is git-ignored
    assert notes(store.DB) == ["one", "two"]  # later steps of the workflow still see it


def test_two_writers_both_keep_their_rows(world):
    repo, bare, tmp = world
    store.fetch()
    make_db(store.DB, ["mine"])
    other = tmp / "other"
    subprocess.run(["rm", "-rf", str(other)])
    git(tmp, "clone", "-q", str(bare), str(other))
    git(other, "config", "user.email", "t@t")
    git(other, "config", "user.name", "t")
    make_db(other / "reverse/memory.db", ["theirs"])
    git(other, "commit", "-qam", "other writer")
    git(other, "push", "-q", "origin", "HEAD:main")
    store.stage()
    assert remote_notes(bare, tmp) == ["mine", "one", "theirs"]


def test_without_a_reachable_store_nothing_is_committed_or_saved(world, monkeypatch):
    repo, bare, tmp = world
    monkeypatch.setenv("MEMORY_STORE_URL", str(tmp / "missing.git"))
    store.fetch()
    make_db(store.DB, ["new"])
    store.stage()
    assert git(repo, "status", "--porcelain").strip() == ""
    assert remote_notes(bare, tmp) == ["one"]
