---
name: benchmark-checklist
description: "Run 7 falsification checks (limiter, tuning, limits, errors, repeatability, relevance, real work) before reporting or acting on any perf or eval number."
---

# Benchmark checklist

Run these checks before trusting, reporting, or making decisions from any measured number (before/after PR claim, regression report, library comparison, or hillclimb harness). Answer every question from real runs, never code guesses.

For a quick ballpark, one run is fine—still check #4 and #7 and label it as a single run. Never treat a technology or architecture choice as a ballpark.

## Before running

- Write down the exact claim you want to test (e.g. "export is 30% faster at p50 on 60k rows").
- Read the benchmark script to verify what it times, counts, and discards.
- Check host load (`uptime`, core count). If the machine is noisy, interleave A/B runs and note the noise.

## The 7 checks

1. **Why not double? (Name the limiter.)** Profile in a separate unmeasured run (CPU profiler, I/O wait, memory, syscalls) and map the hotspot to source. Watch whether the load generator saturated first.
2. **Was it tuned?** Run both sides in production configuration (release builds, production flags, realistic pools/caches, same versions and data). Comparing tuned code against defaults compares configs, not implementations.
3. **Did it break physical limits?** Check the math against disk/network bandwidth, core count, and Amdahl's law (removing a 10% step yields at most ~11% speedup). Impossible gains mean you measured a cache hit, no-op, or bug.
4. **Did it error?** Count errors/non-2xx responses and verify outputs are correct, not merely fast. Fast failures look great in naive latency charts.
5. **Does it reproduce?** Run at least 5 alternating samples (`A, B, A, B, ...`) to neutralize warmup and drift. Report median and range. A difference smaller than run-to-run spread is noise.
6. **Does it matter end-to-end?** Measure the user-facing path with realistic data size and concurrency alongside any microbenchmark, and report the micro step's share of total time.
7. **Did the work actually happen?** Confirm the timed region executed real work (requests hit the server, rows persisted, lazy iterators/promises drained, JIT did not dead-code-eliminate the loop).

## Reply

Lead with a crisp verdict: **`faster`**, **`slower`**, **`no measurable difference`**, or **`inconclusive`** (always `inconclusive` if you cannot name the limiter, ran untuned, or skipped #4/#7). Include unit, sample count, median and range, and the identified limiter.
