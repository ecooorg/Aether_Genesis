# Capability boundaries and provider adapters

This document defines stable capability semantics, provider registration boundaries and format-specific constraints. It is not a runtime inventory, implementation-status ledger or task queue. Current behavior must be checked in source and exact-SHA tests; uncompleted work belongs only in root `NEXT.md`.

## Result status semantics

- `completed`: the operation completed within its declared scope.
- `partial`: useful output exists, but coverage is incomplete or an error/limitation occurred.
- `unsupported`: the operation is recognized but cannot be performed for this host or target.
- `failed`: the operation could not complete under its contract.

`coverage.complete: true` describes only the operation's declared scope; it is not proof of correctness or semantic equivalence. Findings, measured evidence, hypotheses, limitations and errors remain separate fields.

## Provider adapters and extension points

The provider registry in `src/providers-registry.ts` is the authority for provider identity, registration state and declared capabilities. Optional providers are registered by `src/providers-bootstrap.ts`; runtime availability is probed and must never be inferred from registration alone.

Registered optional adapters include `ghidra`, `rizin`, `jadx`, `apktool`, `ghidra-similarity`, `frida`, `gdb`, `perf`, `ebpf`, `etw`, `instruments`, `valgrind` and `simpleperf`. The first four are required named adapters for the provider contract tests. An absent provider returns an explicit unsupported/failed/partial result and never fabricates analysis findings. Dynamic tracing and debugger attachment require `CONTROLLED_EXECUTION`. Function-level hotspots require a real profiler.

Future extension-point labels are declared only by the registry. Adding one requires a registry change, an executable provider contract test and an update to this section; prose alone cannot create a provider.

## Platform and format boundaries

Linux a.out (OMAGIC/NMAGIC/ZMAGIC/QMAGIC) plus ELF32 and ELF64 binaries are inventoried by `analyze_legacy_linux`, including PT_INTERP, DT_NEEDED, RPATH/RUNPATH and PIE/NX/RELRO hints. This is static inventory, not execution, decompilation or a malware verdict.

Legacy Windows, Mac and Android analysis is authorization-gated. A declared legal basis is operator-reported provenance, not legal verification. Static inventory does not establish behavioral preservation. Android preservation remains at L0 when no on-device oracle is available; it cannot be raised by analogy or static inspection.

## Process and command safety

Process sampling is observational by default. Ownership and start-time identity checks reduce PID-reuse and cross-user risks. Resource-control APIs require `CONTROLLED_EXECUTION`, explicit confirmation, verified ownership and an available delegated Linux cgroup v2 hierarchy. Windows/macOS do not provide the same enforcement guarantees as Linux cgroups.

Command execution requires `CONTROLLED_EXECUTION` and an explicit command allowlist. Child processes inherit only the configured environment. Optional bwrap/unshare helpers are host-dependent and do not make the overall tool a general hostile-code sandbox.

## Evidence boundary

Benchmarks report measured values and environment fingerprints; round-robin ordering reduces but does not eliminate host-load bias. Hypotheses are not promoted to supported without Validation or Benchmark evidence in the same research session. An absent analyzer, profiler or device oracle must remain visible as a limitation.
