# Aether Genesis — Architecture

**Status:** initial architecture baseline; changes require evidence-backed architecture decisions.

## 1. System boundary

Aether Genesis is standalone. Predecessor repositories are reference implementations and optional future integration sources, not runtime dependencies.

Three trust zones:
1. **Trusted control plane:** orchestration, policy enforcement, experiment records, evaluator interfaces and promotion decisions.
2. **Untrusted research plane:** generated hypotheses, candidate code, tools and experiments. Runs in isolated workspaces with explicit resource budgets.
3. **Evidence plane:** experiment records, evaluator outputs, artifact hashes, lineage and audit events.

No research-plane component may grant itself permissions or write directly to the trusted runtime.

## 2. High-level flow

Observe → Detect capability gap → Generate goals → Form competing hypotheses → Select experiment → Generate candidate → Sandbox execution → Independent evaluation → Compare with parent and baseline → Archive or reject → Consolidate evidence → Schedule next cycle.

Archiving and promotion are separate operations.

## 3. Bounded contexts

| Context | Responsibility | Initial boundary |
|---|---|---|
| Cognitive Runtime | Coordinate reasoning and task execution | No direct source mutation |
| Event & Evidence Contracts | Typed, versioned records | Schema validation |
| Self-Observation | Collect outcomes, failures, costs and uncertainty | Read-only telemetry |
| Capability Assessment | Detect persistent capability gaps | Emits hypotheses, not patches |
| Goal & Hypothesis Engine | Propose measurable objectives | Falsifiable tests required |
| Research Orchestrator | Schedule experiments and budgets | Enforces quotas and cancellation |
| Learning Engine | Acquire and verify reusable skills | Checker-backed acceptance |
| Evolution Engine | Generate candidate variants | Isolated workspaces only |
| Population Archive | Preserve lineages and diverse candidates | Content-addressed artifacts |
| Novelty Search | Explore behaviorally distinct candidates | Cannot bypass quality gates |
| Evaluation Engine | Correctness, generalization and regression tests | Independent of generator |
| Evolution Memory | Learn from prior attempts and lineages | Evidence-linked retrieval |
| Governance | Policy, approval, rollback and audit | Fail closed |
| Integration Adapters | Models, tools, repositories and storage | Least privilege |

## 4. Candidate lifecycle

PROPOSED → GENERATED → SANDBOXED → EVALUATED → ARCHIVED or REJECTED.

ARCHIVED → PROMOTION_REVIEW → CANARY → HUMAN_APPROVED_DEPLOYMENT.

Candidates cannot skip states. Failed, timed-out or incomplete evaluations are never successes.

## 5. Evaluation model

Compare every candidate with its parent, a stable baseline, protected regression suites, held-out tasks and resource budgets.

Metrics: correctness, generalization, transfer, regression, robustness, efficiency, reproducibility and behavioral novelty. Thresholds are task-family-specific and versioned. Aggregate scores must not hide severe regressions.

## 6. Evolution strategy

Support lineage-aware parent selection and quality-diversity exploration. Start with simple deterministic strategies. Add islands, MAP-Elites, novelty metrics, adaptive sampling and meta-evolution only behind interfaces and evaluate them against baselines.

## 7. Memory model

- Episodic: events and experiment trajectories.
- Semantic: evidence-backed claims and relationships.
- Procedural: verified skills and executable procedures.
- Evolutionary: candidate lineages, interventions and outcomes.
- Working: short-lived context for an active cycle.

Every durable claim links to provenance, timestamps, schema version and evidence hashes. Unverified model output is never silently promoted to trusted knowledge.

## 8. Implementation sequence

1. Typed contracts, configuration and deterministic tests.
2. Append-only experiment/evidence ledger and artifact hashing.
3. Baseline evaluator and regression harness.
4. Capability-gap and hypothesis pipeline using offline observations.
5. Sandboxed candidate runner with strict budgets.
6. Population archive and lineage-aware search.
7. Verified skill learning and autonomous curriculum.
8. Meta-learning and meta-evolution experiments.
9. Optional read-only integrations with predecessor repositories.
10. Governed canary promotion after end-to-end rollback drills.

## 9. Evidence implementation baseline

The initial evidence implementation is local and provider-neutral:
- `ResearchEvent` is a versioned JSON event envelope with a canonical SHA-256 digest.
- `EvidenceLedger` appends events to SQLite in serialized transactions, supports optimistic head checks and verifies the record hash chain.
- `ExperimentRegistry` derives lifecycle state from ledger events; it does not maintain a mutable status table.
- `ArtifactStore` keeps byte artifacts under content-derived paths and verifies every read.
- `EvaluationRequest` pins candidate, task-suite and protected-suite versions plus a seed and budget.
- `IndependentEvaluator` is an interface only; evaluator implementations and hidden benchmark suites remain separate from candidate code.

The hash chain detects accidental or partial tampering, but a party able to rewrite the entire database can recompute it. `EvidenceLedger.checkpoint()` and `export_checkpoint()` now create immutable local checkpoint files after verifying the chain. These are not signed or independently anchored; a separately controlled signing/storage service remains required. The ledger does not establish truth; it establishes provenance and integrity.

## 10. Offline research loop implementation

The current offline loop is implemented as separate modules:
- `observation.py`: evidence-backed outcome ingestion and summaries.
- `capability.py`: repeated-sample gap detection with explicit thresholds.
- `goals.py`: measurable goals and competing falsifiable hypotheses.
- `scheduler.py`: deterministic selection under total time and experiment-count budgets.
- `research.py`: orchestration and immutable event recording.
- `benchmark.py` / `fixtures.py`: deterministic fixture evaluation.

This is autonomous research planning and budget allocation. The fixture evaluator accepts trusted in-process test callables and is not a security sandbox. `evolution.py` adds a default-disabled local candidate runner, content-addressed lineage archive, parent selector, novelty scoring, MAP-Elites grid and fail-closed comparison/archiving engine. The local runner uses temporary workspaces, POSIX resource limits and Python audit restrictions, but it is not a security boundary. `sandbox.py` adds a fail-closed rootless Docker adapter requiring Linux, a rootless daemon and an immutable image digest. It requests no network, a read-only root, no host mounts, non-root execution, dropped capabilities, Docker's default seccomp profile, resource limits, a 1 MiB json-file log cap, a host-side RLIMIT_FSIZE output cap, verified container removal and lane-stop on cleanup uncertainty. Evaluation dispatches one protected test case per fresh candidate container (UID 65532), then runs a fixed typed-comparison program in a second fresh evaluator container (UID 65533). The evaluator receives only that case's expected value and candidate result; it receives no candidate source or other suite cases. `holdout.py` creates random per-run differential suites from a frozen parent, stores them as coordinator-only content-addressed artifacts, and records only digest commitments in provenance. `generation.py` validates bounded provider-neutral proposals; `mutations.py` supplies a deterministic, bounded Python integer-literal mutation baseline that emits digest-pinned proposals without editing repository files; `patches.py` validates digest-pinned multi-file proposals against explicit source-path allowlists and immutable protected paths but does not apply them to the trusted checkout; `manifests.py` pins replay inputs; `EvolutionEngine` can automatically feed reports into SelfObservation and has an archive-write kill switch. A benign rootless Docker host/image integration is now verified on ephemeral GitHub-hosted Ubuntu 24.04, with a digest-pinned base, local worker image ID, built-in seccomp, cgroup namespace, effective memory/CPU/PID limits, read-only root and 16 MiB /tmp and /dev/shm tmpfs evidence. The runner has no io.max block-device throttling; candidate writable storage is restricted to memory-backed tmpfs. These controls provide per-case container separation and ephemeral regression holdouts, not a separately operated evaluator service or an independent correctness oracle. Rootless Docker still shares the host kernel. Automated repository policy review and Sigstore-attested CI evidence are implemented; adversarial escape validation and independent human review remain open before wider untrusted evolution. See `docs/PRE_EVOLUTION_PLAN.md` and `docs/AUTONOMOUS_SECURITY_GATES.md` for the automated review, holdout, recovery and signed-evidence design.

## 11. Model-assisted research boundary

`providers/gemini.py` provides an optional direct REST adapter with ten independently configured API-key slots and separate light/strong model cascades. It tries the complete model cascade for one key before rotating to the next, skips the remaining models for a key after authentication failure, caps each request at twenty attempts, and sanitizes provider failures. The key is sent in an HTTP header and is never included in prompts, URLs, logs or artifacts.

The scheduled Gemini workflow is a proposal-only research job. It has read-only repository permissions, no persisted checkout token, and stores validated hypotheses as artifacts. It does not generate or apply source patches, execute model-written code, or have permission to update branches. Model output is untrusted and requires independent evidence and human review before it can influence candidate execution.

## 12. Learning and transfer baseline

`skill_learning.py` provides a small immutable declarative skill representation with six allowlisted operations: identity, increment, constant addition, lowercase, reverse and numeric sorting. The interpreter accepts no source text, imports or dynamic evaluation. `DeterministicSkillChecker` evaluates skills only against public `TaskSuite` fixtures and uses type-sensitive JSON comparison. Accepted and rejected results, counterexamples and suite/checker digests are appended to the evidence ledger.

`SkillLearningEngine.refine()` implements bounded counterexample-guided refinement through a trusted strategy interface; the included constant-offset strategy derives a numeric parameter only when observed counterexamples agree. `CurriculumPlanner` prioritizes public task families by observed accuracy or lack of evidence. Cross-task transfer requires a skill already verified against its source suite, measures a distinct target suite, then rechecks the source suite to report retention. This is a deterministic research baseline, not general skill synthesis, proof of semantic correctness or a security sandbox. Protected suites and arbitrary model-generated skill code are not accepted.

## 13. Meta-learning and strategy experiments

`meta_learning.py` records strategy outcomes with task family, suite version, seed, evaluator version, score and measured cost. Incomplete outcomes are retained for experience retrieval and cost accounting but excluded from score summaries. The retriever filters the append-only evidence ledger and fails closed if its hash chain is invalid.

`AdaptiveBudgetAllocator` uses a cost-normalized upper-confidence heuristic, gives each feasible strategy an initial sample, then allocates remaining slots under total time and count budgets. `MetaLearningEngine.propose_strategy_variants()` proposes bounded exploration-weight changes without modifying trusted strategy source. Matched ablations require the same task family, suite version, evaluator version and seed set. These are reproducible strategy-parameter experiments, not self-rewriting meta-evolution or a claim of statistical significance.

## 14. Governed predecessor integrations

`integrations/github_readonly.py` permits unauthenticated read-only access to three exact predecessor repository names. Every request pins a full commit SHA, validates a normalized text-file path, enforces a response-size and timeout bound, verifies the Git blob SHA and computes a SHA-256 digest. It exposes no write operation and accepts no token.

`ComponentImportManifest` binds source repository, commit, path, SHA-256, target namespace and explicit review reference. `ComponentImportStager` requires approved review status, fetches the pinned source, verifies its digest and stores the bytes in the content-addressed artifact store. It records provenance in the evidence ledger and verifies artifact read-back. It does not copy source into the trusted checkout, alter a predecessor repository or make the staged component executable.

## 15. Durable experiment queue

`experiment_queue.py` implements a queue as events in the existing append-only evidence ledger; it creates no parallel mutable state database. Enqueue is idempotent by task ID and payload digest. Claims use optimistic ledger-head checks, bounded leases and hashed lease tokens. Workers can renew live leases, complete tasks or report retryable/permanent failure. Expired leases are recovered on claim or explicitly; attempts are bounded and exhausted tasks enter a dead-letter state. Task payloads and results have strict JSON size limits.

The queue is at-least-once, not exactly-once. A worker may continue running after its lease expires, although a stale worker cannot acknowledge the task after another lease is issued. Queue consumers must therefore be idempotent and must not perform irreversible external side effects without their own idempotency/fencing mechanism. `EvolutionEngine.trial_batch_queued` now uses digest-backed artifact references, deterministic task IDs, scoped claims and ledger-backed recovery after a crash between trial comparison and queue acknowledgement. The caller must re-submit the same batch specification and protected suite after a restart; host power-loss and disk-full drills remain open.

## 16. Initial non-goals

Unrestricted self-modification; autonomous changes to production repositories; self-granted credentials or permissions; treating self-reported confidence as evidence; dependence on one model vendor, agent framework or database.
