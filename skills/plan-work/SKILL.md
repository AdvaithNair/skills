---
name: plan-work
description: "Break multi-PR features into ordered verifiable tickets with a dependency graph and live verification gates, or settle empirical forks via a throwaway prototype first."
---

# Plan work

Turn multi-step or multi-PR work into an auditable execution plan—or settle an open design/technical fork cheaply in throwaway code before committing.

## Mode A: Multi-phase / multi-PR plan

**The plan is the deliverable. Do not implement until approved.**

1. **Skip if tiny.** If the work is 1-2 files with an obvious approach, say so and skip multi-phase planning.
2. **Settle open questions first.** Settle empirical/technical forks via Mode B below; flag product or preference choices explicitly as open decisions (or suggest [grill-me](../grill-me/SKILL.md)) before drafting tickets.
3. **Sequence into verifiable units (`../handoff/principles/sequence-verifiable-units.md`):**
   - Open with agreed scope, explicit exclusions, PR/ticket IDs in landing order, and the dependency graph (independent vs blocked units, and files each touches).
   - Give every unit an **observable user outcome** and **explicit verification checkboxes**: automated/unit check, live real-surface check (exact scenario + pass predicate), and performance check where relevant (metric, baseline, failure threshold).
   - List only real blockers; mark a unit ready once blockers clear. Flag user-facing interaction changes as review-gated before merge.
4. **Hand back the plan path and stop.** Create external issues/tickets only on explicit request.

## Mode B: Throwaway prototype (to settle an empirical or UX fork)

Use only when a concrete choice (layout, interaction, latency, API feasibility) is cheaper to test than debate. Speed over polish; real implementation follows separately.

1. State the exact decision the prototype settles.
2. Build in an isolated scratch dir outside production source (minimal HTML/CSS/JS or a tiny script, no production abstractions or test suite).
3. Compare 2-3 variants behind one switcher (`../handoff/principles/exhaust-the-design-space.md`).
4. Observe on the real surface (screenshots or actual timings/outputs) and present tradeoffs, recommendation, and scratch path, stating plainly that the code is throwaway.

**Reply:** plan path (or scratch path), ordered units/variants with blockers or tradeoffs, and any open decisions needing user input.
