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
        connection.execute("UPDATE evidence_events SET event_json = ? WHERE seq = 1",
                           ('{"event_id":"forged","content_sha256":"bad"}',))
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
