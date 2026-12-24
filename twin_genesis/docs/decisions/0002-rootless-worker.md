# ADR 0002: Rootless container worker boundary

- **Status:** Accepted as the implementation target; host-level verification pending.
- **Date:** 2026-12-13

## Context

The local POSIX runner is useful for deterministic development tests but is not a
security boundary. Candidate code must execute without host mounts, network access,
credentials, write access to evaluator assets or authority over the control plane.

## Decision

Add a provider-neutral worker boundary backed initially by rootless Docker. The
adapter requires Linux, a reachable daemon reporting rootless mode and an immutable
image reference pinned by SHA-256. It never pulls images during a run.

Each candidate runs in a disposable container with:
- no network;
- read-only root filesystem and no host mounts;
- non-root UID/GID, all capabilities dropped and no-new-privileges;
- default seccomp policy, private IPC/cgroup namespaces and bounded PID count;
- cgroup memory/CPU limits, process CPU ulimit and wall-clock termination;
- 16 MiB /tmp and /dev/shm tmpfs mounts, file descriptors, input and output sizes;
- a minimal container environment and no credentials.

The evaluator remains in the trusted coordinator and receives only the bounded
result envelope. Worker attestation records the immutable image digest, policy
version and resource limits.

## Consequences

- The backend fails closed when Docker is missing, the host is not Linux, the
  daemon is not rootless or the image is not digest-pinned.
- The backend does not pull or build images. The deployment pipeline must provision and verify
  a trusted image digest separately under the Owner-authorized policy.
- Rootless Docker still shares the host kernel. A disposable micro-VM is required
  where the threat model demands a stronger kernel boundary.
- Real host integration verifies cgroup v2 memory/CPU/PID limits, read-only root and
  bounded writable tmpfs mounts. The hosted runner does not expose io.max; the current
  policy removes persistent writable candidate filesystems and charges tmpfs to the
  memory cgroup. Adversarial escape tests and recovery drills remain mandatory before
  untrusted candidate execution is enabled.
