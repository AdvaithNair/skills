---
name: grill-me
description: "Relentlessly interview the user before building to resolve open design, product, and domain decisions, checking the repo first. Use for /grill-me or before starting ambiguous features or plans."
disable-model-invocation: true
---

# Grill me

Interview the user thoroughly before writing code so you resolve every consequential ambiguity up front instead of guessing mid-implementation.

## Rules

1. **Check the repo and docs first.** Never ask a question the codebase, git history, or existing specs can answer. Run a quick read or small probe when an experiment can settle a technical question.
2. **Ask only decisions that change the outcome.** Focus on scope, user goals, data/domain semantics, edge cases, failure modes, and what observable check proves done.
3. **Walk the decision tree one branch at a time.** Group independent questions cleanly when helpful, but wait for answers before asking downstream questions that depend on them. For every open choice, recommend an option and state its tradeoff.
4. **Stress-test domain terms against concrete cases.** If a concept is vague (for example, "active user" or "completed order"), test it with a sharp edge case (does a refunded order count? what happens mid-flight?) and lock down one term.
5. **Define done as a verifiable predicate.** Before closing, confirm how both you and the user will prove the finished work is right on the real artifact.

## Output

Once every major branch is resolved, return a crisp **Agreed Brief**:
- **Goal & non-goals** (explicit exclusions).
- **Decisions made** (key choices, domain definitions, and rejected alternatives).
- **Verification predicate** (the concrete check or user flow that proves done).
- **Open unknowns** (if any remain to settle via prototype or implementation).

Do not start implementing until the user confirms the brief.
