# Predecessor Reuse Map

This document records what was inspected and what should be reused, adapted or deliberately not copied. The predecessor repositories remain read-only sources; Aether Genesis owns its contracts and runtime.

## Aether_Reverse

Reference: https://github.com/ecooorg/Aether_Reverse

| Source capability | Genesis destination | Decision |
|---|---|---|
| Codelets, Global Workspace and cognitive cycle | Cognitive Runtime / attention scheduler | Re-design behind small interfaces; preserve competition between signals rather than hard-code one reasoning path. |
| SQLite episodic memory and reflections | Episodic memory adapter | Reuse schema ideas selectively; keep research evidence in the separate append-only ledger. |
| Knowledge hypergraph and spreading activation | Semantic memory | Adapt graph model and contradiction surfacing; every promoted fact must point to evidence. |
| Critic and launch gates | Governance / evaluation policy | Preserve independent risk review; critic output is a warning or decision input, not a substitute for executable tests. |
| Prediction ledger and motivation signals | Self-observation / goal prioritization | Reuse only signals with measurable calibration and explicit provenance. |
| Source evolution pipeline | Governed promotion adapter | Do not enable or copy as a production writer until exact-SHA CI, sandbox and remote rollback drills pass. |

## Evolution_Lab

Reference: https://github.com/ecooorg/Evolution_Lab

| Source capability | Genesis destination | Decision |
|---|---|---|
| Candidate archive and MAP-Elites niches | Population Archive / Quality-Diversity | Port the concept and data model; keep candidates content-addressed and lineage-linked. |
| Parent selection and inspiration candidates | Evolution Engine | Adapt deterministic parent policies first; benchmark against random and greedy controls. |
| Proposer strategy genome and Thompson sampling | Meta-Evolution | Defer until a stable baseline exists and sufficient repeated trials support a comparison. |
| Ledger reconciliation and idempotent workflow patterns | Experiment Registry / Evidence ingestion | Reuse reliability patterns, not GitHub Actions as the runtime scheduler. |
| Regression and repeated-failure stop rules | Evaluation / Research Orchestrator | Preserve hard stop conditions and record inconclusive outcomes distinctly. |

## Cognitive_Lab

Reference: https://github.com/ecooorg/Cognitive_Lab

| Source capability | Genesis destination | Decision |
|---|---|---|
| Typed bounded DSL and program synthesizer | Learning Engine | Adapt as the first safe skill representation; do not execute arbitrary generated Python. |
| CEGIS and counterexample shrinking | Learning Engine | Reuse the learning protocol with checker/oracle-backed tasks. |
| Holdout acceptance and independent skill re-verification | Evaluation Engine | Preserve as a hard gate; the candidate producer cannot weaken the policy. |
| World Model and prediction-error recording | Self-observation / semantic memory | Adapt the evidence-linked model and measure calibration before using it for planning. |
| Hash-chained Ledger | Evidence plane | Use as a design reference; Genesis currently implements its own SQLite event chain and content-addressed artifact store. |

## Known limitations to avoid inheriting

- Cognitive_Lab's planner comparisons show that a more elaborate utility planner did not outperform its fixed-rule baseline on the documented task set. Genesis should require paired, held-out comparisons before adopting planner complexity.
- Cognitive_Lab's snapshot restoration implementation has had incomplete digest checks for skill and World Model state. Genesis must not treat snapshot presence as proof of integrity; every restored artifact must be digest-verified.
- Aether_Reverse's source evolution remains disabled by default and its documentation records missing end-to-end candidate and rollback acceptance evidence. Genesis must keep production mutation out of scope until that evidence exists.
- Evolution_Lab's unattended GitHub workflow design is useful operationally, but Genesis should keep its core orchestrator independent of GitHub Actions and external CI availability.

## Integration rule

No source component is copied merely because it exists in a predecessor. Before import, record:
1. the exact source path and commit SHA;
2. license and dependency compatibility;
3. the destination contract and trust boundary;
4. behavior-preserving tests or a documented redesign;
5. benchmark evidence against a simpler baseline.

The first integration milestone should be read-only export/import adapters. No predecessor repository is a runtime dependency and no Genesis experiment may write to those repositories.
