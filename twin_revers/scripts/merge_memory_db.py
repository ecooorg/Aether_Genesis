#!/usr/bin/env python3
"""Git merge driver for aether/memory/memory.db (SQLite): keep the rows both sides wrote.

Several workflows rewrite memory.db and push to main (test evolution every few minutes, the nightly sleep, the G4
measurement). A plain rebase conflict on the binary file used to keep one copy whole, which silently dropped the
other side's new observations (the nightly acceptance then found 0 persisted observations, 2026-12-19). This driver
merges row by row relative to the common ancestor:

* a row only the other side added is inserted (integer-id tables get a fresh id; ids are never referenced across
  tables there);
* a row only the other side changed replaces ours when ours is unchanged; if both changed it, ours wins;
* a row the other side deleted stays (nothing is deleted by a merge: Core C2).

Usage (git): ``merge.aether-sqlite.driver = python3 scripts/merge_memory_db.py %O %A %B`` with ``%A`` the version
being merged into (written in place). Exit 1 (git reports a conflict) when the schemas differ or SQLite fails.
"""

from __future__ import annotations

import shutil
import sqlite3
import sys
import tempfile
from pathlib import Path

SKIP = {"sqlite_stat1", "sqlite_sequence"}


def _tables(db: sqlite3.Connection, schema: str) -> dict[str, list[tuple[str, int]]]:
    names = [r[0] for r in db.execute(f"SELECT name FROM {schema}.sqlite_master WHERE type='table'")]
    out = {}
    for name in names:
        if name in SKIP or name.startswith("sqlite_"):
            continue
        cols = [(r[1], int(r[5])) for r in db.execute(f'PRAGMA {schema}.table_info("{name}")')]
        out[name] = cols
    return out


def _rows(db: sqlite3.Connection, schema: str, table: str, columns: list[str]) -> list[tuple]:
    quoted = ", ".join(f'"{c}"' for c in columns)
    return list(db.execute(f'SELECT {quoted} FROM {schema}."{table}"'))


def merge(base: Path, ours: Path, theirs: Path) -> dict[str, int]:
    """Merge ``theirs`` into ``ours`` (written in place) relative to ``base``; returns rows added/updated."""
    db = sqlite3.connect(ours)
    try:
        db.execute("ATTACH DATABASE ? AS base", (str(base),))
        db.execute("ATTACH DATABASE ? AS theirs", (str(theirs),))
        mine, other, old = _tables(db, "main"), _tables(db, "theirs"), _tables(db, "base")
        stats = {"inserted": 0, "updated": 0}
        for table, cols in other.items():
            if table not in mine:
                if table in old:
                    continue  # we dropped it on purpose; never resurrect
                raise ValueError(f"table {table} exists only on the other side")
            if [c for c, _ in mine[table]] != [c for c, _ in cols]:
                raise ValueError(f"schema of {table} differs")
            names = [c for c, _ in cols]
            keys = [c for c, pk in sorted(cols, key=lambda item: item[1]) if pk]
            base_rows = set(_rows(db, "base", table, names)) if table in old else set()
            changed = [row for row in _rows(db, "theirs", table, names) if row not in base_rows]
            if not changed:
                continue
            index = [names.index(k) for k in keys]
            integer_id = len(keys) == 1 and dict(
                (r[1], r[2]) for r in db.execute(f'PRAGMA main.table_info("{table}")')
            )[keys[0]].upper() == "INTEGER"
            base_by_key = {tuple(r[i] for i in index): r for r in base_rows} if keys else {}
            for row in changed:
                key = tuple(row[i] for i in index) if keys else None
                if keys and key in base_by_key:  # the other side changed an existing row
                    where = " AND ".join(f'"{k}" IS ?' for k in keys)
                    current = db.execute(
                        f'SELECT {", ".join(chr(34) + n + chr(34) for n in names)} FROM main."{table}" WHERE {where}',
                        key,
                    ).fetchone()
                    if current is None or current != base_by_key[key]:
                        continue  # we deleted or changed it too: ours wins
                    sets = ", ".join(f'"{n}" = ?' for n in names)
                    db.execute(f'UPDATE main."{table}" SET {sets} WHERE {where}', (*row, *key))
                    stats["updated"] += 1
                elif integer_id:  # a new row: fresh id, the other columns as they are
                    rest = [n for n in names if n != keys[0]]
                    values = [row[names.index(n)] for n in rest]
                    marks = ", ".join("?" for _ in rest)
                    quoted = ", ".join(f'"{n}"' for n in rest)
                    db.execute(f'INSERT INTO main."{table}" ({quoted}) VALUES ({marks})', values)
                    stats["inserted"] += 1
                else:
                    marks = ", ".join("?" for _ in names)
                    quoted = ", ".join(f'"{n}"' for n in names)
                    cursor = db.execute(f'INSERT OR IGNORE INTO main."{table}" ({quoted}) VALUES ({marks})', row)
                    stats["inserted"] += cursor.rowcount
        db.commit()
        return stats
    finally:
        db.close()


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print("usage: merge_memory_db.py BASE OURS THEIRS", file=sys.stderr)
        return 2
    base, ours, theirs = (Path(a) for a in argv)
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "merged.db"
        shutil.copyfile(ours, work)
        empty = Path(tmp) / "empty.db"
        if not base.exists() or base.stat().st_size == 0:
            sqlite3.connect(empty).close()
            base = empty
        try:
            stats = merge(base, work, theirs)
        except (sqlite3.Error, ValueError) as error:
            print(f"memory.db merge failed: {error}", file=sys.stderr)
            return 1
        shutil.copyfile(work, ours)
    print(f"memory.db merged: {stats['inserted']} rows added, {stats['updated']} rows updated", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
