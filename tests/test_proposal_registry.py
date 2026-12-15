from __future__ import annotations

import pytest

from aether_genesis.contracts import ResearchEvent
from aether_genesis.evidence import EvidenceLedger
from aether_genesis.experiments import ExperimentRegistry, ExperimentSpec
from aether_genesis.proposal_registry import ProposalRegistry

_SOURCE_SHA = "a" * 64
_CONFIG_SHA = "b" * 64
_ARTIFACT_SHA = "c" * 64
_REVIEW_SHA = "d" * 64
_REVIEW_ACTOR = "ai-model:claude-sonnet-4-5"


def _proposal(proposal_id: str = "seed-study") -> dict[str, object]:
    return {
        "id": proposal_id,
        "title": "Repeated-seed transfer evaluation",
        "problem": "Transfer scores have not been measured across independent seeds.",
        "hypothesis": "If independent seeds reduce sampling noise, score variance will fall.",
        "intervention": "Run a fixed task suite across repeated seeds.",
        "test_plan": "Run 20 seeds, measure accuracy and compare variance to baseline.",
        "success_metric": "Accuracy remains above 0.95 and variance falls by 10 percent.",
        "falsification_condition": "Reject if accuracy falls below 0.95 or variance does not fall.",
        "risk": "Repeated runs increase compute cost and may overfit a narrow public suite.",
        "prerequisites": "Pinned suite, evaluator version, seed schedule and baseline report.",
        "quality_score": 85,
    }


def test_proposal_registry_links_ai_review_to_measured_experiment_outcome(
    tmp_path,
) -> None:
    ledger = EvidenceLedger(tmp_path / "proposal-ledger.sqlite3")
    proposals = ProposalRegistry(ledger)
    (proposal_ref,) = proposals.register(
        [_proposal()],
        cycle_id="cycle-123",
        source_document_sha256=_SOURCE_SHA,
    )
    assert proposal_ref == "cycle-123/seed-study"
    assert proposals.register(
        [_proposal()], cycle_id="cycle-123", source_document_sha256=_SOURCE_SHA
    ) == (proposal_ref,)
    assert proposals.calibration_summary()["registered_count"] == 1

    proposals.review(
        proposal_ref,
        decision="approved",
        reviewer_reference="sha256:" + _REVIEW_SHA,
        reviewer_actor=_REVIEW_ACTOR,
    )
    experiments = ExperimentRegistry(ledger)
    experiments.create(
        ExperimentSpec(
            experiment_id="seed-experiment-1",
            objective="Measure transfer robustness across seeds",
            config_sha256=_CONFIG_SHA,
            seed=7,
            budget_seconds=60,
        )
    )
    experiments.start("seed-experiment-1")
    experiments.finish(
        "seed-experiment-1",
        status="passed",
        evaluator_version="genesis-evaluator-1",
        metrics={"accuracy": 0.98, "variance": 0.01},
        artifact_sha256=_ARTIFACT_SHA,
    )
    proposals.link_experiment(proposal_ref, "seed-experiment-1")
    proposals.record_experiment_outcome(proposal_ref)

    summary = proposals.calibration_summary(minimum_samples=1)
    assert summary["registered_count"] == 1
    assert summary["approved_count"] == 1
    assert summary["linked_count"] == 1
    assert summary["outcome_count"] == 1
    assert summary["calibration_ready"] is True
    review_event = next(
        event
        for event in ledger.events()
        if event["event_type"] == "research.model_proposal.reviewed"
    )
    assert review_event["payload"]["reviewer_actor"] == _REVIEW_ACTOR
    high_bucket = summary["buckets"][2]
    assert high_bucket["sample_count"] == 1
    assert high_bucket["success_rate"] == 1.0
    assert ledger.verify() == []


def test_proposal_registry_requires_approval_and_a_finished_experiment(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "proposal-ledger.sqlite3")
    registry = ProposalRegistry(ledger)
    (proposal_ref,) = registry.register(
        [_proposal("rejected-study")],
        cycle_id="cycle-124",
        source_document_sha256=_SOURCE_SHA,
    )
    with pytest.raises(ValueError, match="approved"):
        registry.link_experiment(proposal_ref, "experiment-1")
    registry.review(
        proposal_ref,
        decision="rejected",
        reviewer_reference="sha256:" + _REVIEW_SHA,
        reviewer_actor=_REVIEW_ACTOR,
    )
    with pytest.raises(ValueError, match="approved"):
        registry.link_experiment(proposal_ref, "experiment-1")


def test_proposal_registry_refuses_unregistered_or_unfinished_experiments(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "proposal-ledger.sqlite3")
    registry = ProposalRegistry(ledger)
    (proposal_ref,) = registry.register(
        [_proposal("approved-study")],
        cycle_id="cycle-125",
        source_document_sha256=_SOURCE_SHA,
    )
    registry.review(
        proposal_ref,
        decision="approved",
        reviewer_reference="sha256:" + _REVIEW_SHA,
        reviewer_actor=_REVIEW_ACTOR,
    )
    with pytest.raises(ValueError, match="already exist"):
        registry.link_experiment(proposal_ref, "missing-experiment")

    experiments = ExperimentRegistry(ledger)
    experiments.create(
        ExperimentSpec(
            experiment_id="unfinished-experiment",
            objective="Unfinished experiment",
            config_sha256=_CONFIG_SHA,
            seed=1,
            budget_seconds=30,
        )
    )
    registry.link_experiment(proposal_ref, "unfinished-experiment")
    with pytest.raises(ValueError, match="finished event"):
        registry.record_experiment_outcome(proposal_ref)


def test_proposal_registry_rejects_invalid_proposal_identity_and_duplicate_ids(tmp_path) -> None:
    registry = ProposalRegistry(EvidenceLedger(tmp_path / "proposal-ledger.sqlite3"))
    with pytest.raises(ValueError, match="unique"):
        registry.register(
            [_proposal("same"), _proposal("same")],
            cycle_id="cycle-126",
            source_document_sha256=_SOURCE_SHA,
        )
    with pytest.raises(ValueError, match="SHA-256"):
        registry.register(
            [_proposal()],
            cycle_id="cycle-126",
            source_document_sha256="not-a-digest",
        )


def test_proposal_registry_rejects_semantically_invalid_registration_events(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "malformed-ledger.sqlite3")
    ledger.append(
        ResearchEvent(
            event_type="research.model_proposal.registered",
            payload={"proposal_ref": "cycle-1/proposal-1"},
        )
    )
    with pytest.raises(ValueError, match="semantic validation"):
        ProposalRegistry(ledger).calibration_summary()


def test_one_experiment_cannot_calibrate_multiple_proposals(tmp_path) -> None:
    ledger = EvidenceLedger(tmp_path / "one-to-one.sqlite3")
    registry = ProposalRegistry(ledger)
    refs = registry.register(
        [_proposal("proposal-one"), _proposal("proposal-two")],
        cycle_id="cycle-127",
        source_document_sha256=_SOURCE_SHA,
    )
    for ref in refs:
        registry.review(
            ref,
            decision="approved",
            reviewer_reference="sha256:" + _REVIEW_SHA,
            reviewer_actor=_REVIEW_ACTOR,
        )
    experiments = ExperimentRegistry(ledger)
    experiments.create(
        ExperimentSpec(
            experiment_id="single-experiment",
            objective="One experiment, one proposal",
            config_sha256=_CONFIG_SHA,
            seed=7,
            budget_seconds=10,
        )
    )
    registry.link_experiment(refs[0], "single-experiment")
    with pytest.raises(ValueError, match="already linked"):
        registry.link_experiment(refs[1], "single-experiment")
