---
name: verify-app
description: "Create or maintain a project-local verify-<app> skill and feature map that launches, drives, proves real user behavior, and cleans up."
---

# Verify app

Every real project needs a scripted way for agents to drive the app like a user and prove behavior against the running artifact. This skill **creates** or **maintains** a project-local `verify-<app>/SKILL.md` + `features/` map.

**Target directory:** place project-local skills where the repo's tools discover them (prefer `.agents/skills/verify-<app>/` or `.claude/skills/verify-<app>/`, matching the repo's existing convention; symlink if multiple tools need separate paths).

---

## Mode A: Create a verification skill

### 1. Interview the repo (not the user)
Answer from the codebase; ask the user only what cannot be observed:
- **Surface:** web UI, CLI/TUI, desktop app, API/service, or library (pick primary, note others).
- **Launch:** exact documented dev/build command, ports, env vars, migrations, seed data, and readiness signal (usable state, not merely open port).
- **Drive:** reuse existing harnesses first (Playwright/Cypress, CLI/PTY helpers, curl/HTTP scripts); otherwise pick a portable recipe (Playwright / `agent-browser` / browser tooling for web, PTY/tmux for CLI/TUI, HTTP client for APIs). Prefer stable handles (ARIA roles/labels, `data-testid`, route paths, CLI flags) over fragile coordinates.
- **Observe:** screenshots, DOM/accessibility snapshots, terminal transcripts, HTTP payloads, exit codes, DB/file side effects.
- **Isolate:** whether two instances can run side by side (ports, temp data dirs). If not, state clearly how to avoid corrupting a live session.

If the repo does not build/start cleanly on base, fix or report that first—never author a harness against a broken base.

### 2. Write `verify-<app>/SKILL.md`
Include valid YAML frontmatter (`name: verify-<app>`, crisp `description`) and concrete repo-grounded sections (zero placeholders):
- **Launch:** exact start/build command from a clean state + real readiness check.
- **Doctor:** one read-only preflight check confirming process up, right build, port owned by us, auth/seed healthy.
- **Drive:** exact runnable commands/selectors for this app.
- **Evidence:** where proof artifacts are written and the proof standard (real user path, capture both action and resulting state/side effects, mocks only at genuine external boundaries).
- **Cleanup:** tear down only processes/temp dirs started by this run (never kill by generic process name); **never delete saved evidence**.
- **Helpers:** any bundled script must be executable and its exact invocation shown in `SKILL.md`.

### 3. Seed the feature map
Create `features/README.md` plus 3-5 top user-facing feature files matching [references/feature-map-example/README.md](references/feature-map-example/README.md). Each feature file has four H2s: `Sub-features`, `How to get to it (user POV)`, `Driving it with <harness>`, and `Gotchas`.

### 4. Prove it end to end before handing over
Actually run: **Launch → Doctor → Drive 1 mapped feature → Capture evidence → Cleanup → Confirm evidence survived cleanup.** Fix every failure and clean up failed runs so no orphan processes remain. An unexecuted verification skill is a draft, not a deliverable.

---

## Mode B: Maintain an existing verification skill

Keep an existing `verify-<app>` skill and feature map honest as the app evolves. **Edit scope:** only edit files inside `verify-<app>/`—never edit product code during maintenance (report real product regressions separately instead of papering over them in docs).

1. **Locate & check index hygiene:** find `verify-*/SKILL.md`, compare `features/README.md` against actual `features/*.md` files, and fix missing/extra entries.
2. **Source wave:** inspect each mapped feature against current source (fan out read-only subagents per feature for large maps) to spot doc drift and identify recent user-facing features missing from the map.
3. **Live pass (required even if source looks clean):** run `Doctor` before driving and after any failed drive; exercise every mapped feature live; verify evidence survives cleanup; tear down cleanly afterward. Mark unreachable features `verified-unreachable` only with the exact missing prerequisite (auth, external service, OS).
4. **Triage & report outcome:** fix doc drift and harness gaps (re-driving any harness fix live); report product bugs separately. Conclude with one explicit status: **`clean`** (no changes needed), **`changed`** (proven corrections ready), or **`blocked`** (exact blocker).
