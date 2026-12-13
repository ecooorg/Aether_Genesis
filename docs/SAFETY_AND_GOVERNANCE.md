# Safety and Governance

## Trust boundaries

Generated hypotheses, plans, patches, tool calls and candidate artifacts are untrusted. They cannot alter evaluator policy, access control, secrets, trusted baselines or promotion rules.

## Default-deny execution

- Candidate execution is disabled unless an explicit sandbox backend is configured.
- No host filesystem access beyond a per-run workspace.
- No network access by default.
- Candidate processes receive no GitHub write, model-provider or deployment credentials.
- Enforce CPU, memory, wall-clock, disk and process-count limits.
- Terminate and record timed-out or resource-exhausting runs.

## Evaluation integrity

- Evaluator code and hidden test data are outside candidate write access.
- Candidate generation and evaluation are separate.
- Record evaluator version, task-set version, seed, provider metadata and artifact hashes.
- Missing metrics, evaluator errors and partial runs are inconclusive, never passing.
- Include protected regression capabilities and held-out tests.

## Promotion

- Research workers cannot merge, release or deploy.
- Promotion requires a complete evidence bundle, passing gates and explicit human approval.
- Canary and rollback must be tested before production integration.
- Preserve the previous known-good version and a verified recovery path.

## Secrets

- Never commit credentials or place them in experiment artifacts.
- Prefer short-lived, narrowly scoped credentials.
- Never expose provider or repository secrets to candidate code.
- Offline tests and initial CI must work without API keys.

## Incident handling

Unexpected writes outside candidate workspaces, evaluator tampering, secret exposure or unexplained regression stop the affected experiment lane. Preserve logs and artifacts for diagnosis.
