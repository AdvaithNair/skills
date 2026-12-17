---
name: arena
description: "Spawn N parallel candidates (ideally across models) on the same brief, score with a cross-vendor judge, pick a base, graft the strongest ideas, and verify. Use for /arena."
disable-model-invocation: true
---

# Arena

Use when a non-trivial design or implementation admits multiple valid shapes and one attempt risks locking in the wrong architecture.

Track phases (`Frame`, `Fan out`, `Cross-judge`, `Pick`, `Graft`, `Verify`) in your checklist before spawning anything.

## Phase A: Frame

1. Name the exact artifact each candidate must produce.
2. Write a **3-6 criterion concrete rubric** for judging (keep the rubric hidden from candidates; candidates see only the task).
3. Choose 2-3 candidates—ideally across different model vendors when your harness supports multi-model delegation; otherwise spawn distinct fresh subagents with explicit diverse exploration angles.
4. Give every candidate its own isolated git worktree or output directory (`/tmp/arena-<slug>/candidate-<n>/`).

## Phase B: Fan out

Launch all candidates in parallel with identical task prompts, grounding paths, their isolated output path, and a request for a brief rationale naming alternatives considered and rejected. If a candidate drops out, proceed with `N - 1` and report the dropout.

## Phase C: Cross-judge

Once candidates finish, spawn one read-only judge (preferring a vendor different from the coordinator when available). Give the judge sanitized candidate paths and the Phase A rubric—never model names. Ask for criterion-by-criterion scores and a recommended base.

## Phase D: Pick a base

Read every candidate end to end yourself before deciding. Score criterion by criterion and compare with the judge. Agreement confirms the pick; disagreement signals rubric ambiguity or bias—read both rationales closely. Prefer the base easiest to extend without breaking invariants, or the cleaner boundary / smaller API when tied.

## Phase E: Graft

Scan losing candidates for 1-2 concrete wins worth porting into the chosen base. Integrate grafts by hand so the final result stays coherent under one mental model (never mechanically paste).
- Strong convergence across candidates → ship the consensus shape, no graft needed.
- Wild divergence → Phase A was under-specified; reframe and re-run instead of averaging incompatible designs.

## Phase F: Verify

Verify the final synthesized artifact on the real surface (`../handoff/principles/prove-it-works.md`). If verification fails, either Phase A missed a constraint or a losing candidate handled it—fix properly without papering over it.

## Output

Return the synthesized artifact plus a short synthesis note: chosen base and why, judge verdict, each graft (and its source candidate), rejected ideas, convergence/dropouts, and verification evidence.
