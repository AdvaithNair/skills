# Hillclimb playbook

**Sustained iterative optimization of one measurable metric against a target.** Core rule: one hypothesis, one measurement, keep or revert. Never stack untested edits and never claim a win from code inspection (`principles/prove-it-works.md`).

1. **Ground workload & lock stop predicate.** Trace the hot path, pick a realistic workload reproducing the complaint, and fix one metric, direction, and stop predicate (target + minimum attempt floor so early noise cannot end the run).
2. **Build, vet, and freeze the harness (`principles/build-the-lever.md`).** Confirm it separates easy vs hard cases, prints error counts and work counts, and runs enough alternating samples to clear noise. Vet it with [benchmark-checklist](../../benchmark-checklist/SKILL.md) before freezing. Record the baseline metric and green regression gate before any code change.
3. **Open a decision log** via [show-me-your-work](../../show-me-your-work/SKILL.md) (`decisions.tsv`: id, hypothesis, change, before, after, delta, regression gate, kept/reverted).
4. **Loop one mechanism-grounded hypothesis at a time:**
   - Name the exact mechanism ("defer X off boot path because it blocks first paint", not "try memoizing").
   - Implement in a tight scope (or fan out independent hypotheses across isolated worktrees).
   - Measure before vs after on the frozen harness + run the regression gate.
   - Keep **only** when the metric clears noise AND the regression gate stays green; otherwise revert completely. One commit per accepted improvement; log every attempt either way.
5. **Push past the first plateau.** After consecutive rejects, re-profile to find the new limiter, pivot category, or simplify. Correctness and simplicity outrank raw speed (`principles/laziness-protocol.md`).
6. **Stop when the target is met** or remaining ideas are marginal relative to cost. Never relax the predicate. Run [open-pr](../../open-pr/SKILL.md).

**Reply:** metric & target, baseline → final (% delta, run counts, range), kept vs reverted iterations, `decisions.tsv` path, and best next untried idea.
