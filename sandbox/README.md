# Rootless Worker Image Provisioning

The worker adapter never builds or pulls an image. Provisioning is a separate,
reviewed infrastructure operation.

## Build

1. Select a supported Python 3.12 base image.
2. Resolve and review its immutable SHA-256 digest.
3. Build the worker image with that digest as the build argument:

```sh
docker build \
  --build-arg PYTHON_BASE_IMAGE='python:3.12-slim@sha256:<reviewed-base-digest>' \
  -f sandbox/Dockerfile \
  -t registry.example/aether-genesis-worker:reviewed .
```

4. Push the image to a trusted registry using an administrator-controlled
   credential. Do not place that credential in a candidate worker.
5. Record the immutable digest returned by the registry. Do not configure the
   runner with a mutable tag.
6. Verify the digest and image contents on the target host, then configure
   `Settings(sandbox_backend="docker-rootless", candidate_execution_enabled=True)`
   and pass the full `registry/path@sha256:<digest>` reference to
   `build_candidate_runner()`.

## Target-host checks

- Use a dedicated unprivileged account and rootless Docker daemon. Keep Docker's default seccomp profile enabled; do not pass a literal `seccomp=default` profile path.
- Verify `docker info --format '{{json .SecurityOptions}}'` reports rootless mode.
- Verify no host mounts, credentials, network access or sensitive environment
  variables are exposed to the container.
- Run the opt-in integration test with
  `AETHER_ROOTLESS_DOCKER_IMAGE=registry/path@sha256:<digest>`.
- Preserve the image digest, daemon version, kernel version, worker attestation,
  denied-operation evidence and cleanup logs.

The public GitHub CI runner does not currently have a configured rootless daemon or
approved image digest. The integration test is therefore skipped there. Do not
enable untrusted candidate execution until the target-host checks in
`docs/STAGE_B_AUTOMATED_GATE.md` pass.


## Cloud integration verification

The `.github/workflows/rootless-docker-integration.yml` workflow provisions a rootless Docker daemon on an ephemeral GitHub-hosted Ubuntu 24.04 runner, resolves the Python base image to a digest, builds a local worker image and pins execution by its image ID. It verifies the daemon's rootless, built-in seccomp and cgroup namespace security options, then runs benign worker integration and policy-negative tests. The workflow retains runtime and image attestations for 30 days. The workflow runs `scripts/probe_rootless_runtime.py` inside a container to verify effective memory, CPU and PID cgroup v2 limits. The hosted runner reports no `io.max` disk-I/O throttling support; this limitation is recorded. This workflow does not authorize arbitrary model-generated code or replace adversarial review.


The worker root filesystem is read-only. Its only general-purpose writable filesystems
are bounded memory-backed tmpfs mounts at /tmp and /dev/shm (16 MiB each); tmpfs
consumption is included in the 256 MiB memory cgroup. The hosted runner does not expose
cgroup v2 io.max, so block-device throughput throttling is not claimed. The read-only
root and absence of host mounts prevent candidate writes to persistent block-backed
filesystems under this worker policy.
