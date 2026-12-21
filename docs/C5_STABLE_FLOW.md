# C5.0 stable-flow cycle

Owner request 2026-12-14: run the same 24-hour measurement cycle in Aether_Genesis and Aether_Reverse, compare their native evolution mechanisms, adjust, and run a second 24 hours.

## What runs

- `.github/workflows/c5-flow.yml` starts one tick per hour for 24 hours. Each tick dispatches the repository's native attempt workflow (`development-evolution.yml` here, `aether_test_evolution.yml` in Aether_Reverse), samples metrics and appends the sample to the `c5-ledger` branch. Each tick starts the next one, so the cycle does not depend on schedule triggers.
- `scripts/c5_flow.py` is byte-identical in both repositories. It reads only GitHub Actions metadata and retained evidence; it executes no candidate code. Nothing on `main` is written by a tick.
- The native proposal lane (`gemini-research.yml` here, `aether_pulse.yml` there) keeps its own schedule and is only measured.

## Common metrics (per window, cumulative)

Attempt lane and proposal lane: runs, completed, success, wasted share (failure, cancelled, skipped), hours with a successful run divided by hours elapsed (flow stability), longest gap between run starts, median duration. Evidence flow: attempts, accepted outcomes, distinct accepted candidate digests, replay share.

"Accepted" means a candidate accepted by the comparison gate here, and a candidate with status `test_validated` there. Replays of one candidate count once, in line with the lab decision of 2026-12-14.

## Limits of the comparison

- Stage A uses fixed integer-literal mutations of one frozen parent, so its distinct candidates are bounded by construction; a low distinct count here describes the mechanism, not a fault of the cycle.
- The two repositories evolve different artifacts, so absolute numbers are not comparable; stability, waste and distinct-per-attempt are.
- No untrusted code is executed by this cycle and no Stage B gate is affected.
