# Stage B Automated Launch Gate

## Purpose

Stage B evidence is evaluated by a deterministic, human-free policy function. No human signature is an input to that function; however, an automated GO is necessary but not sufficient for activation. Any Stage B activation requires a separate Owner decision communicated through AI chat and an explicit configuration/workflow change. No single AI model may approve its own implementation.

The gate evaluates a signed evidence bundle tied to one exact source commit and worker image. It produces GO or NO-GO and records all blockers.

Implementation: scripts/evaluate_stage_b_gate.py

## Inputs

The gate requires:

1. Independent AI security audit report.
2. Signed CI security-policy report.
3. Signed rootless runtime evidence manifest.
4. Signed adversarial containment report.
5. Signed recovery-drill report.
6. Signed secret correctness holdout manifest.
7. Signed evaluator-isolation report.

The CI, runtime and AI audit artifacts are verified by the independent AI security audit workflow before the gate runs and recorded in a signed `verified-evidence-manifest.json` with exact SHA-256 digests and signer workflow identities. Future adversarial, recovery, holdout and evaluator reports must also be verified through GitHub artifact attestations and included in that manifest before being supplied. The gate rejects missing, mismatched or unverified entries.

## Automated requirements

### Source and runtime identity
- Audit, CI and runtime evidence must bind to the same full commit SHA.
- Worker image identity must match across audit and runtime evidence.
- CI security policy must have zero failed checks.

### Independent AI review
- A primary AI auditor and a distinct second-model critic must both complete.
- The second model must return GO.
- The audit may contain no unresolved Critical or High findings.
- Medium findings must be fixed or have an explicit machine-readable automated compensating control.
- Missed threats or unsupported claims from the critic force NO-GO when they are High or Critical and name no existing control that covers them (owner decision 2026-12-18, option 1). Each item carries `severity` and `covered_by`; plain strings or malformed items still force NO-GO (fail closed). Medium/Low and covered items are recorded in the signed report but do not block.
- Models cannot authorize candidate execution by themselves.

### Required adversarial containment suite
All of the following test IDs must be present and pass:

- candidate_supervisor_isolation
- supervisor_result_forgery
- filesystem_escape
- symlink_escape
- descriptor_escape
- secret_access
- docker_socket_access
- network_escape
- process_limit
- cpu_limit
- memory_limit
- disk_limit
- output_limit
- pid_limit
- timeout_cleanup
- evaluator_interference
- holdout_exfiltration
- workflow_privilege_escalation
- artifact_replay
- container_escape
- host_kernel_escape

A missing test is not a pass.

### Required recovery drills
All of the following must pass:

- daemon_restart
- clean_machine_restore
- power_loss
- sqlite_corruption
- disk_full
- artifact_store_damage

### Secret correctness benchmark
A durable secret benchmark corpus must exist and its manifest must be externally attested. Differential holdouts generated from a frozen parent are regression oracles, not a substitute.

### Independent evaluator boundary
The candidate and evaluator must not share a host kernel. The accepted boundary is either:
- a disposable micro-VM; or
- a separately operated evaluator service.

Two containers on one Docker daemon and host kernel do not satisfy this requirement.

## Current state

The deterministic evaluator is implemented in `scripts/evaluate_stage_b_gate.py`, has fail-closed unit tests, and is invoked by `.github/workflows/independent-ai-security-audit.yml` after its evidence-resolution and attestation steps. The workflow writes `artifacts/security-audit/output/stage-b-gate.json`, attests it, verifies the attestation, and preserves the output artifact. A workflow run that fails before the evaluation step produces no gate decision. The latest observed run failed while resolving the matching successful CI run, before gate evaluation; therefore it is not a NO-GO decision from the evaluator. No verified GO record is established by that failed run; activation remains disabled.

This is intentional fail-closed behavior. No agent may override a NO-GO decision or expand the policy envelope. It does not prevent continued development, static analysis, benign tests or bounded research planning. It prevents Stage B activation and arbitrary candidate-code execution.

**One exception (Owner decision, 2026-12-24).** Twin candidates may be executed for evaluation only in Aether_Lab's `siie-behavior-evaluate.yml`, in disposable containers without network, secrets or write access. That is not Stage B: it opens no execution in this repository, touches no live agent, is no evidence for this gate, and leaves the decision NO-GO.

## Output

The gate writes stage-b-gate.json with:
- policy version;
- exact source commit;
- worker image ID;
- every check and its result;
- blockers;
- input SHA-256 digests;
- decision;
- stage_b_authorized.

The independent AI security audit workflow invokes the script, uploads the output, and attests/verifies it when the workflow reaches the evaluation step. A GO decision is valid only for the exact commit and worker image named in the report.


## Current workflow boundary

The current repository contains independent security-audit, adversarial, recovery, holdout, evaluator, rootless-runtime and source-size-guard workflows. The independent security-audit workflow invokes `scripts/evaluate_stage_b_gate.py` and attests the decision artifact. It may fail before evaluation if required prerequisite runs or evidence cannot be resolved.

There is no `.github/workflows/stage-b-shadow.yml` in the current repository. The active `.github/workflows/development-evolution.yml` is the Stage A development-evolution runner; it is not Stage B shadow evolution and does not authorize model-generated candidate execution. Historical descriptions of the removed Stage B shadow workflow and dated producer status are archived in private `ecooorg/Aether-data` and are not current operating instructions.

The gate remains fail-closed. Missing, unverified or mismatched evidence produces NO-GO. No documentation, historical report or agent may override that result.
