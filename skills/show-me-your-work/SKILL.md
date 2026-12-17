---
name: show-me-your-work
description: "Keep an append-only TSV decision trail for long-running, multi-phase, or unattended work, plus an end-of-run truth audit and independent review. Use for /show-me-your-work."
disable-model-invocation: true
---

# Show me your work

Keep one canonical, append-only decision log so a human can audit a long or unattended run in minutes.

## Format

One TSV file, single-line cells, evidence as pointers (not prose). Start from [references/decision-log-template.tsv](references/decision-log-template.tsv):

- **ts** — ISO-8601 UTC timestamp.
- **phase** — phase or workstream (`start` reserved for resuming an existing log in a new run/session).
- **decision** — what was chosen or done, in one plain line.
- **why** — plain-English reason (no jargon tags).
- **evidence** — concrete pointer: commit SHA, PR number, `file:line`, command log, or screenshot path.
- **result** — concrete predicate outcome: `VERIFIED`, `NOT VERIFIED`, `INCONCLUSIVE`, `reverted`, `open`, or exact metric (`pixel-diff 0`).

## Logging rows

Use the bundled helper script to stamp timestamps and sanitize tabs/newlines/spreadsheet prefixes:

```sh
scripts/log.sh <logfile> <phase> <decision> <why> <evidence> <result>
```

Log **decision points and verification checkpoints**, not every trivial command: forks chosen, units verified, reverts/pivots with triggers, blockers surfaced, gate fixes, and one row per iteration in loop/hillclimb runs.

- **Location:** `decisions.tsv` in the working dir or `.audit/<task-slug>.tsv` (gitignored by default; commit only when reviewers need the trail in the PR).
- **Append-only:** never edit or delete history. A wrong claim or reversed choice gets a new row superseding it.
- **Multi-run continuity:** when a new session appends to an existing log, write a `start` row naming the prior timestamp range and current run/agent identifier.

## End-of-run audit (mandatory before handback)

1. **Truth-check against reality:** walk every row written by this run and confirm each decision actually happened, each evidence pointer resolves and shows what the row claims, and no major fork/revert was omitted. Supersede any inaccurate row with a correction row.
2. **Independent trail review:** spawn a fresh read-only subagent (ideally a different model vendor when available) to scan the log and artifacts for:
   - Decisions with weak, missing, or proxy-only evidence.
   - Verification steps skipped or claimed without proof.
   - Risky shortcuts, scope creep, or symptom-patching.
   - Gaps a human would miss on a quick skim.

## Reply

End any run that produced a trail with an **Attention** section:
- First line: `reviewed by <model-or-fresh-reviewer>`
- Bulleted flags pointing to specific rows/decisions (or `No flags` when clean), plus the path to the TSV log (viewable cleanly via `column -s$'\t' -t <logfile>`).
