---
name: swarm
description: "Fan out N parallel workers across disjoint slices or races with explicit done predicates and return one consolidated report. Use for /swarm or parallel coverage."
disable-model-invocation: true
---

# Swarm

Fan out independent slices or parallel races, collect verified outputs, and synthesize one clean report.

Track phases (`Frame`, `Fan out`, `Aggregate`, `Report`) in your checklist before spawning workers.

## Phase A: Frame

1. State the exact **done predicate** and the consolidated artifact or report required.
2. Pick the shape:
   - **Partition:** disjoint files, modules, or test slices.
   - **Race:** N workers on identical briefs—declare selection rule up front (`first-pass`, `rank-all`, or `best-of`).
   - **Mixed:** partitioned slices with races inside high-risk slices.
3. Isolate writable workers in separate git worktrees or disjoint output paths so no two workers write the same files.
4. When workers verify or measure commits, pin exact SHAs and exact measurement methodology (sample count, unit, ordering) in every brief.

## Phase B: Fan out

Launch all workers in parallel. Every brief must stand alone: goal, exact slice/arm, verification command, and required report status (`PASS`, `ISSUES`, or `BLOCKED` with verbatim evidence). Workers proving defects must list *every* provable issue, not stop at the first.

If a worker fails or drops out, continue with `N - 1` and record the gap.

## Phase C: Aggregate

Read every terminal result. Reject any result missing required SHAs, evidence, or methodology—respawn once; if it fails twice, record an explicit **gap** (never count a gap as `PASS`). For partitions, every required slice must be accounted for. For races, apply the pre-declared selection rule strictly.

## Phase D: Report

Return one concise consolidated report (never raw worker dumps):
- **Summary table** (slice/arm, status, key evidence)
- **Proven issues** (one line each with `file:line` and proof)
- **Gaps / dropouts** (explicitly flagged)
- **Race winner & rule** (when racing)
