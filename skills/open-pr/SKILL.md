---
name: open-pr
description: "Prepare and open a pull request: polish the diff, rebase into small conventional commits, write a concise under-40-line PR briefing, and open ready for review."
---

# Open PR

Prepare a clean branch and concise reviewer briefing before opening a pull request.

1. **Branch and worktree hygiene.** Work on a dedicated branch off trunk with unrelated edits excluded. Follow the repo's branch convention, or default to `<user>/<outcome-in-lowercase-hyphens>`.
2. **Polish the diff first.** Run [polish-diff](../polish-diff/SKILL.md) to strip redundant comments, dead code, and debug leftovers, and confirm checks still pass.
3. **Order commits cleanly.** Rebase into small, independently verifiable commits (`../handoff/principles/sequence-verifiable-units.md`). Use conventional imperative subjects with narrow scope and no trailing period, e.g. `feat(app): add saved locations`.
4. **Write a tight PR title and body** using [technical-writing](../technical-writing/SKILL.md):
   - **Title:** `type(scope): subject`, naming the real symbol when one carries the change.
   - **Body:** a one-minute briefing **under 40 lines** with only non-empty `##` headings in order:
     - `## Why` (include linked issue when available)
     - `## What changed`
     - `## Scope`
     - `## Tradeoffs` (only rejected alternatives a reviewer would ask about)
     - `## Blast Radius` (release, schema, or rollout risks)
     - `## Verification` (exact commands run and observed results; link long logs instead of pasting)
5. **Open ready.** Stack follow-ups on their base branch. Open PRs ready for review (never draft) via the session's PR tool or `gh pr create` without `--draft`. Push or open externally only when authorized by the user's request.
