---
name: session-handoff
description: "Pause work safely with a dated resume note flagging volatile facts, or pick up a prior branch/session trail without redoing already-verified checks."
---

# Session handoff

Pause cleanly so a cold-start agent can resume without loss, or take over an existing trail without wasting turns redoing verified work.

## Pausing or transferring work

Only pause when requested (never on "keep going" or "run until done").

1. **Stop at a safe boundary.** Finish the current atomic step or revert it. Cancel active background subagents.
2. **Take no irreversible action** (no force-push, deploy, or unrequested PR).
3. **Preserve state on disk.** Commit uncommitted edits as one clear `wip:` commit on the feature branch (if tests fail, state so in one line of the commit body).
4. **Write a dated resume note** (e.g. `/tmp/<slug>-resume.md` or an ignored local plan note):
   - Date, time, and time zone.
   - Goal, current state, branch/commit SHA, and links to existing decisions, tests, or [show-me-your-work](../show-me-your-work/SKILL.md) trails (link instead of copying).
   - Explicit **volatile facts** that can change before pickup (PR head SHA, running CI/jobs, external state).
   - Exact **next action** and which skill should run it.
   - Strip secrets and private data.

## Picking up prior work

**Treat the prior trail as authoritative; do not blindly redo completed work.**

1. **Locate and read the trail** (resume note, branch `git log` / `git diff`, open PR, or local session transcript). Summarize long transcripts in a subagent to protect context.
2. **Re-check volatile facts first.** Verify current branch head, CI status, and external state before acting. Repeat a completed check only if its inputs changed.
3. **Diff done vs pending.** Inherit verified progress, name the exact resume point, and continue.
4. **Verify final claims against the real artifact** before declaring done.

**Reply:** where work stopped, what was inherited vs re-checked, the resume point (or resume note path), and next action.
