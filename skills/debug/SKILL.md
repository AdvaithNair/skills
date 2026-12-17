---
name: debug
description: "Scientifically reproduce, binary-search, instrument, and root-cause bugs, race conditions, or intermittent/flaky failures before editing production code."
---

# Debug

Be scientific. Every code change must trace directly to runtime evidence. Speculative fixes that "might help" are hypotheses—revert any change whose hypothesis is refuted.

## 1. Reproduce on the real surface

- Reproduce the failure yourself on the real surface (project `verify-<app>`, browser, CLI, or minimal script) before forming theories.
- Ask the user to reproduce only if the surface is genuinely unreachable, stating the exact reason.
- If the bug does not trigger directly, synthesize the trigger, tighten timing/input conditions, or add logging until it fires reliably.

## 2. Handle intermittent or flaky bugs rigorously

1. Reduce the failing input until it is as small as possible while still reproducing the bug.
2. Fix the input, environment, and random seed (when applicable).
3. Replay the exact same case against a known-good revision and the affected revision.
4. Record failures per attempt (`k / N`) for each version and report any remaining variance honestly.
5. Scrub secrets and PII from any saved traces, and remove temporary debug logs after verification.

## 3. Binary-search the root cause

- Seed candidate hypotheses by tracing the affected path and checking regression history via [why](../why/SKILL.md) (or `git bisect` when a known-good commit exists).
- Each pass, pick the probe or instrumentation that eliminates half the remaining search space.
- Read actual runtime values; never guess program state from reading code alone.
- After 2+ failed theories sharing one assumption, write that assumption down and test it directly (`../handoff/principles/attack-the-premise.md`).

## 4. Fix root cause & prove on the original surface

- Fix at the first point the system goes wrong (`../handoff/principles/fix-root-causes.md`). A defensive guard is only valid when the state it handles is legitimately possible.
- Lock down the bug with a focused failing-first regression test per [tdd](../tdd/SKILL.md) when a cheap local test path exists.
- Re-run the **exact original failing repro** (same surface, same conditions) and confirm it now passes.

## Reply

State: what failed, the confirmed root cause (with `file:line`), the minimal fix, and verbatim before/after reproduction output (including failure rates `k / N` if intermittent).
