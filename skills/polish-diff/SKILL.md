---
name: polish-diff
description: "Pre-commit diff hygiene pass: strip redundant comments and debug leftovers, audit suppressions, and escalate workaround comments to fixes or lints."
---

# Polish diff

Clean up a branch diff or target files before committing or opening a PR—without silently changing intended behavior.

## Scope

Default to the current diff against the base branch (including uncommitted edits), or the exact files the user names.

## 1. Audit comments ruthlessly

For every added or touched comment in scope:
- **Delete:** comments that narrate *what* the code obviously does, restate types/names, repeat PR/commit chatter, or describe dead/old behavior.
- **Keep (with proof):** comments explaining a non-obvious external constraint we cannot change (browser quirk, third-party bug, regulatory/protocol edge case with a concrete citation) or genuine public API docstrings matching repo convention.
- **Escalate workaround & constraint comments** (`HACK`, `TODO`, `do not remove`, `keep in sync`, `must be called after X`):
  - If the underlying bug/workaround is in scope, propose or apply the smallest root-cause fix (`../handoff/principles/fix-root-causes.md`) instead of leaving a warning comment.
  - If a real invariant must hold, prefer encoding it as a type, assertion, lint rule, or test (`../handoff/principles/encode-lessons-in-structure.md`), then delete the comment.
- **Audit suppressions:** inspect every newly added `@ts-ignore`, `@ts-expect-error`, `eslint-disable`, `noqa`, or `any` cast. Remove unjustified suppressions; require a concrete scoped reason on any surviving one.

## 2. Strip code slop & leftovers

- Remove leftover debug logs (`console.log`, `print`, temporary trace dumps), commented-out code, unused imports/variables/helpers, and single-caller pass-through wrappers added only during iteration.
- Check that no unintended formatting churn or unrelated file edits slipped into the diff.

## 3. Re-verify behavior

Run the relevant typecheck, linter, and tests after cleanup to prove behavior is intact.

## Reply

Report: comments removed vs kept (with reasons), suppressions audited, dead code/debug leftovers stripped, any workaround fixed or offered for structural encoding, and verification command results.
