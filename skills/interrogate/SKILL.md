---
name: interrogate
description: "Adversarial multi-model stress test of a diff or design where only findings proven by running real code survive. Reports findings without editing code. Use for /interrogate."
disable-model-invocation: true
---

# Interrogate

Adversaries try to break a change or design. **A finding survives only when an executed run proves it.** Report verified findings; do not apply fixes.

## 1. Frame

- Scope is what the user names; otherwise the branch diff from its merge base with the base branch, including uncommitted changes.
- Restate the change's intent concisely from the user's message, commits, and PR description. Ask the user only if intent is genuinely unclear.

## 2. Fan out adversaries

Spawn 2-3 independent adversaries in parallel (preferring multiple model vendors when your harness supports it; otherwise fresh subagents with distinct attack angles), each in an isolated git worktree containing the full scope (including uncommitted changes). Give every adversary this exact brief plus scope and intent:

> Break this change. Prove every finding with an executable run against the real code—a failing test, a minimal repro script, or command output showing wrong behavior (for a design/plan, run a probe or prototype against the current tree). Keep repros in your own worktree. Report each finding with: title, exact command, verbatim output produced, and the output required by the intent. **Omit anything you did not execute** (no style, naming, structure, or speculative future risks). Zero findings is a valid result.

## 3. Independently verify every finding

Re-run every reported command yourself against the scope:
- **Keep** a finding only if the command reproduces the failure AND the failure violates the stated intent.
- **Drop** anything that does not reproduce, relies on invalid inputs outside scope, or does not break intent.
- Merge duplicate findings that share one root cause. Keep every verified finding across all adversaries.

## Output

- **Intent:** concise restatement.
- **Verified findings:** for each, title, exact command, verbatim output, how it breaks intent, and which adversary found it (or `No verified findings`).
- **Dropped:** count per adversary and brief reason why each was dropped.
