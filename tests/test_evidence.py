from __future__ import annotations

import sqlite3

from aether_genesis.contracts import ResearchEvent
from aether_genesis.evidence import EvidenceLedger


def test_ledger_appends_and_verifies_hash_chain(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "evidence.sqlite3")
    first = ResearchEvent(event_type="observation", payload={"score": 0.4})
    second = ResearchEvent(event_type="experiment", payload={"status": "failed"})
    assert ledger.append(first)["seq"] == 1
    assert ledger.append(second)["seq"] == 2
    assert len(ledger) == 2
    assert ledger.verify() == []
    assert [item["event_id"] for item in ledger.events()] == [first.event_id, second.event_id]


def test_ledger_rejects_duplicate_event_id(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "evidence.sqlite3")
    event = ResearchEvent(event_type="observation", payload={})
    ledger.append(event)
    try:
        ledger.append(event)
    except sqlite3.IntegrityError:
        pass
    else:
        raise AssertionError("duplicate event IDs must be rejected")


def test_ledger_detects_offline_tampering(tmp_path) -> None:
    path = tmp_path / "evidence.sqlite3"
    ledger = EvidenceLedger(path)
    ledger.append(ResearchEvent(event_type="observation", payload={"score": 0.4}))
    with sqlite3.connect(path) as connection:
        connection.execute("DROP TRIGGER evidence_events_no_update")
        connection.execute(
            "UPDATE evidence_events SET event_json = ? WHERE seq = 1",
            ('{"event_id":"forged","content_sha256":"bad"}',),
        )
    assert any("digest" in issue or "ID mismatch" in issue for issue in ledger.verify())


def test_ledger_rejects_updates_and_deletes(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "evidence.sqlite3")
    ledger.append(ResearchEvent(event_type="observation", payload={}))
    with sqlite3.connect(ledger.path) as connection:
        try:
            connection.execute("DELETE FROM evidence_events WHERE seq = 1")
        except sqlite3.IntegrityError as exc:
            assert "append-only" in str(exc)
        else:
            raise AssertionError("ledger delete must be blocked")


def test_legacy_schema_is_migrated_without_losing_events(tmp_path) -> None:
    path = tmp_path / "legacy.sqlite3"
    original = EvidenceLedger(path)
    event = ResearchEvent(event_type="legacy", payload={"retained": True})
    original.append(event)
    with sqlite3.connect(path) as connection:
        connection.execute("PRAGMA user_version = 0")

    migrated = EvidenceLedger(path)
    with sqlite3.connect(path) as connection:
        schema_version = connection.execute("PRAGMA user_version").fetchone()[0]
    assert schema_version == EvidenceLedger.SCHEMA_VERSION
    assert migrated.events()[0]["event_id"] == event.event_id
    assert migrated.verify() == []


def test_newer_database_schema_is_rejected_without_mutation(tmp_path) -> None:
    path = tmp_path / "future.sqlite3"
    with sqlite3.connect(path) as connection:
        connection.execute("PRAGMA user_version = 99")

    try:
        EvidenceLedger(path)
    except RuntimeError as exc:
        assert "newer than supported" in str(exc)
    else:
        raise AssertionError("a newer schema must fail closed")

    with sqlite3.connect(path) as connection:
        tables = connection.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table'"
        ).fetchall()
        assert tables == []


def test_ledger_reopens_after_coordinator_restart_and_continues_chain(tmp_path) -> None:
    path = tmp_path / "restart.sqlite3"
    first = EvidenceLedger(path)
    first.append(ResearchEvent(event_type="before-restart", payload={"step": 1}))
    del first

    resumed = EvidenceLedger(path)
    assert resumed.verify() == []
    assert len(resumed) == 1
    resumed.append(ResearchEvent(event_type="after-restart", payload={"step": 2}))
    assert resumed.verify() == []
    assert [event["event_type"] for event in resumed.events()] == [
        "before-restart",
        "after-restart",
    ]


def test_checkpoint_anchor_detects_ledger_tail_truncation(tmp_path) -> None:
    path = tmp_path / "anchored.sqlite3"
    ledger = EvidenceLedger(path)
    ledger.append(ResearchEvent(event_type="first", payload={"index": 1}))
    ledger.append(ResearchEvent(event_type="second", payload={"index": 2}))
    checkpoint = ledger.export_checkpoint(tmp_path / "checkpoint.json")
    assert ledger.verify_against_checkpoint(checkpoint) == []

    ledger.append(ResearchEvent(event_type="third", payload={"index": 3}))
    assert ledger.verify_against_checkpoint(checkpoint) == []

    with sqlite3.connect(path) as connection:
        connection.execute("DROP TRIGGER evidence_events_no_delete")
        connection.execute("DELETE FROM evidence_events WHERE seq >= 2")
    issues = ledger.verify_against_checkpoint(checkpoint)
    assert any("shorter than the checkpoint" in issue for issue in issues)


def test_checkpoint_anchor_rejects_modified_checkpoint_digest(tmp_path) -> None:
    import json

    ledger = EvidenceLedger(tmp_path / "evidence.sqlite3")
    ledger.append(ResearchEvent(event_type="observation", payload={"score": 0.5}))
    checkpoint = ledger.export_checkpoint(tmp_path / "checkpoint.json")
    data = json.loads(checkpoint.read_text(encoding="utf-8"))
    data["head_record_sha256"] = "f" * 64
    checkpoint.write_text(json.dumps(data), encoding="utf-8")
    assert ledger.verify_against_checkpoint(checkpoint) == ["checkpoint digest mismatch"]


def test_sqlite_connections_use_full_synchronous_durability(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "durable.sqlite3")
    connection = ledger._connect()
    try:
        assert connection.execute("PRAGMA synchronous").fetchone()[0] == 2
    finally:
        connection.close()


def test_disk_full_append_is_atomic_and_preserves_existing_ledger(tmp_path) -> None:
    path = tmp_path / "full.sqlite3"
    ledger = EvidenceLedger(path)
    ledger.append(ResearchEvent(event_type="baseline", payload={"value": "kept"}))
    with sqlite3.connect(path) as connection:
        pages = int(connection.execute("PRAGMA page_count").fetchone()[0])
    original_connect = ledger._connect

    def limited_connection():
        connection = original_connect()
        connection.execute(f"PRAGMA max_page_count = {pages}")
        return connection

    ledger._connect = limited_connection
    before = ledger.checkpoint()
    try:
        ledger.append(
            ResearchEvent(
                event_type="disk-full",
                payload={"value": "x" * 500_000},
            )
        )
    except sqlite3.OperationalError as exc:
        assert "full" in str(exc).lower() or "disk" in str(exc).lower()
    else:
        raise AssertionError("SQLite disk-full simulation unexpectedly succeeded")
    assert ledger.verify() == []
    assert ledger.checkpoint() == before


def test_signed_checkpoint_detects_forged_local_replacement(tmp_path, monkeypatch) -> None:
    import json

    monkeypatch.setenv("AETHER_EVIDENCE_HMAC_KEY", "test-key-" + "x" * 40)
    monkeypatch.setenv("AETHER_REQUIRE_SIGNED_CHECKPOINTS", "1")
    ledger = EvidenceLedger(tmp_path / "signed.sqlite3")
    ledger.append(ResearchEvent(event_type="experiment.finished", payload={"status": "rejected"}))
    checkpoint_path = ledger.export_checkpoint(tmp_path / "signed-checkpoint.json")
    signed = json.loads(checkpoint_path.read_text(encoding="utf-8"))
    assert signed["signature_algorithm"] == "hmac-sha256"
    assert ledger.verify_against_checkpoint(checkpoint_path) == []

    # An attacker can recompute public SHA-256 fields, but cannot forge the HMAC.
    forged = {
        "sequence": signed["sequence"],
        "head_record_sha256": "f" * 64,
    }
    forged["checkpoint_sha256"] = (
        __import__("hashlib")
        .sha256(json.dumps(forged, sort_keys=True, separators=(",", ":")).encode())
        .hexdigest()
    )
    forged["signature_algorithm"] = "hmac-sha256"
    forged["signature_hmac_sha256"] = "0" * 64
    checkpoint_path.write_text(json.dumps(forged), encoding="utf-8")
    assert ledger.verify_against_checkpoint(checkpoint_path) == ["checkpoint signature mismatch"]


def test_strict_checkpoint_mode_rejects_unsigned_anchor(tmp_path, monkeypatch) -> None:
    monkeypatch.delenv("AETHER_EVIDENCE_HMAC_KEY", raising=False)
    monkeypatch.setenv("AETHER_REQUIRE_SIGNED_CHECKPOINTS", "1")
    ledger = EvidenceLedger(tmp_path / "strict.sqlite3")
    ledger.append(ResearchEvent(event_type="observation", payload={"ok": True}))
    try:
        ledger.checkpoint()
    except ValueError as exc:
        assert "AETHER_EVIDENCE_HMAC_KEY" in str(exc)
    else:
        raise AssertionError("strict mode must reject unsigned checkpoints")
