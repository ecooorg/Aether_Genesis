# Implementation status — 2026-12-13

**Repository:** ecooorg/Aether_Genesis  
**Implementation code revision:** de4316f952d0bc30474ef2467088fab6beb2492e. Later commits in this handoff update documentation only.

This note records the implementation and the latest verified workflow evidence. Artifacts are retained by GitHub Actions; they are not committed into the trusted source tree.

## Verified execution

### CI and security evidence

- [CI run 49155234150](https://github.com/ecooorg/Aether_Genesis/actions/runs/49155234150)
- Result: **273 passed, 12 skipped**.
- English artifact check, automated security policy review, Ruff, mypy and pytest all passed.
- The security-review report was signed with GitHub artifact attestations and its provenance verification succeeded.\n- [Security-review artifact 16693203943](https://github.com/ecooorg/Aether_Genesis/actions/runs/49155234150/artifacts/16693203943) — SHA-256: 1a77e838f2bb9f833591d77af6bfcc6be8edac699b4470d3f3cb9bf9c53426b9.
- The 12 skips are rootless-sandbox tests skipped by the generic CI job because AETHER_ROOTLESS_DOCKER_IMAGE is not configured in that runner. They are not counted as passed tests.

### Stage A development matrix

- [Stage A run 49154976431](https://github.com/ecooorg/Aether_Genesis/actions/runs/49154976431)
- Result: 25 deterministic scenarios (five profiles × five seeds), 50 candidate trials, 25 accepted and 25 rejected; all 25 run ledgers verified.
- The evidence-manifest job completed and signed the Stage A evidence.
- [Artifact 16693645463](https://github.com/ecooorg/Aether_Genesis/actions/runs/49154976431/artifacts/16693645463)  
  SHA-256: 45e22e1672df4cba402531c876530cb543e640c87df52fcaa940485f10932715

### ACE curriculum and transfer

- [ACE import run 49153794586](https://github.com/ecooorg/Aether_Genesis/actions/runs/49153794586)
- Imported six verified ACE skill records from the immutable Cognitive_Lab commit 3054c3f06f6e8c12279bfe0967e0002baf537d61.
- Reproduced the published training examples with the six bounded Genesis declarative operators.
- Ran 100 deterministic generated Genesis transfer cases per task family: **600 cases total**.
- Persisted the generated holdout cases, suite digests, transfer metrics, source provenance, evidence ledger and checkpoint.
- ACE DSL/source was not executed. Generated public Genesis cases are not ACE's hidden holdout.
- [Artifact 16691913886](https://github.com/ecooorg/Aether_Genesis/actions/runs/49153794586/artifacts/16691913886)  
  SHA-256: 5fcd312279442f8fbbc35246a01b710fb0c81cb74863513c875aa3ac83dc813f

### Gemini autonomous research

- [Gemini research run 49154976459](https://github.com/ecooorg/Aether_Genesis/actions/runs/49154976459)
- Result: **3 proposals**, 3 novel, 0 duplicates; model gemini-3.1-flash-lite, two provider attempts.
- Proposal content and a persistent event-sourced proposal evidence ledger were included in the artifact.
- [Artifact 16693800158](https://github.com/ecooorg/Aether_Genesis/actions/runs/49154976459/artifacts/16693800158)  
  SHA-256: 916e55a6264f185e194c639699740f13f71955eed015614460bc92bcb4a4fe17

## Implemented governance and review paths

- Gemini proposals receive cycle-scoped references and are recorded in an append-only evidence ledger.
- The manual proposal-review workflow records approval/rejection, reviewer reference and authenticated GitHub actor.
- Approved proposals can be linked one-to-one to an experiment already proposed in the same ledger.
- Outcomes are read from the linked experiment's terminal ledger event; the registry does not accept hand-entered success metrics.
- Heuristic score-bucket summaries are implemented, but empirical calibration is not established until enough human-reviewed proposals have actual linked experiment outcomes.
- Gemini candidate-source artifacts remain inert. A separate manual static-review workflow verifies candidate/parent digests and AST policy. A static pass is not human approval, sandbox certification or permission to execute.
- No candidate code was executed, promoted or merged into trusted source by these workflows.

## Manual actions still required

1. **Review the current Gemini proposals.** Open Actions → Review Gemini Research Proposal. Use source run ID 49154976459, copy an exact proposal_ref from its proposals.json, select approve/reject and provide a durable review ticket or ADR reference. The workflow downloads the source artifact and uploads a new reviewed-evidence artifact. Review every proposal independently; do not approve them as a batch without reading them.

2. **If you want a model-generated code candidate, start it explicitly.** Open Actions → Gemini Inert Candidate Proposal, choose a parent module under src/aether_genesis/ and provide a bounded objective. Then open Actions → Review Gemini Candidate Artifact with the proposal workflow's run ID. This only performs static screening and preserves an artifact; it does not run the candidate.

3. **To build outcome calibration, run a real experiment for an approved proposal.** The experiment must write its proposed/started/finished lifecycle events into the same proposal evidence ledger. Then use scripts/manage_research_proposals.py to link the approved proposal and record the finished outcome. Do not manually invent metrics or link an unrelated experiment.

4. **Exercise the 12 rootless-sandbox tests.** Run the dedicated Rootless Docker Cloud Integration workflow and preserve its artifact. The generic CI run intentionally skips those tests when AETHER_ROOTLESS_DOCKER_IMAGE is absent.

5. **Arrange an independent Stage B security review.** The brief is docs/SECURITY_REVIEW_BRIEF.md. Stage B remains NO-GO until an independent reviewer assesses adversarial escape resistance, evaluator separation, host/runtime recovery and the remaining supply-chain controls. The current automated security gate is not a human audit.

6. **Only if ACE import later receives HTTP 403**, add a fine-grained secret COGNITIVE_LAB_READ_TOKEN restricted to read-only access to ecooorg/Cognitive_Lab. The latest ACE import succeeded without it, so it is optional at present.

No manual Gemini API key setup is currently indicated: the latest Gemini research workflow completed successfully using the existing GEMINI_API_KEY secret.
