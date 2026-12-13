"""Event-sourced review and outcome calibration for model-generated research proposals."""
from __future__ import annotations

import hashlib
import json
import math
import re
from collections.abc import Mapping, Sequence
from typing import Any

from .contracts import ResearchEvent
from .evidence import EvidenceLedger

_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_IDENTIFIER = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,119}$")
_REQUIRED_FIELDS = (
    "id", "title", "problem", "hypothesis", "intervention", "test_plan",
    "success_metric", "falsification_condition", "risk", "prerequisites",
)
_TERMINAL_EXPERIMENTS = {"passed", "failed", "inconclusive", "timed_out", "cancelled"}


def _canonical(value: Mapping[str, Any]) -> str:
    return json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False
    )


class ProposalRegistry:
    """Record human decisions and measured experiment outcomes against proposal identities."""

    def __init__(self, ledger: EvidenceLedger) -> None:
        self.ledger = ledger

    def _snapshot(self) -> tuple[dict[str, dict[str, Any]], list[dict[str, Any]], int]:
        problems = self.ledger.verify()
        if problems:
            raise ValueError(f"proposal evidence ledger integrity failure: {problems[0]}")
        events, head_seq = self.ledger.snapshot()
        states: dict[str, dict[str, Any]] = {}
        for event in events:
            event_type = event.get("event_type")
            payload = event.get("payload", {})
            if not isinstance(payload, dict):
                raise ValueError("proposal ledger contains a malformed payload")
            ref = payload.get("proposal_ref")
            if not isinstance(ref, str):
                continue
            if event_type == "research.model_proposal.registered":
                if ref in states:
                    raise ValueError("proposal registry contains a duplicate registration")
                proposal = payload.get("proposal")
                proposal_digest = payload.get("proposal_sha256")
                source_digest = payload.get("source_document_sha256")
                score = payload.get("quality_score")
                proposal_id = payload.get("proposal_id")
                cycle_id = payload.get("cycle_id")
                if (
                    not isinstance(proposal, dict)
                    or not isinstance(proposal_digest, str)
                    or not _SHA256.fullmatch(proposal_digest)
                    or hashlib.sha256(_canonical(proposal).encode("utf-8")).hexdigest()
                    != proposal_digest
                    or not isinstance(source_digest, str)
                    or not _SHA256.fullmatch(source_digest)
                    or isinstance(score, bool)
                    or not isinstance(score, int)
                    or not 0 <= score <= 100
                    or not isinstance(proposal_id, str)
                    or not _IDENTIFIER.fullmatch(proposal_id)
                    or not isinstance(cycle_id, str)
                    or not _IDENTIFIER.fullmatch(cycle_id)
                    or proposal.get("id") != proposal_id
                    or ref != f"{cycle_id}/{proposal_id}"
                ):
                    raise ValueError("proposal registration event failed semantic validation")
                for field in _REQUIRED_FIELDS:
                    value = proposal.get(field)
                    if not isinstance(value, str) or not value.strip() or len(value) > 1200:
                        raise ValueError("registered proposal content is malformed")
                states[ref] = {
                    "proposal_ref": ref,
                    "proposal_id": proposal_id,
                    "cycle_id": cycle_id,
                    "proposal_sha256": proposal_digest,
                    "quality_score": score,
                    "decision": None,
                    "experiment_id": None,
                    "outcome": None,
                }
            elif event_type == "research.model_proposal.reviewed":
                state = states.get(ref)
                if state is None or state["decision"] is not None:
                    raise ValueError("invalid proposal review transition")
                decision = payload.get("decision")
                reviewer_reference = payload.get("reviewer_reference")
                reviewer_actor = payload.get("reviewer_actor")
                if not isinstance(decision, str) or decision not in {
                    "approved", "rejected"
                } or (
                    not isinstance(reviewer_reference, str)
                    or not reviewer_reference.strip()
                    or len(reviewer_reference) > 300
                ) or (
                    reviewer_actor is not None
                    and (
                        not isinstance(reviewer_actor, str)
                        or not reviewer_actor.strip()
                        or len(reviewer_actor) > 100
                    )
                ):
                    raise ValueError("proposal review event is malformed")
                state["decision"] = decision
                state["reviewer_reference"] = reviewer_reference
                state["reviewer_actor"] = reviewer_actor
            elif event_type == "research.model_proposal.linked":
                state = states.get(ref)
                if state is None or state["decision"] != "approved" or (
                    state["experiment_id"] is not None
                ):
                    raise ValueError("invalid proposal-to-experiment transition")
                experiment_id = payload.get("experiment_id")
                if not isinstance(experiment_id, str) or not _IDENTIFIER.fullmatch(
                    experiment_id
                ) or any(
                    other["experiment_id"] == experiment_id
                    for other in states.values()
                ):
                    raise ValueError("proposal experiment-link event is malformed or reused")
                state["experiment_id"] = experiment_id
            elif event_type == "research.model_proposal.outcome_recorded":
                state = states.get(ref)
                if state is None or state["experiment_id"] != payload["experiment_id"] or (
                    state["outcome"] is not None
                ):
                    raise ValueError("invalid proposal outcome transition")
                status = payload.get("status")
                metrics = payload.get("metrics")
                evaluator_version = payload.get("evaluator_version")
                artifact_sha256 = payload.get("artifact_sha256")
                if not isinstance(status, str) or status not in _TERMINAL_EXPERIMENTS or (
                    not isinstance(metrics, dict)
                ) or (
                    any(
                        isinstance(value, bool)
                        or not isinstance(value, (int, float))
                        or not math.isfinite(value)
                        for value in metrics.values()
                    )
                ) or not isinstance(evaluator_version, str) or not evaluator_version.strip() or (
                    artifact_sha256 is not None
                    and (
                        not isinstance(artifact_sha256, str)
                        or not _SHA256.fullmatch(artifact_sha256)
                    )
                ):
                    raise ValueError("proposal outcome event is malformed")
                state["outcome"] = status
                state["metrics"] = metrics
                state["evaluator_version"] = evaluator_version
                state["artifact_sha256"] = artifact_sha256
        return states, events, head_seq

    def register(
        self,
        proposals: Sequence[Mapping[str, Any]],
        *,
        cycle_id: str,
        source_document_sha256: str,
    ) -> tuple[str, ...]:
        if not isinstance(cycle_id, str) or not _IDENTIFIER.fullmatch(cycle_id):
            raise ValueError("proposal cycle_id is malformed")
        if not isinstance(source_document_sha256, str) or not _SHA256.fullmatch(
            source_document_sha256
        ):
            raise ValueError("proposal source digest must be a SHA-256 value")
        if not 1 <= len(proposals) <= 5:
            raise ValueError("proposal registration requires one to five proposals")
        cleaned: list[dict[str, Any]] = []
        refs: list[str] = []
        for item in proposals:
            if not isinstance(item, Mapping):
                raise ValueError("proposal must be an object")
            proposal: dict[str, Any] = {}
            for field in _REQUIRED_FIELDS:
                value = item.get(field)
                if not isinstance(value, str) or not value.strip() or len(value) > 1200:
                    raise ValueError(f"proposal field {field} is invalid")
                proposal[field] = value.strip()
            proposal_id = proposal["id"]
            if not _IDENTIFIER.fullmatch(proposal_id):
                raise ValueError("proposal id is malformed")
            score = item.get("quality_score", 0)
            if isinstance(score, bool) or not isinstance(score, int) or not 0 <= score <= 100:
                raise ValueError(
                    "proposal quality score must be an integer from zero to one hundred"
                )
            proposal["quality_score"] = score
            ref = f"{cycle_id}/{proposal_id}"
            if len(ref) > 240:
                raise ValueError("proposal reference is too long")
            refs.append(ref)
            cleaned.append(proposal)
        if len(refs) != len(set(refs)):
            raise ValueError("proposal IDs must be unique within a cycle")

        states, _, head_seq = self._snapshot()
        events_to_append: list[ResearchEvent] = []
        for ref, proposal in zip(refs, cleaned, strict=True):
            digest = hashlib.sha256(_canonical(proposal).encode("utf-8")).hexdigest()
            existing = states.get(ref)
            if existing is not None:
                if existing["proposal_sha256"] != digest:
                    raise ValueError("proposal reference already exists with different content")
                continue
            events_to_append.append(ResearchEvent(
                event_type="research.model_proposal.registered",
                payload={
                    "proposal_ref": ref,
                    "proposal_id": proposal["id"],
                    "cycle_id": cycle_id,
                    "proposal_sha256": digest,
                    "source_document_sha256": source_document_sha256,
                    "quality_score": proposal["quality_score"],
                    "proposal": proposal,
                },
                provenance={"source_document_sha256": source_document_sha256},
            ))
        for event in events_to_append:
            appended = self.ledger.append(event, expected_head_seq=head_seq)
            head_seq = int(appended["seq"])
        return tuple(refs)

    def review(
        self, proposal_ref: str, *, decision: str, reviewer_reference: str,
        reviewer_actor: str | None = None,
    ) -> dict[str, Any]:
        if not isinstance(proposal_ref, str) or not 1 <= len(proposal_ref) <= 240:
            raise ValueError("proposal reference is malformed")
        if not isinstance(decision, str) or decision not in {"approved", "rejected"}:
            raise ValueError("proposal decision must be approved or rejected")
        if (
            not isinstance(reviewer_reference, str)
            or not reviewer_reference.strip()
            or len(reviewer_reference) > 300
        ):
            raise ValueError("reviewer reference is required and bounded")
        if reviewer_actor is not None and (
            not isinstance(reviewer_actor, str)
            or not reviewer_actor.strip()
            or len(reviewer_actor) > 100
        ):
            raise ValueError("reviewer actor is malformed")
        states, _, head_seq = self._snapshot()
        state = states.get(proposal_ref)
        if state is None:
            raise ValueError("unknown proposal reference")
        if state["decision"] is not None:
            raise ValueError("proposal has already been reviewed")
        return self.ledger.append(
            ResearchEvent(
                event_type="research.model_proposal.reviewed",
                payload={
                    "proposal_ref": proposal_ref,
                    "decision": decision,
                    "reviewer_reference": reviewer_reference,
                    "reviewer_actor": reviewer_actor,
                },
            ),
            expected_head_seq=head_seq,
        )

    def link_experiment(self, proposal_ref: str, experiment_id: str) -> dict[str, Any]:
        if not isinstance(proposal_ref, str) or not 1 <= len(proposal_ref) <= 240:
            raise ValueError("proposal reference is malformed")
        if not isinstance(experiment_id, str) or not _IDENTIFIER.fullmatch(experiment_id):
            raise ValueError("experiment_id is malformed")
        states, events, head_seq = self._snapshot()
        state = states.get(proposal_ref)
        if state is None or state["decision"] != "approved":
            raise ValueError("only an approved proposal can be linked to an experiment")
        if state["experiment_id"] is not None:
            raise ValueError("proposal already has a linked experiment")
        if any(
            other["experiment_id"] == experiment_id for other in states.values()
        ):
            raise ValueError("experiment is already linked to another proposal")
        if not any(
            event.get("event_type") == "experiment.proposed"
            and event.get("payload", {}).get("experiment_id") == experiment_id
            for event in events
        ):
            raise ValueError("linked experiment must already exist in the evidence ledger")
        return self.ledger.append(
            ResearchEvent(
                event_type="research.model_proposal.linked",
                payload={"proposal_ref": proposal_ref, "experiment_id": experiment_id},
            ),
            expected_head_seq=head_seq,
        )

    def record_experiment_outcome(self, proposal_ref: str) -> dict[str, Any]:
        if not isinstance(proposal_ref, str) or not 1 <= len(proposal_ref) <= 240:
            raise ValueError("proposal reference is malformed")
        states, events, head_seq = self._snapshot()
        state = states.get(proposal_ref)
        if state is None or state["decision"] != "approved" or (
            state["experiment_id"] is None
        ):
            raise ValueError("proposal must be approved and linked before outcome recording")
        if state["outcome"] is not None:
            raise ValueError("proposal already has a recorded experiment outcome")
        experiment_id = state["experiment_id"]
        finished = [
            event for event in events
            if event.get("event_type") == "experiment.finished"
            and event.get("payload", {}).get("experiment_id") == experiment_id
        ]
        if len(finished) != 1:
            raise ValueError("linked experiment must have exactly one finished event")
        payload = finished[0]["payload"]
        status = payload.get("status")
        evaluator_version = payload.get("evaluator_version")
        metrics = payload.get("metrics")
        artifact_sha256 = payload.get("artifact_sha256")
        if status not in _TERMINAL_EXPERIMENTS:
            raise ValueError("linked experiment outcome status is invalid")
        if not isinstance(evaluator_version, str) or not evaluator_version.strip():
            raise ValueError("finished experiment lacks evaluator version provenance")
        if not isinstance(metrics, dict) or any(
            isinstance(value, bool) or not isinstance(value, (int, float))
            or not math.isfinite(value)
            for value in metrics.values()
        ):
            raise ValueError("finished experiment metrics are invalid")
        if artifact_sha256 is not None and not _SHA256.fullmatch(artifact_sha256):
            raise ValueError("finished experiment artifact digest is invalid")
        return self.ledger.append(
            ResearchEvent(
                event_type="research.model_proposal.outcome_recorded",
                payload={
                    "proposal_ref": proposal_ref,
                    "experiment_id": experiment_id,
                    "status": status,
                    "metrics": metrics,
                    "evaluator_version": evaluator_version,
                    "artifact_sha256": artifact_sha256,
                },
            ),
            expected_head_seq=head_seq,
        )

    def calibration_summary(self, *, minimum_samples: int = 5) -> dict[str, Any]:
        if (
            isinstance(minimum_samples, bool)
            or not isinstance(minimum_samples, int)
            or not 1 <= minimum_samples <= 1000
        ):
            raise ValueError("minimum_samples must be between one and one thousand")
        states, _, _ = self._snapshot()
        outcomes = [
            state for state in states.values()
            if state["outcome"] in _TERMINAL_EXPERIMENTS
        ]
        buckets = ((0, 49), (50, 69), (70, 89), (90, 100))
        calibration: list[dict[str, Any]] = []
        for lower, upper in buckets:
            sample = [
                state for state in outcomes
                if lower <= state["quality_score"] <= upper
            ]
            successes = sum(state["outcome"] == "passed" for state in sample)
            calibration.append({
                "quality_score_range": [lower, upper],
                "sample_count": len(sample),
                "success_count": successes,
                "success_rate": successes / len(sample) if sample else None,
                "minimum_sample_reached": len(sample) >= minimum_samples,
            })
        return {
            "registered_count": len(states),
            "reviewed_count": sum(state["decision"] is not None for state in states.values()),
            "approved_count": sum(state["decision"] == "approved" for state in states.values()),
            "rejected_count": sum(state["decision"] == "rejected" for state in states.values()),
            "linked_count": sum(state["experiment_id"] is not None for state in states.values()),
            "outcome_count": len(outcomes),
            "calibration_ready": len(outcomes) >= minimum_samples,
            "minimum_samples": minimum_samples,
            "buckets": calibration,
            "success_label": "experiment status passed",
            "quality_score_is_heuristic": True,
        }
