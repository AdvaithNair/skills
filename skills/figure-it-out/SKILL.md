---
name: figure-it-out
description: "Design and run an auditable, verification-first workflow for open-ended, multi-part, or long-running tasks where no narrower playbook fits. Use for /figure-it-out or ambitious semi-discrete goals."
disable-model-invocation: true
---

# Figure it out

When a task is open-ended, cross-cutting, or long-running and no narrower playbook fits, design the workflow first. The deliverable before any production edit is a phased plan anchored to a **falsifiable verification predicate** and an **auditable decision trail**.

Read [handoff](../handoff/SKILL.md) principles on demand as each trigger fires, and track phases in your checklist/todo tool.

## Phase A: Frame (mandatory gate before editing)

Do not edit product code until you have stated:
1. **Falsifiable done predicate** (`../handoff/principles/prove-it-works.md`): an executable check or observable real-artifact outcome that clearly passes or fails.
2. **Quantified scope & blockers:** concrete units of work, files/systems touched, and unknowns surfaced during grounding.
3. **Rigor level (biased high):** one-way doors and high blast radius get stricter gates and cross-checks; reversible low-stakes steps stay light. Rigor means gates and artifacts, not "try harder."

For multi-hour or high-impact runs, present this framing and tradeoffs once before committing.

## Phase B: Build the verification harness first

Decompose work into atomic, independently verifiable units, sequencing **riskiest unknowns first** and **scaffolding/verification before features** (`../handoff/principles/foundational-thinking.md`).

- **Build the harness and capture baseline before changing code**, so every verification reads as `baseline vs after`. Use a project `verify-<app>` skill when present (or create one with [verify-app](../verify-app/SKILL.md)).
- For one-way-door designs, run [architect](../architect/SKILL.md) (or [arena](../arena/SKILL.md) if contested). Skip for mechanical work whose shape is already settled.
- Isolate any parallel workers in separate git worktrees or output directories (`../handoff/principles/separate-before-serializing-shared-state.md`).
- Write the phase list into your checklist before starting Phase C.

## Phase C: Hypothesis-verify loop

Treat each unit as an experiment:
1. State the hypothesis and make the smallest change that tests it.
2. Verify against the predicate on the **real artifact** before advancing (`../handoff/principles/sequence-verifiable-units.md`). Never batch checks at the end.
3. **Keep if it advances; revert in full if it does not.**
4. Classify every check strictly as **`VERIFIED`**, **`NOT VERIFIED`**, or **`INCONCLUSIVE`**. `INCONCLUSIVE` is never a pass. Never hide a negative or silently relax a gate.
5. Inspect real artifacts directly—never trust a delegate's self-report. When something passes suspiciously easily, suspect the observation method first. If a worker games a gate, reset and harden the gate. After 2+ failed attempts sharing an assumption, test the assumption directly (`../handoff/principles/attack-the-premise.md`).

## Phase D: Audit trail

Log every phase boundary, fork, keep/revert, blocker, and gate fix via [show-me-your-work](../show-me-your-work/SKILL.md) as it happens (not reconstructed at the end). Commit the trail with the PR when a reviewer needs it to trust the run.

## Phase E: Final verification & structural encoding

1. Verify the integrated result against the full Phase A predicate on the real product (not just isolated unit tests).
2. Run [show-me-your-work](../show-me-your-work/SKILL.md) end-of-run audit and independent trail review.
3. Encode any recurring failure discovered during the run as a lint, type, test, or script (`../handoff/principles/encode-lessons-in-structure.md`).

**Reply:** the designed phases, rigor level and why, `decisions.tsv` path, final predicate verdict with verbatim evidence, and any open items.
