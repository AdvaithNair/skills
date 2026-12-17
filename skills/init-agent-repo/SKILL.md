---
name: init-agent-repo
description: "Bootstrap a new repo or overhaul missing, weak, or bloated AGENTS.md, CLAUDE.md, verified commands, and mechanical guardrail setup."
---

# Init agent repo

Set up or repair a repository's agent infrastructure (`AGENTS.md`, `CLAUDE.md`, project-local skills, and mechanical guardrails) so coding agents work accurately on the first try without drowning in bloated prose.

## 1. Ground in the real repository first

Inspect before writing anything:
- **Stack & tooling:** languages, frameworks, package managers, lockfiles, monorepo workspaces, runtime versions.
- **Real commands:** read `package.json`, `Makefile`, `pyproject.toml`, `Cargo.toml`, `justfile`, and CI workflows (`.github/workflows/*`) to find the exact install, dev, build, typecheck, lint, format, and test commands that CI actually runs.
- **Existing agent files:** inspect any existing `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/**`, `.github/copilot-instructions.md`, and project-local skills. Classify every existing instruction as: (a) accurate & necessary, (b) stale/wrong, (c) duplicates linter/compiler/package.json, or (d) task-specific (belongs in an on-demand skill, not always-on root instructions).
- **Verify commands live:** run the core build/test/lint commands (or check why they fail) so you never document broken commands.

## 2. Design a single-source-of-truth root `AGENTS.md`

Keep root `AGENTS.md` ruthlessly lean (**target 50-100 lines max**)—every extra line burns attention on every turn.

Include **only** high-leverage facts an agent cannot trivially infer from opening one file:
1. **Architecture map (5-15 lines):** top-level directories and what owns what.
2. **Exact verified commands:** build, typecheck, lint, focused single-test command, full test suite, local dev start.
3. **Non-obvious invariants & footguns:** traps a contributor copying the nearest file would fall into (state ownership, generated files never to hand-edit, required env/setup, boundary rules not yet enforced by lints).
4. **Verification bar:** how to prove changes work on the real artifact (point to local `verify-<app>` skill if present).
5. **Pointers to deeper docs/skills:** links to ADRs, subsystem docs, or project-local skills instead of inlining them.

**Do NOT put in `AGENTS.md`:** generic coding advice ("write clean code"), file-by-file directory dumps, style rules the formatter/linter already enforces, or multi-step workflows that belong in on-demand skills.

### Avoid multi-file drift (`AGENTS.md` vs `CLAUDE.md`)

Maintain **one** source of truth in `AGENTS.md`:
- If the repo uses Claude Code, create a `CLAUDE.md` symlink to `AGENTS.md` (or a 1-line `CLAUDE.md` containing `@AGENTS.md` if symlinks cause trouble on Windows/CI).
- Delete or consolidate stale `.cursor/rules/*.mdc` duplicates that conflict with `AGENTS.md` (keep only genuinely path-scoped rules if needed).

## 3. Identify missing mechanical guardrails

List high-impact rules that should be enforced in code/tooling instead of prose (strict TypeScript/mypy/ruff/eslint rules, import-boundary checks, pre-commit or CI checks). Offer to wire them or run [harden-repo](../harden-repo/SKILL.md) as a follow-up.

## 4. Recommend project-local skills (don't over-install)

- If the app has a runnable UI, CLI, or API and no local verification harness, offer to generate one with [verify-app](../verify-app/SKILL.md).
- Recommend only stack-specific skills that truly match this repo (for example, React/Next.js, Postgres/Supabase, framework-specific rules) as project-local skills rather than bloating global config.

## Reply

Report: what existing agent config was found/removed, the verified commands written to `AGENTS.md`, `CLAUDE.md` wiring, mechanical guardrail gaps found, and recommended next steps (such as running `/verify-app` or `/harden-repo`).
