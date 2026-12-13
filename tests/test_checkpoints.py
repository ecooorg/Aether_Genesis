from __future__ import annotations

import json

import pytest

from aether_genesis.contracts import ResearchEvent
from aether_genesis.evidence import EvidenceLedger


def test_checkpoint_binds_ledger_head_and_exports_once(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "events.sqlite3")
    ledger.append(ResearchEvent(event_type="test.event", payload={"value": 1}))
    checkpoint = ledger.checkpoint()
    assert checkpoint["sequence"] == 1
    assert len(checkpoint["head_record_sha256"]) == 64
    assert len(checkpoint["checkpoint_sha256"]) == 64
    path = ledger.export_checkpoint(tmp_path / "anchors" / "checkpoint.json")
    assert json.loads(path.read_text(encoding="utf-8")) == checkpoint
    with pytest.raises(FileExistsError, match="already exists"):
        ledger.export_checkpoint(path)


def test_checkpoint_refuses_invalid_ledger(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "events.sqlite3")
    ledger.append(ResearchEvent(event_type="test.event", payload={"value": 1}))
    with ledger._connection() as connection:
        connection.execute("DROP TRIGGER evidence_events_no_update")
        connection.execute(
            "UPDATE evidence_events SET record_hash = ? WHERE seq = 1", ("f" * 64,)
        )
    with pytest.raises(ValueError, match="invalid evidence ledger"):
        ledger.checkpoint()
