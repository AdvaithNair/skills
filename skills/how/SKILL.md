---
name: how
description: "Read-only walkthrough explaining how an existing subsystem works, its runtime flow, or where new code belongs. Use why for git history."
---

# How

Explore the codebase in read-only mode to answer "how does X work?" or "where should X live?" questions.

If the scope is ambiguous, state your interpretation and explore so the user can redirect if needed.

## Workflow

1. When the exploration will touch many files, delegate to one read-only subagent to keep the main context clean; for narrow lookups, trace directly.
2. Trace the real execution path from entry point to side effects—read source files, types, config, and callers rather than guessing from filenames.
3. Explain the subsystem for a senior engineer unfamiliar with this area so they walk away with an accurate mental model:
   - **Overview & responsibility** (what owns what)
   - **Runtime / data flow** (with exact `file:line` citations)
   - **Key invariants, boundaries, and gotchas**
   - **Where new code belongs** (when answering placement/layering questions)

Do not edit files. Keep explanations concrete and grounded in cited source lines.
