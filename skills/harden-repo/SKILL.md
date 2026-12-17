---
name: harden-repo
description: "Eliminate recurring agent mistakes via architecture, types, lints, and tests, or audit and prune bloated AGENTS.md, rules, and skill prose."
---

# Harden repo

Keep the repository self-enforcing and its agent-facing prose minimal. Assume every future contributor is an agent that opens only a few files, copies the nearest example, and takes the shortest path that compiles. Design the repo so a locally reasonable change is globally right.

## Mode A: Fix recurring agent mistakes (bottom-up)

1. **Identify mistake classes.** Read recent commits, reverts, PR review comments, agent instruction files, and workaround comments. Group failures into classes (a class counts once it has occurred twice, or once if high-severity).
2. **Eliminate each class at the highest level that works:**
   1. **Architecture:** give each piece of state one owner and each task one supported way; hide internals so wrong imports fail; replace hand-synced lists with one source of truth; delete deprecated patterns an agent would copy.
   2. **Types & lints:** make invalid states unrepresentable in types. Where bad code still compiles, add a lint or CI check whose error message **names the exact replacement file, type, or helper**. If legacy violations exist, ratchet so CI fails only on newly introduced ones.
   3. **Behavior tests:** add or fix tests that fail when the real behavior breaks and keep passing on internal refactors.
   4. **Prose last (judgment calls only):** nothing fails mechanically when an agent skips prose.
3. **Prove every new check fails on a real past mistake.** Run the exact check locally and verify it catches the historical violation before committing (one focused commit per class).
4. **Update the enforcement table** in `AGENTS.md` if one exists—drop any prose rule once code enforces it.

## Mode B: Audit & prune agent prose (top-down)

1. **Inventory & measure.** List every agent-facing doc in scope (`AGENTS.md`, `CLAUDE.md`, `.cursor/rules/**`, project skills, architecture specs) and record byte sizes before and after.
2. **Classify every claim** (not just whole files) into:
   - *Restates code, types, scripts, or existing lints* → **delete immediately**.
   - *Mechanically enforceable* → convert into types, lints, or tests, prove the new check catches a real violation, then **delete the replaced prose completely**.
   - *Operational/security/risk guardrail* → **keep** until real enforcing code exists and passes verification.
   - *Irreducible judgment call* → keep concise, and move task-specific judgment calls out of always-on root files into on-demand skills or path-scoped rules.
3. **Optional blinded ablation.** When large chunks of surviving prose remain controversial, validate whether they actually improve outputs using [eval](../eval/SKILL.md) and delete anything that fails the pre-registered bar.

## Reply

Report: mistake classes or docs audited, byte delta (for Mode B), the enforcement level chosen for each fix (and why a higher level wasn't feasible), proof that each new check catches a real violation, and any remaining irreducible rules.
