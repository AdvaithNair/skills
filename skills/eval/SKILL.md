---
name: eval
description: "Run blinded A/B evaluations of prompts, skills, models, or design variants with deterministic checks, anti-leakage controls, replicates, and transcript audits."
---

# Eval

Design and run blinded evaluations when measuring whether a prompt, skill, model, or design change actually improves outputs. Skip full evals for mechanical fixes; scale controls to the decision.

## Blinding non-negotiables

- No `eval`, `test`, `judge`, `experiment`, `rubric`, `score`, `compare`, `benchmark`, `candidate`, or `arena` in any path, filename, or prompt a candidate sees.
- Candidate prompts must look like organic user requests—state the goal, never the meta.
- No chain-eliciting cues (never ask candidates to list which skills or rules they followed). Grade adherence from observed files and output shape, not self-report.
- Do not tell candidates other candidates exist.
- Judges see sanitized labels only (never model names or treatment/control tags). For pairwise judging, swap A/B order across two passes (order flips = tie) and watch for verbosity bias.

## Steps

1. **Preregister before running.** Freeze variants, tasks, deterministic checks, a 3-6 criterion subjective rubric (held back from candidates), exclusion rules, and promote threshold. Pair treatment against an unmodified control on identical `(task, model)` cells; add a negative-control task if over-triggering is a risk, and ablate multi-part edits so dead rules do not ride along.
2. **Prepare sanitized isolated workspaces** per candidate with realistic project context.
3. **Run candidates in parallel** (via [arena](../arena/SKILL.md) Phase B), running `k >= 2` independent trials per cell when variance could flip the verdict.
4. **Grade deterministically first**, then run a blinded judge (ideally a different model vendor) on subjective dimensions only.
5. **Audit transcripts for adherence and contamination.** Confirm treatment actually loaded the variant and control never read sibling workspaces, git history, or other runs. Report intention-to-treat totals over all assigned runs before any filtered slice.
6. **Read every output yourself.** Disagreement with the judge signals rubric ambiguity or model bias.

**Reply:** variant under test, checks and rubric, per-candidate summary, judge verdict, blinded pairs where prose/judgment matters, and recommendation (`promote`, `trim`, or `reject`).
