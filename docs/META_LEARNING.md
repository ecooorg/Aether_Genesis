# Meta-Learning and Strategy Experiments

The M5 implementation below is a bounded, ledger-backed strategy experiment system: it retrieves outcomes, allocates budgets and compares parameter-only variants. It is not a general meta-learning policy, model-weight update or complete Learning Evolution engine. The broader target is defined in [SELF_IMPROVEMENT_SYSTEM_SPECIFICATION.md](SELF_IMPROVEMENT_SYSTEM_SPECIFICATION.md) and [EVOLUTION_MEMORY_AND_KNOWLEDGE.md](EVOLUTION_MEMORY_AND_KNOWLEDGE.md).


## Scope

The M5 baseline studies research strategies through recorded outcomes and bounded parameter experiments. It does not let a model rewrite trusted orchestration code or promote a new strategy without evidence.

## Strategy outcome contract

Each `StrategyOutcome` binds:
- experiment and strategy identifiers;
- task family and task-suite version;
- deterministic seed;
- completion status and normalized score;
- measured runtime cost;
- evaluator version.

Passed and failed completed outcomes require a finite score in [0, 1]. Inconclusive, timed-out and cancelled outcomes are retained with their cost but cannot contribute to quality summaries.

## Experience retrieval

`MetaLearningEngine.retrieve_experiences()` retrieves prior strategy outcomes by task family and optional strategy ID. Retrieval verifies the evidence-ledger hash chain first and fails closed on integrity errors. The initial implementation uses deterministic filters rather than vector search, making provenance and selection reproducible.

## Adaptive budget allocation

`AdaptiveBudgetAllocator` uses a cost-normalized upper-confidence heuristic. It first gives each feasible strategy one sample, then allocates remaining experiments according to observed mean score, sample count, exploration weight and average measured cost. Both the total seconds and experiment count are hard bounds. This is a scheduling heuristic, not a calibrated optimal policy.

## Strategy self-experiments

`propose_strategy_variants()` proposes a small set of exploration-weight values for a named parent strategy. Variants change configuration only; no trusted source code is generated or modified. Their outcomes can be recorded under distinct strategy IDs and compared later.

## Matched ablations

`compare_matched()` requires:
- distinct strategy IDs;
- identical task family and suite version;
- identical evaluator version;
- unique, identical seed sets;
- complete scored outcomes for every pair.

It reports mean score, paired mean delta and paired win rate, then appends the result to the evidence ledger. Small sample results are descriptive and do not establish statistical significance.

## Current limits

- Strategy outcomes must be recorded by trusted orchestration code.
- The current allocator uses one simple UCB-style heuristic; it is not a meta-learned policy.
- Strategy variants change parameters only, not code.
- The retriever is ledger-backed but not semantic or embedding-based.
- No model can grant itself execution, repository or deployment permissions.
