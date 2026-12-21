"""Record independent AI review decisions and link proposals to finished experiments."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from aether_genesis.evidence import EvidenceLedger
from aether_genesis.proposal_registry import ProposalRegistry


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ledger", type=Path, required=True)
    commands = parser.add_subparsers(dest="command", required=True)

    review = commands.add_parser(
        "review", help="Record an independent AI model approval or rejection"
    )
    review.add_argument("--proposal-ref", required=True)
    review.add_argument("--decision", choices=("approved", "rejected"), required=True)
    review.add_argument("--reviewer-reference", required=True)
    review.add_argument("--reviewer-actor", default=None)

    link = commands.add_parser("link", help="Link an approved proposal to a proposed experiment")
    link.add_argument("--proposal-ref", required=True)
    link.add_argument("--experiment-id", required=True)

    outcome = commands.add_parser("record-outcome", help="Record a linked finished experiment")
    outcome.add_argument("--proposal-ref", required=True)

    commands.add_parser("summary", help="Show outcome-calibration summary")
    args = parser.parse_args()

    registry = ProposalRegistry(EvidenceLedger(args.ledger))
    if args.command == "review":
        result = registry.review(
            args.proposal_ref,
            decision=args.decision,
            reviewer_reference=args.reviewer_reference,
            reviewer_actor=args.reviewer_actor,
        )
    elif args.command == "link":
        result = registry.link_experiment(args.proposal_ref, args.experiment_id)
    elif args.command == "record-outcome":
        result = registry.record_experiment_outcome(args.proposal_ref)
    else:
        result = registry.calibration_summary()
    print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
