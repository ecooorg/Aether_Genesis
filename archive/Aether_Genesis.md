# Aether Genesis — Archived Project Brief

**Archive status:** Condensed English translation of the original project brief.
Repeated conversational wording has been consolidated; distinct architectural
recommendations and operating decisions are retained.

## 1. Core objective

Build a standalone cognitive system that observes its capabilities, detects
limitations, formulates research goals, generates and tests alternative methods,
acquires verifiable skills, improves its learning process and accumulates evidence
across successive evolutionary cycles.

Autonomy should increase while permission to change a working system remains
constrained by independent evidence and verification. The system must detect when
a change degrades existing capabilities, preserve previous strengths and support
recovery.

The three predecessor projects remain independent technology sources:
- **Aether_Reverse:** cognitive architecture, memory, knowledge representation,
  Codelets, Critic, MCP, monitoring and infrastructure.
- **Evolution_Lab:** experimentation, CI, hypothesis testing, change governance and
  research workflows.
- **Cognitive_Lab:** ACE, skill learning, CEGIS, World Model, verification, Ledger
  and experience accumulation.

A fourth repository, Aether Genesis, is preferable to merging the three codebases.
Each predecessor must remain independently usable.

## 2. Recommended capabilities

### 2.1 Evolution Cycle Orchestrator

Coordinate observations, limitation detection, research hypotheses, candidate
generation, isolated testing, comparison, evidence-backed acceptance and transfer
of experience into the next cycle. Use adapters and explicit contracts; do not
change predecessor internals merely to connect them. Disabling the coordinator
must not disrupt predecessor operation.

### 2.2 Verified memory and snapshot integrity

Strengthen Cognitive_Lab memory recovery and compaction:
- verify the SHA-256 digest of every restored skill;
- verify the world-model digest;
- compare snapshot metadata with actual Ledger state;
- run full integrity checks before compaction;
- handle damaged or incomplete snapshots with diagnostic errors.

Begin in diagnostic mode on existing data. Preserve successful record formats and
do not block valid legacy state without evidence.

### 2.3 Shared evidence exchange protocol

Define common event types for observations, failures, limitations, hypotheses,
experiments, candidates, verifications, acceptance/rejection and verified
knowledge. Each event should carry identifiers, timestamps, system version, source
commit SHA and evidence references.

Keep existing SQLite stores, ledgers, memory systems and knowledge graphs in their
own repositories. This is an exchange layer, not a forced database merger.

### 2.4 Self-observation and capability-gap detection

Detect recurring failures, unsolved tasks, excessive time or token costs, inaccurate
predictions, planning errors, missing skills and gaps between expected and observed
outcomes. Produce a ranked list of limitations.

The detector is diagnostic: it emits evidence-backed events and hypotheses but
does not directly modify production. Existing Critic, motivation scoring and
prediction-ledger components may provide signals through read-only adapters.

### 2.5 Competing research hypotheses

For each limitation, generate competing interventions such as improving planning,
changing information representation, creating or combining skills, changing search
strategy or strengthening result verification.

Each hypothesis must state expected effect, cost, risks and a falsification test.
Hypotheses are proposals for isolated experiments, not production changes.

### 2.6 Population Archive and lineage

Preserve a population of promising alternatives rather than only the current
highest-scoring version. Each candidate should retain its parent, changes,
originating hypothesis, evaluation results, strengths, weaknesses, cost, verified
capabilities and lineage.

Select parents using both quality and diversity. The candidate archive is separate
from production; no candidate is promoted without independent gates.

### 2.7 Evolution of learning strategies

Make the learning process itself an experimental object. Compare search strategies,
program-generation methods, hypothesis-generation methods, experiment schedulers,
candidate evaluators and methods for extracting knowledge from failures.

Keep the existing ACE Learning Protocol as the baseline. New learning strategies
run as alternatives and never replace the baseline automatically.

### 2.8 Autonomous curriculum

Choose future tasks using acquired skills, detected limitations, failed attempts,
knowledge gaps and transfer potential. Tasks should sit near the capability
frontier: challenging enough to teach something new but tractable enough to explore.

Curriculum generation only proposes tasks. Checkers, oracles, CEGIS and holdout
evaluation determine whether a task has actually been solved.

### 2.9 Independent evaluation

Candidate generation, evaluation, success declaration and production acceptance
must not be controlled by the same component.

Evaluate correctness on unseen tasks, skill transfer, regression and capability
retention, time and compute cost, behavioral novelty, robustness and reproducibility.
Use protected hidden tests to reduce benchmark overfitting. Evaluators provide
independent judgments and never directly mutate the working system.

### 2.10 Novelty Search and Quality-Diversity

Do not optimize only for aggregate score. Measure behavioral distance, new
capabilities, newly solvable task families and useful skill combinations.

Use Quality-Diversity and MAP-Elites to preserve strong candidates from different
regions of behavior space. Diversity influences exploration and archival selection;
it never bypasses quality gates.

### 2.11 Meta-Evolution

Eventually experiment with the hypothesis selector, parent selector, candidate
generator, compute-budget allocator, experiment-value estimator and evolutionary
search procedure itself.

Meta-Evolution runs in a separate research environment. Changes to the evolution
mechanism are evaluated against the existing mechanism and never replace it
automatically. This is a later recursive-self-improvement direction, not an initial
implementation requirement.

### 2.12 Governed promotion

Do not enable unrestricted production self-modification. A candidate must pass
laboratory evaluation, pin the exact commit SHA, pass CI and regression tests,
demonstrate rollback, enter a separate canary environment and be observed before
an explicit promotion decision. Allowlist, sandbox, diff limits, CI and rollback
controls remain mandatory.

## 3. Research directions

The brief highlighted four research themes:

- **AlphaEvolve:** multiple generators propose alternatives and objective
  evaluators return results to an evolutionary archive. Use independent generation
  strategies rather than relying on one model or reasoning style.
- **Darwin Gödel Machine:** preserve diverse agent variants and evolve from
  promising lineages, not only from the current best candidate.
- **SelfSearch:** use previous self-modification attempts—hypotheses, changes,
  actions and outcomes—to improve later attempts. Evolution Experience Memory
  should record why hypotheses were selected, which alternatives were considered,
  why changes succeeded or failed, compatibility observations and effective search
  strategies.
- **Meta-evolution:** treat the agent as a system of models, tools, memory, training
  data, execution and improvement mechanisms. Experiment with these components
  separately under independent evaluation.

## 4. Suggested implementation sequence

| Stage | Focus | Intended result |
|---|---|---|
| I. Reliability | Memory integrity, event exchange, independent evaluation | Trustworthy evidence and state |
| II. Autonomous research | Detect limitations and formulate tasks | Evidence-driven research proposals |
| III. Evolution | Generate and compare candidate generations | Controlled candidate search |
| IV. Integration | Governed canary and rollback | Verified improvements can reach Aether |

The system should be considered genuinely evolutionary only after it can detect
limitations without a pre-specified human problem, create competing hypotheses,
run experiments, interpret failures, acquire and transfer skills, improve its
learning strategy, preserve lineage, restore earlier versions and demonstrate
sustained improvement over multiple cycles without capability regression.

## 5. Standalone architecture and technology reuse

Do not mechanically merge predecessor repositories. Build a new architecture with
its own cognitive runtime, memory, self-observation, goal formation, research,
learning, candidate evolution, population archive, novelty search, evaluation,
evolution experience memory, governance and integration adapters.

Use three reuse modes:
1. **Direct port** for isolated, verified components whose behavior can be preserved.
2. **Adaptation** for useful components that need new interfaces or contracts.
3. **Re-design** for experimental mechanisms or components with architectural
   limitations.

Reuse the strongest ACE ideas—CEGIS, verified skills, World Model, Ledger and
learning protocol—inside a new Learning Engine rather than importing ACE as a
closed subsystem. Preserve Aether's strongest cognitive mechanisms while avoiding
inherited technical debt.

## 6. Naming and independence decision

The selected name is **Aether Genesis**. It preserves continuity with Aether_Reverse
while identifying a new system that can evolve independently and is not limited to
code generation or one learning method.

Aether Genesis must own its core, memory, protocols, tests, experimental environment,
evolution mechanisms, evaluation system and documentation. Predecessor repositories
remain independent technology sources and may later be connected through adapters.

## 7. Initial repository setup and operating constraints

The initial foundation included architecture and roadmap documents, safety
guidance, predecessor reuse mapping, Python package configuration, event contracts,
safe defaults, automated tests and GitHub Actions for Ruff, mypy and pytest.

Initial operating rules:
- no API keys or external services are required for offline development;
- do not add cloud, database or model-provider secrets prematurely;
- keep the architecture provider-neutral, with replaceable model adapters;
- use least-privilege GitHub Actions permissions;
- protect the main branch and require CI before accepting candidate changes;
- connect predecessor technologies only after the new interfaces exist.

The original proposal suggested starting with a primary model provider while keeping
Anthropic and local models available through the same provider-neutral interface.
No provider integration should be required for the foundational offline research
and evaluation loop.
