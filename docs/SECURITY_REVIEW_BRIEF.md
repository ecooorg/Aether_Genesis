# Independent Stage B Security Review Brief

**Status:** Prepared for review. This document is not a security audit, certification, or Stage B approval.

## Purpose

Request an independent human review of Aether Genesis before enabling any Stage B workflow that executes arbitrary or model-generated candidate code. The reviewer should be independent of the implementation author and have practical experience with container/runtime security, Python execution boundaries, and CI/CD supply-chain risk.

The review target is the exact main commit supplied by the repository owner at review time. Review the code, workflow definitions, threat model, and retained CI artifacts together; do not rely on this brief as proof that a control works.

## Scope

At minimum, inspect:

- src/aether_genesis/evolution.py, sandbox.py, evaluation.py, benchmark.py, experiment_queue.py, artifacts.py, evidence.py, patches.py, and model-provider adapters.
- scripts/probe_rootless_runtime.py, scripts/validate_gemini_candidate.py, scripts/manage_research_proposals.py, all files under sandbox/, and tests for the worker, evaluator, queue, evidence ledger, and proposal registry.
- .github/workflows/**, AGENTS.md, VERSION_CYCLE, and release/version scripts.
- docs/THREAT_MODEL.md, docs/SAFETY_AND_GOVERNANCE.md, docs/PRE_EVOLUTION_PLAN.md, and ADR 0002.
- Historical AI-assisted review: archive/Aether_Genesis_Security_Audit_2026-12-13.md. Treat it as a preliminary input, not independent human sign-off.

## Controls now implemented (verify independently)

1. Rootless Docker worker with digest-pinned image, no network, read-only root, non-root UID/GID, dropped capabilities, no-new-privileges, private IPC/cgroup namespaces, and bounded PID/memory/CPU limits.
2. Container-side runtime probe for cgroup v2 limits, read-only root, and bounded 16 MiB /tmp and /dev/shm tmpfs mounts.
3. One protected test case per fresh candidate container (UID 65532). Expected outputs and remaining suite cases are not sent to that worker.
4. A second fresh evaluator container (UID 65533) runs only a fixed typed-comparison program and receives no candidate source or other suite cases.
5. Ephemeral differential holdouts can be generated from a frozen parent and stored in coordinator-only content-addressed artifacts.
6. Protected-suite case identifiers/failure details are redacted from research-observation feedback.
7. Event-sourced experiment queue with scoped leases, bounded retries, deterministic task identities, and crash-after-evaluation-before-ack recovery using ledger comparison records.
8. Worker cleanup checks container absence with docker inspect; uncertainty raises a dedicated error and stops the evolution lane.
9. Automated repository security policy review is enforced by CI; its report explicitly states it is not a human review.
10. GitHub artifact attestations sign CI security, rootless runtime and Stage A experiment ledger/artifact evidence using OIDC/Sigstore; verification is constrained to the repository workflow identity. The Stage A manifest reopens and validates every run ledger, both checkpoints and every archived candidate artifact before signing.\n11. Gemini proposal artifacts are registered in an event-sourced review/outcome ledger; a separate manual workflow records human decisions, and outcomes can only be linked to finished experiment events in that ledger.\n12. Gemini candidate artifacts remain inert; a separate manual validator rechecks candidate and parent digests plus AST policy without importing or executing candidate code. Its static pass is not a human approval or sandbox certification.

## Mandatory review questions

### Runtime and isolation
- Can candidate code reach the Docker socket, host filesystem, host processes, network, cloud metadata, credentials, or coordinator state?
- Are the cgroup limits effective on the actual rootless daemon, not merely requested in CLI arguments?
- Are all writable candidate filesystems memory-backed and bounded? Can any path reach a persistent block-backed mount?
- Can a candidate escape through Python introspection, audit hooks, /proc, /sys, /dev, symlinks, file descriptors, or kernel interfaces?
- Does timeout, CLI death, daemon loss, or cleanup failure leave an orphaned worker?

### Evaluator and holdout
- Is the evaluator sufficiently separated from the candidate and generator?
- Can a candidate infer expected outputs or other held-out inputs through the harness, result channel, logs, error strings, or repeated queries?
- Are per-case results, task identifiers, and protected-suite details prevented from flowing back into model/generator context?
- Is there a real protected holdout whose contents are unavailable to candidate code and proposal-generation workflows?

### Recovery and evidence
- Are queue transitions safe under concurrent workers, stale leases, duplicate enqueue, and coordinator restart?
- Is every crash point idempotent, including between comparison, archive registration, observation ingestion, and queue acknowledgement?
- Are disk-full, host reboot, process kill, daemon restart, and corrupted checkpoint scenarios tested?
- Can the evidence ledger be truncated, replayed, replaced, or rolled back without detection?

### Governance and supply chain
- Are workflow permissions least-privilege and credentials unavailable to candidate code?
- Are third-party Actions pinned to immutable commits and release workflows bound to the triggering SHA?
- Is direct-main development compatible with the owner's governance requirements without allowing an autonomous agent to authorize its own security-gate changes?
- Are the owner authorization and the exact worker image/evidence manifest cryptographically bound before Stage B?

## Known residual risks and explicit limitations

- Candidate and evaluator run in separate rootless containers with distinct non-root UIDs, but share the same Docker daemon, host kernel and pinned image; there is no separately operated evaluator service.
- Ephemeral differential holdouts are generated from the frozen parent and stored in the coordinator artifact store. There is no durable external secret benchmark corpus; differential holdouts are regression oracles, not independent correctness oracles. One-case dispatch and feedback redaction reduce exposure but do not constitute full evaluator/holdout separation.
- Rootless Docker shares the host kernel. No adversarial container-escape suite or disposable micro-VM boundary has been independently validated.
- The hosted runner does not expose cgroup v2 io.max. The current mitigation is a read-only root plus bounded tmpfs-only general-purpose writable storage; this is not I/O throughput throttling.
- Actual coordinator process-death recovery, SQLite FULL synchronous commits, artifact directory fsync and SQLite disk-full fault injection are covered by tests. Physical host power-loss, daemon-restart and clean-machine recovery drills remain outstanding.
- GitHub Sigstore attestations bind CI evidence artifacts to the repository workflow and source commit; they attest provenance, not security correctness. The repository owner's standing instruction requires direct work on main; branch protection and independent approval enforcement are not established by this review brief.
- Historical AI-assisted review is not a substitute for an independent human review.

## Required reviewer deliverable

The reviewer should provide a signed report containing:

1. Reviewer identity, organization/affiliation, relevant experience, and independence statement.
2. Exact commit SHA, worker image digest, CI run IDs, and artifacts examined.
3. Review methodology and adversarial tests executed.
4. Findings with severity, exploit preconditions, impact, reproducibility, and remediation.
5. Explicit residual-risk acceptance items.
6. A clear NO-GO or GO for a narrowly defined Stage B scope recommendation.

## Acceptance gate

Stage B remains NO-GO until:

- no unresolved Critical or High findings remain;
- all Medium findings are fixed or explicitly accepted by the repository owner with documented compensating controls;
- runtime, recovery, and evaluator-separation evidence is tied to the exact reviewed commit and image digest;
- the independent human reviewer issues a written recommendation; and
- the repository owner separately authorizes the exact Stage B scope.

This brief itself grants no execution permission and must not be interpreted as owner approval.
