# Evidence and Evaluation Foundation

The evaluator and evidence ledger below remain authoritative for the candidate-evaluation behavior they implement. They do not by themselves establish that Genesis has improved its general reasoning or research capability. Agent-level capability comparisons are a separate target defined in [CAPABILITY_EVALUATION.md](CAPABILITY_EVALUATION.md), with their own pinned suites, configuration and baseline. An LLM critique does not replace this evaluator contract.


## Evidence ledger

EvidenceLedger is a local SQLite append-only event store. Each row contains canonical event JSON, its content digest, the preceding record hash and a hash over the chain envelope. Writers use an immediate transaction; duplicate event IDs are rejected. Database triggers reject ordinary updates and deletes. SQLite `user_version` tracks the storage schema: legacy version 0 databases migrate to version 1 without dropping events, while a database from a newer unsupported version is rejected before schema mutation. Reopening the ledger after a coordinator restart preserves the event chain and permits append continuation. `verify()` recomputes event and chain hashes and reports corruption rather than attempting repair.

A valid chain proves that stored records are internally consistent. It does not prove that a claim is true, that an evaluator is unbiased, or that an attacker with full database control could not rewrite the entire database. `EvidenceLedger.checkpoint()` and `export_checkpoint()` produce a tamper-checked local checkpoint and refuse to overwrite an earlier file. `verify_against_checkpoint()` checks that the live ledger still contains the exact saved prefix and detects truncation or prefix substitution. This is a local development anchor only: it is not signed and cannot protect against an attacker who can replace both the ledger and checkpoint.

## Experiment registry

ExperimentRegistry derives proposed, running and terminal experiment states from immutable ledger events. It never mutates a separate status row. Lifecycle transitions use an optimistic ledger-head check: if another writer appends between observation and transition, the stale transition is rejected and must be retried from a fresh snapshot.

A passed experiment requires an evaluator version. Metrics must be finite numbers, and incomplete outcomes remain distinct terminal states.

## Artifact store

ArtifactStore stores immutable byte sequences under SHA-256-derived paths. Identical bytes deduplicate naturally. Reads re-hash content and fail closed on corruption. `restore()` verifies the digest before atomically restoring bytes into a trusted recovery workspace and refuses to overwrite an existing target unless explicitly requested. Store references and metadata in evidence events; do not embed large artifacts in the ledger.

## Independent evaluation contracts

EvaluationRequest pins a candidate digest, task-set identity and version, seed, protected-suite version and time budget. IndependentEvaluator is a provider-neutral protocol. The report records evaluator identity/version and distinguishes passed (complete with no case failures), completed (all cases ran, but one or more cases failed), failed (runner/evaluator execution failure), timed-out and inconclusive outcomes. Completed reports require an accuracy metric and retain per-case failure identifiers so candidate comparisons can permit measurable improvement while rejecting newly introduced regressions. The trusted comparator binds the baseline report to the selected parent and the candidate report to the exact submitted request. Accuracy must be finite and normalized to [0, 1], and JSON outputs are compared type-sensitively.

The protocol is only a boundary: evaluator implementations and hidden task suites must remain outside candidate write access. A self-reported score or report without a trusted evaluator implementation is not sufficient for promotion.

## Trust model

- Evidence records are append-only through the supported API.
- Artifact identity is content-addressed and verified on read.
- Evaluation requests are reproducible by explicit version and seed.
- `RunManifest` binds source revision, configuration, worker image/policy, evaluator, evaluation-policy identity/version, task-suite versions, parent/candidate digests, seeds and budgets. The manifest itself has a schema version.
- `EvaluationPolicy` can impose versioned hard floors on normalized capability metrics and statistical promotion requirements: a minimum repeated-sample count and an optional minimum lower bound of the reported 95% interval. Missing metrics, insufficient samples and lower bounds below policy reject promotion.
- The candidate runtime is seeded from `EvaluationRequest.seed`. `aggregate_repeated_evaluations()` validates paired candidate/suite/evaluator identities and unique seeds, then reports mean accuracy, sample standard deviation and an approximate 95% normal confidence interval. It does not schedule repeated runs automatically.
- Candidate generation proposals are bounded, parent-pinned and content-digest validated.
- Incomplete or failed evaluations never become passing evidence.
- The local candidate runner is disabled by default and is not a security sandbox. Its opt-in mode is restricted to deterministic mutations of a frozen, reviewed pure-function parent in a disposable environment without secrets. Arbitrary model-generated code remains blocked pending Stage B isolation and evaluation controls.
- Network access, repository writes and deployment remain disabled.
