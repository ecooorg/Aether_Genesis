# Aether Genesis

**Autonomous Cognitive Evolution System**

Aether Genesis is a standalone research and engineering project for building an agent that can observe its capabilities, identify limitations, formulate research goals, learn verifiable skills, evolve alternative agent designs, and retain only changes supported by independent evidence.

## Predecessor projects

- [Aether_Reverse](https://github.com/ecooorg/Aether_Reverse) — cognitive architecture, memory, knowledge representation, critique and instrumentation.
- [Evolution_Lab](https://github.com/ecooorg/Evolution_Lab) — controlled experimentation, regression infrastructure and change governance.
- [Cognitive_Lab](https://github.com/ecooorg/Cognitive_Lab) — verifiable skill learning, CEGIS, world models and evidence ledgers.

These repositories remain independent. Aether Genesis does not require them at runtime.

AI assistant operating rules: [AGENTS.md](AGENTS.md).

## Foundational principles

1. Evidence before adoption: generated changes are proposals, never trusted facts.
2. Independent evaluation: candidate generation and acceptance are separate responsibilities.
3. Open-ended exploration: preserve diverse candidate lineages, not only the current top scorer.
4. Capability retention: candidates must demonstrate non-regression on protected capabilities.
5. Reproducibility: record code revision, configuration, provider identity, budgets and artifacts.
6. Reversible change: no candidate can modify the trusted runtime directly.
7. Independent AI-governed promotion: production deployment remains gated by machine-verifiable evidence and a deterministic policy gate.
8. Provider independence: models, tools, storage and evaluators are replaceable through interfaces.

## Initial status

The evidence, evaluation, offline research-planning and candidate-evolution foundations are implemented, including content-addressed lineage, deterministic mutation, bounded batches, parent-bound comparison, typed result checks, persisted lane stops and local checkpoint-prefix verification. The first development-stage experiment is limited to deterministic integer-literal mutations of a frozen, reviewed pure-function parent against public fixtures. The local runner is not a security sandbox. The rootless Docker adapter has a dedicated cloud-integration workflow and runtime probes, but these benign checks are not adversarial escape evidence or independent security certification.

An optional Gemini research-proposal adapter now supports ten API-key slots and independent light/strong model cascades, with bounded JSON repair and sanitized failover. A scheduled workflow requests bounded falsifiable research hypotheses and retains validated JSON artifacts. Stage A now runs five task profiles across five deterministic fixture seeds (50 candidate trials). Gemini's proposal-only research workflow does not apply source patches or promote candidates. A separate inert code-proposal interface now supports bounded, hash-pinned model-generated candidates; it never executes or applies them. Stage B remains gated on verified isolation, evaluator separation, protected tests and independent AI review.

- [Latest implementation status and security remediation](docs/IMPLEMENTATION_STATUS_2026-12-13.md)
- [Independent AI security re-audit brief](docs/SECURITY_REVIEW_BRIEF.md)
- [Independent AI security audit task](docs/INDEPENDENT_AI_SECURITY_AUDIT_TASK.md)
- [Automated independent AI security auditor](scripts/run_independent_ai_security_audit.py)
- [Deterministic Stage B launch gate](scripts/evaluate_stage_b_gate.py)
- [Stage B automated gate requirements](docs/STAGE_B_AUTOMATED_GATE.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Roadmap](docs/ROADMAP.md)
- [Safety and governance](docs/SAFETY_AND_GOVERNANCE.md)
- [Predecessor reuse map](docs/REUSE_MAP.md)
- [Evidence and evaluation foundation](docs/EVIDENCE_AND_EVALUATION.md)
- [Research controls: readiness, global candidate novelty, saturation, ACE import and Gemini code proposals](docs/RESEARCH_CONTROLS.md)
- [Experiment registry](src/aether_genesis/experiments.py)
- [Offline research loop](docs/OFFLINE_RESEARCH_LOOP.md)
- [Detailed plan and gates before first evolution run](docs/PRE_EVOLUTION_PLAN.md)
- [Candidate evolution engine](src/aether_genesis/evolution.py)
- [Rootless Docker worker adapter](src/aether_genesis/sandbox.py)
- [Worker image build recipe](sandbox/Dockerfile)
- [Worker image provisioning guide](sandbox/README.md)
- [Candidate generation contract](src/aether_genesis/generation.py)
- [Deterministic mutation baseline](src/aether_genesis/mutations.py)
- [Stage A multi-suite development evolution runner](scripts/run_development_evolution.py)
- [Gemini research runner](scripts/run_gemini_research.py)
- [Inert Gemini code-proposal runner](scripts/propose_gemini_candidate.py)
- [Pinned read-only ACE curriculum importer](scripts/import_ace_curriculum.py)
- [Gemini proposal review and outcome registry](src/aether_genesis/proposal_registry.py)
- [Research proposal review CLI](scripts/manage_research_proposals.py)
- [Independent AI proposal review workflow](.github/workflows/gemini-proposal-review.yml)
- [Inert Gemini candidate static validator](scripts/validate_gemini_candidate.py)
- [Candidate static-review workflow](.github/workflows/gemini-candidate-review.yml)
- [ACE curriculum snapshot workflow](.github/workflows/ace-curriculum-import.yml)
- [Gemini candidate proposal workflow](.github/workflows/gemini-code-proposal.yml)
- [Gemini provider rotation and model cascades](src/aether_genesis/providers/gemini.py)
- [Gemini scheduled research workflow](.github/workflows/gemini-research.yml)
- [Scheduled Stage A multi-suite cloud workflow](.github/workflows/development-evolution.yml)
- [Candidate patch validation contract](src/aether_genesis/patches.py)
- [Replay manifest contract](src/aether_genesis/manifests.py)
- [Automatic semantic versioning](.github/workflows/version-cycle.yml)
- [Project profile, locale and versioning rules](docs/PROJECT_PROFILE.md)
- [Release and version cycle process](docs/RELEASE_PROCESS.md)
- [Threat model and security boundaries](docs/THREAT_MODEL.md)
- [Architecture decision 0001](docs/decisions/0001-project-foundation.md)
- [Architecture decision 0002: rootless worker](docs/decisions/0002-rootless-worker.md)

## Development

The initial implementation targets Python 3.12+ with a small dependency footprint. Core contracts remain framework- and model-provider-agnostic. Gemini integration uses the Python standard library and is optional; offline tests do not require API keys or network access.

    python -m pip install -e ".[dev]"
    pytest

## License

MIT ([LICENSE](LICENSE)), the same for every ecooorg project repository (owner decision 2026-12-14).
