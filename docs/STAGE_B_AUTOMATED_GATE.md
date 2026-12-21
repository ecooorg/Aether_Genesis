# Stage B Automated Launch Gate

## Purpose

Stage B is controlled by a deterministic, human-free policy gate. No human signature, manual approval or per-run owner authorization is required. No single AI model may approve its own implementation.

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

The automated gate is implemented and runs after the independent AI security audit. It currently returns NO-GO because the adversarial suite, full recovery drills, secret benchmark corpus and independent evaluator boundary have not yet been evidenced.

This is intentional fail-closed behavior. No agent may override a NO-GO decision or expand the policy envelope. It does not prevent continued development, static analysis, benign tests or bounded research planning. It prevents Stage B activation and arbitrary candidate-code execution.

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

The output is attested by the independent AI security audit workflow. A GO decision is valid only for the exact commit and image named in the report.

## Producer status (2026-12-18)

- `adversarial.yml` — implemented. `scripts/adversarial_suite.py` runs all 21 required tests against the real rootless
  worker on two layers: the policy layer (`DockerRootlessRunner.run`) and the container layer (the same `docker run`
  command with the harness replaced, i.e. assuming the language policy is bypassed). `container_escape` and
  `host_kernel_escape` are indicator tests (no capabilities, no_new_privs, seccomp, rootless user-namespace mapping,
  refused mount/unshare/setuid/bpf/keyctl, read-only kernel interfaces); no kernel exploit is attempted. The report is
  signed by a separate job and collected by the audit workflow only from a successful run on the exact commit.
- `recovery.yml` — implemented (`scripts/recovery_drills.py`): daemon restart, power loss (SIGKILL during ledger
  writes), SQLite corruption with restore from an online backup, disk full on a 256 KiB tmpfs, artifact-store damage,
  and a clean-machine restore on a second VM verified against the ledger checkpoint, which is signed together with
  the report (anchored in the public Sigstore log).
- `holdout.yml` and `evaluator.yml` — implemented (`scripts/holdout_evaluator.py`). The holdout corpus is derived
  from the repository secret `AETHER_HOLDOUT_SEED` inside evaluator jobs only; the manifest publishes a signed sha256
  commitment. The evaluator uses three VMs (inputs without labels, candidate run without secrets, scoring), records
  the kernel boot ids and fails closed if the candidate VM sees a secret or a deliberately wrong candidate passes.
  Both stay inactive (notice, no failure) until the owner creates the `AETHER_HOLDOUT_SEED` secret.

## Stage B shadow evolution (2026-12-18)

`stage-b-shadow.yml` runs as a continuous chain (owner decision 2026-12-18): each successful cycle dispatches the next; it pauses when no candidate can be generated (model quota) and an hourly schedule resumes it. It also starts after every audit. It proceeds only when the signed gate
of the current main commit is GO (signature verified, `stage_b_authorized: true`, same commit). Then
`scripts/stage_b_shadow.py` generates `solve(values)` candidates with the Gemini cascade from public task
descriptions (no holdout data), executes them in the rootless worker on a candidate VM without secrets or write
permission, and scores them on a separate evaluator VM against the secret holdout. Nothing is promoted, merged or
reused as a parent; the output is a signed shadow report.

## Evolution lineage of the shadow run (2026-12-19)

Core C2 (owner decision 2026-12-19): `main` is the only permanent branch. The shadow population is uploaded by every
cycle as the artifact `genesis-population` and continued by the next cycle from the newest one
(`scripts/fetch_artifact_store.py`; fallback: the permanent copy in `ecooorg/Aether_Lab` `data/evolution/genesis/`,
whose Git history there holds every generation; until 2026-12-19 the population lived on branch `genesis-evolution`).
`archive/<task>.json` holds each task's best program with
its hidden score, parent and generation; `generations.jsonl` has one line per cycle (improvements, best score per
task, fully solved tasks); `README.md` shows the current population. Each cycle mutates the archived best ("it passes
N of 40 hidden cases, improve it") next to fresh variants, and a new program replaces the best only with a strictly
better score from the separate evaluator VM. Each generation carries its `evo(genesis): generation N: ...` message in
`LAST_GENERATION.txt`. Every improvement in `generations.jsonl` keeps its program (`source`, `source_sha256`,
`parent_sha256`, `model`), so the whole trajectory survives, not only the current best (owner 2026-12-19). The benchmark has 10 tasks (five harder ones added: DP, prefix sums, pairs). The population is
data, never merged into main. Lab submissions leave as the artifact `lab-submissions`; the submission history for
`--existing` is the artifact `lab-submissions-history`.

