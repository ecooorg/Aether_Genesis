"""Append-only SQLite evidence ledger with a verifiable SHA-256 hash chain."""
from __future__ import annotations

import hashlib
import hmac
import json
import os
import sqlite3
import tempfile
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

from .contracts import ResearchEvent


def _canonical(value: Any) -> str:
    return json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    )

def _sha256(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()

def _event_digest(data: dict[str, Any]) -> str:
    body = {key: value for key, value in data.items() if key != "content_sha256"}
    return _sha256(_canonical(body))

def _record_digest(seq: int, event_id: str, event_digest: str, previous: str) -> str:
    envelope = {
        "seq": seq,
        "event_id": event_id,
        "event_sha256": event_digest,
        "previous_hash": previous,
    }
    return _sha256(_canonical(envelope))

class EvidenceLedger:
    """Durable append-only event ledger. A valid chain proves integrity, not truth."""
    GENESIS_HASH = "0" * 64

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._initialize()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.path, timeout=30.0)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        connection.execute("PRAGMA busy_timeout = 30000")
        connection.execute("PRAGMA synchronous = FULL")
        return connection

    @contextmanager
    def _connection(self) -> Iterator[sqlite3.Connection]:
        connection = self._connect()
        try:
            yield connection
            connection.commit()
        except BaseException:
            connection.rollback()
            raise
        finally:
            connection.close()

    SCHEMA_VERSION = 1

    def _initialize(self) -> None:
        with self._connection() as connection:
            current_version = int(connection.execute("PRAGMA user_version").fetchone()[0])
            if current_version > self.SCHEMA_VERSION:
                raise RuntimeError(
                    f"evidence database schema {current_version} is newer than "
                    f"supported schema {self.SCHEMA_VERSION}"
                )
            connection.execute("PRAGMA journal_mode = WAL")
            if current_version == 0:
                connection.executescript("""
                    CREATE TABLE IF NOT EXISTS evidence_events (
                        seq INTEGER PRIMARY KEY AUTOINCREMENT,
                        event_id TEXT NOT NULL UNIQUE,
                        event_json TEXT NOT NULL,
                        event_sha256 TEXT NOT NULL,
                        previous_hash TEXT NOT NULL,
                        record_hash TEXT NOT NULL
                    );
                    CREATE TRIGGER IF NOT EXISTS evidence_events_no_update
                    BEFORE UPDATE ON evidence_events
                    BEGIN SELECT RAISE(ABORT, 'evidence ledger is append-only'); END;
                    CREATE TRIGGER IF NOT EXISTS evidence_events_no_delete
                    BEFORE DELETE ON evidence_events
                    BEGIN SELECT RAISE(ABORT, 'evidence ledger is append-only'); END;
                """)
                connection.execute(f"PRAGMA user_version = {self.SCHEMA_VERSION}")
            elif current_version == self.SCHEMA_VERSION:
                connection.executescript("""
                    CREATE TRIGGER IF NOT EXISTS evidence_events_no_update
                    BEFORE UPDATE ON evidence_events
                    BEGIN SELECT RAISE(ABORT, 'evidence ledger is append-only'); END;
                    CREATE TRIGGER IF NOT EXISTS evidence_events_no_delete
                    BEFORE DELETE ON evidence_events
                    BEGIN SELECT RAISE(ABORT, 'evidence ledger is append-only'); END;
                """)

    def append(
        self, event: ResearchEvent, *, expected_head_seq: int | None = None
    ) -> dict[str, Any]:
        data = event.to_dict()
        event_json = _canonical(data)
        event_hash = _event_digest(data)
        if data.get("content_sha256") != event_hash:
            raise ValueError("event content digest does not match its payload")
        with self._connection() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT seq, record_hash FROM evidence_events ORDER BY seq DESC LIMIT 1"
            ).fetchone()
            current_seq = int(row["seq"]) if row is not None else 0
            if expected_head_seq is not None and current_seq != expected_head_seq:
                raise ValueError("evidence ledger head changed; retry the state transition")
            previous = str(row["record_hash"]) if row is not None else self.GENESIS_HASH
            seq = current_seq + 1
            record_hash = _record_digest(seq, event.event_id, event_hash, previous)
            connection.execute(
                """INSERT INTO evidence_events
                   (seq, event_id, event_json, event_sha256, previous_hash, record_hash)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (seq, event.event_id, event_json, event_hash, previous, record_hash),
            )
        return {"seq": seq, "event_id": event.event_id, "event_sha256": event_hash,
                "previous_hash": previous, "record_hash": record_hash}

    def verify(self) -> list[str]:
        problems: list[str] = []
        previous = self.GENESIS_HASH
        expected_seq = 1
        try:
            with self._connection() as connection:
                rows = connection.execute(
                    """SELECT seq, event_id, event_json, event_sha256, previous_hash, record_hash
                       FROM evidence_events ORDER BY seq"""
                ).fetchall()
        except sqlite3.Error as exc:
            return [f"ledger cannot be read: {exc}"]
        for row in rows:
            seq = int(row["seq"])
            if seq != expected_seq:
                problems.append(f"sequence gap: expected {expected_seq}, found {seq}")
            try:
                data = json.loads(str(row["event_json"]))
                if not isinstance(data, dict):
                    raise ValueError("event JSON must be an object")
                calculated = _event_digest(data)
                if data.get("content_sha256") != calculated:
                    problems.append(f"event {seq}: embedded content digest mismatch")
                if calculated != row["event_sha256"]:
                    problems.append(f"event {seq}: stored event digest mismatch")
                if data.get("event_id") != row["event_id"]:
                    problems.append(f"event {seq}: event ID mismatch")
            except (json.JSONDecodeError, TypeError, ValueError) as exc:
                problems.append(f"event {seq}: invalid event JSON: {exc}")
                calculated = str(row["event_sha256"])
            if row["previous_hash"] != previous:
                problems.append(f"event {seq}: broken previous-hash link")
            expected_hash = _record_digest(seq, str(row["event_id"]), calculated, previous)
            if row["record_hash"] != expected_hash:
                problems.append(f"event {seq}: record hash mismatch")
            previous = str(row["record_hash"])
            expected_seq = seq + 1
        return problems

    def checkpoint(self) -> dict[str, Any]:
        """Return a verifiable local checkpoint; it is not a signed external anchor."""
        problems = self.verify()
        if problems:
            raise ValueError(f"cannot checkpoint an invalid evidence ledger: {problems[0]}")
        with self._connection() as connection:
            row = connection.execute(
                "SELECT seq, record_hash FROM evidence_events ORDER BY seq DESC LIMIT 1"
            ).fetchone()
        sequence = int(row["seq"]) if row is not None else 0
        head_hash = str(row["record_hash"]) if row is not None else self.GENESIS_HASH
        body = {"sequence": sequence, "head_record_sha256": head_hash}
        checkpoint_hash = hashlib.sha256(_canonical(body).encode("utf-8")).hexdigest()
        checkpoint = {**body, "checkpoint_sha256": checkpoint_hash}
        signing_key = os.environ.get("AETHER_EVIDENCE_HMAC_KEY")
        require_signature = os.environ.get(
            "AETHER_REQUIRE_SIGNED_CHECKPOINTS", ""
        ).lower() in {"1", "true", "yes"}
        if signing_key is None:
            if require_signature:
                raise ValueError(
                    "signed evidence checkpoints are required but "
                    "AETHER_EVIDENCE_HMAC_KEY is unavailable"
                )
            return checkpoint
        key_bytes = signing_key.encode("utf-8")
        if len(key_bytes) < 32:
            raise ValueError("AETHER_EVIDENCE_HMAC_KEY must contain at least 32 bytes")
        signature = hmac.new(
            key_bytes, _canonical(checkpoint).encode("utf-8"), hashlib.sha256
        ).hexdigest()
        return {
            **checkpoint,
            "signature_algorithm": "hmac-sha256",
            "signature_hmac_sha256": signature,
        }

    def verify_against_checkpoint(self, path: str | Path) -> list[str]:
        """Verify the ledger still contains the prefix captured by a local checkpoint."""
        problems = self.verify()
        if problems:
            return problems
        try:
            checkpoint = json.loads(Path(path).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            return [f"checkpoint cannot be read: {exc}"]
        if not isinstance(checkpoint, dict):
            return ["checkpoint must be a JSON object"]
        sequence = checkpoint.get("sequence")
        head_hash = checkpoint.get("head_record_sha256")
        checkpoint_hash = checkpoint.get("checkpoint_sha256")
        if (
            isinstance(sequence, bool) or not isinstance(sequence, int) or sequence < 0
            or not isinstance(head_hash, str) or len(head_hash) != 64
            or not isinstance(checkpoint_hash, str) or len(checkpoint_hash) != 64
        ):
            return ["checkpoint fields are malformed"]
        body = {"sequence": sequence, "head_record_sha256": head_hash}
        expected_hash = hashlib.sha256(_canonical(body).encode("utf-8")).hexdigest()
        if checkpoint_hash != expected_hash:
            return ["checkpoint digest mismatch"]
        signature_algorithm = checkpoint.get("signature_algorithm")
        signature = checkpoint.get("signature_hmac_sha256")
        require_signature = os.environ.get(
            "AETHER_REQUIRE_SIGNED_CHECKPOINTS", ""
        ).lower() in {"1", "true", "yes"}
        if signature_algorithm is not None or signature is not None:
            if signature_algorithm != "hmac-sha256" or not isinstance(signature, str):
                return ["checkpoint signature fields are malformed"]
            signing_key = os.environ.get("AETHER_EVIDENCE_HMAC_KEY")
            if signing_key is None:
                return ["checkpoint signing key is unavailable"]
            key_bytes = signing_key.encode("utf-8")
            if len(key_bytes) < 32:
                return ["checkpoint signing key is too short"]
            signed_body = {
                "sequence": sequence,
                "head_record_sha256": head_hash,
                "checkpoint_sha256": checkpoint_hash,
            }
            expected_signature = hmac.new(
                key_bytes, _canonical(signed_body).encode("utf-8"), hashlib.sha256
            ).hexdigest()
            if not hmac.compare_digest(signature, expected_signature):
                return ["checkpoint signature mismatch"]
        elif require_signature:
            return ["checkpoint signature is required but missing"]
        if sequence == 0:
            if head_hash != self.GENESIS_HASH:
                return ["checkpoint genesis hash mismatch"]
            return []
        with self._connection() as connection:
            row = connection.execute(
                "SELECT record_hash FROM evidence_events WHERE seq = ?", (sequence,)
            ).fetchone()
            head = connection.execute(
                "SELECT COALESCE(MAX(seq), 0) AS head_seq FROM evidence_events"
            ).fetchone()
        current_sequence = int(head["head_seq"])
        if current_sequence < sequence:
            return ["ledger is shorter than the checkpoint; event history was truncated"]
        if row is None or str(row["record_hash"]) != head_hash:
            return ["ledger prefix does not match the checkpoint anchor"]
        return []

    def export_checkpoint(self, path: str | Path) -> Path:
        """Atomically export a checkpoint without overwriting an earlier anchor."""
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        content = json.dumps(self.checkpoint(), sort_keys=True, indent=2) + "\n"
        descriptor, temporary = tempfile.mkstemp(prefix=".ledger-checkpoint-", dir=target.parent)
        try:
            with os.fdopen(descriptor, "w", encoding="utf-8") as stream:
                stream.write(content)
                stream.flush()
                os.fsync(stream.fileno())
            try:
                os.link(temporary, target)
            except FileExistsError as exc:
                raise FileExistsError(f"checkpoint already exists: {target}") from exc
        finally:
            Path(temporary).unlink(missing_ok=True)
        return target

    def snapshot(self) -> tuple[list[dict[str, Any]], int]:
        """Read a consistent event list and head sequence in one SQLite snapshot."""
        with self._connection() as connection:
            rows = connection.execute(
                "SELECT event_json FROM evidence_events ORDER BY seq"
            ).fetchall()
            head = connection.execute(
                "SELECT COALESCE(MAX(seq), 0) AS head_seq FROM evidence_events"
            ).fetchone()
        events = [json.loads(str(row["event_json"])) for row in rows]
        return events, int(head["head_seq"])

    def events(self) -> list[dict[str, Any]]:
        return self.snapshot()[0]

    def __len__(self) -> int:
        with self._connection() as connection:
            row = connection.execute("SELECT COUNT(*) AS count FROM evidence_events").fetchone()
        return int(row["count"])
