# Aether Genesis

**Autonomous Cognitive Evolution System**

Aether Genesis is a standalone research and engineering project for building an agent that can observe its capabilities, identify limitations, formulate research goals, learn verifiable skills, evolve alternative agent designs, and retain only changes supported by independent evidence.

## Predecessor projects

- [Aether_Reverse](https://github.com/ecooorg/Aether_Reverse) — cognitive architecture, memory, knowledge representation, critique and instrumentation.
- [Evolution_Lab](https://github.com/ecooorg/Evolution_Lab) — controlled experimentation, regression infrastructure and change governance.
- [Cognitive_Lab](https://github.com/ecooorg/Cognitive_Lab) — verifiable skill learning, CEGIS, world models and evidence ledgers.

These repositories remain independent. Aether Genesis does not require them at runtime.

AI assistant operating rules: [AGENTS.md](AGENTS.md).\n\n## Foundational principles

1. Evidence before adoption: generated changes are proposals, never trusted facts.
2. Independent evaluation: candidate generation and acceptance are separate responsibilities.
3. Open-ended exploration: preserve diverse candidate lineages, not only the current top scorer.
4. Capability retention: candidates must demonstrate non-regression on protected capabilities.
5. Reproducibility: record code revision, configuration, provider identity, budgets and artifacts.
6. Reversible change: no candidate can modify the trusted runtime directly.
7. Human-governed promotion: production deployment remains explicitly gated.
8. Provider independence: models, tools, storage and evaluators are replaceable through interfaces.

## Initial status

The evidence, evaluation, offline research-planning and candidate-evolution foundations are implemented, including content-addressed lineage, deterministic mutation, bounded batches, parent-bound comparison, typed result checks, persisted lane stops and local checkpoint-prefix verification. The first development-stage experiment is limited to deterministic integer-literal mutations of a frozen, reviewed pure-function parent against public fixtures. The local runner is not a security sandbox, and the rootless Docker adapter has not been validated on a real runtime. Arbitrary model-generated code, protected holdouts, separately deployed evaluation and production self-modification remain deferred until the later hardening stage.

- [Architecture](docs/ARCHITECTURE.md)
- [Roadmap](docs/ROADMAP.md)
- [Safety and governance](docs/SAFETY_AND_GOVERNANCE.md)
- [Predecessor reuse map](docs/REUSE_MAP.md)
- [Evidence and evaluation foundation](docs/EVIDENCE_AND_EVALUATION.md)
- [Experiment registry](src/aether_genesis/experiments.py)
- [Offline research loop](docs/OFFLINE_RESEARCH_LOOP.md)
- [Detailed plan and gates before first evolution run](docs/PRE_EVOLUTION_PLAN.md)
- [Condensed English archive of the original project brief](archive/Aether_Genesis.md)
- [Candidate evolution engine](src/aether_genesis/evolution.py)
- [Rootless Docker worker adapter](src/aether_genesis/sandbox.py)
- [Worker image build recipe](sandbox/Dockerfile)
- [Worker image provisioning guide](sandbox/README.md)
- [Candidate generation contract](src/aether_genesis/generation.py)\n- [Deterministic mutation baseline](src/aether_genesis/mutations.py)\n- [Stage A multi-suite development evolution runner](scripts/run_development_evolution.py)\n- [Scheduled Stage A multi-suite cloud workflow](.github/workflows/development-evolution.yml)\n- [Candidate patch validation contract](src/aether_genesis/patches.py)
- [Replay manifest contract](src/aether_genesis/manifests.py)
- [Automatic semantic versioning](.github/workflows/version-cycle.yml)
- [Project profile, locale and versioning rules](docs/PROJECT_PROFILE.md)
- [Release and version cycle process](docs/RELEASE_PROCESS.md)
- [Threat model and security boundaries](docs/THREAT_MODEL.md)
- [Architecture decision 0001](docs/decisions/0001-project-foundation.md)
- [Architecture decision 0002: rootless worker](docs/decisions/0002-rootless-worker.md)

## Planned core

Cognitive runtime; event and evidence contracts; self-observation; capability-gap detection; goal and hypothesis generation; research orchestration; verifiable learning; evolution engine; population archive; novelty search; independent evaluation; evolution experience memory; sandboxing and governed promotion.

## Development

The initial implementation targets Python 3.12+ with a small dependency footprint. Core contracts remain framework- and model-provider-agnostic.

    python -m pip install -e ".[dev]"
    pytest

No API keys or external services are required for the initial foundation and offline tests.
