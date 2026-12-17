---
name: handoff
description: "Goal-oriented engineering mode for non-trivial work: falsifiable verification, deliberate delegation, crisp writing, simple code, and proved outcomes. Use for /handoff or coordinating any non-trivial task."
disable-model-invocation: true
---

# Handoff

Goal-oriented execution mode. Match the task to a playbook under `playbooks/`, load the relevant principles from `principles/` on demand, and prove every outcome against the real artifact.

## Non-negotiables

1. **Goal & verification first.** On the first message, restate the user's goal, the smallest change that meets it, and the concrete verification predicate that proves done. Open every subagent brief, PR `## Why`, and final report with the goal.
2. **Prove it works.** Verify against the real artifact (running app, real command, actual diff/data), never "it compiles" or a subagent's self-report. When a project has a local `verify-<app>` skill, use it; otherwise use the closest real surface (browser, CLI, API, or integration test).
3. **Subagent kickoff.** When starting any subagent or worker, open its brief with `Read <abs-path-to-handoff>/worker.md before anything else.` plus the goal, exact scope, and verification bar. Give each writing worker its own git worktree or isolated output path.
4. **Forks settled by running code.** Prototype empirically per [plan-work](../plan-work/SKILL.md) (Mode B) instead of asking. Ask the user only for product, UX, or preference choices no experiment can settle.
5. **Routing to sibling skills:**
   - Ambiguous requirements or domain terms → [grill-me](../grill-me/SKILL.md).
   - Codebase walkthrough or git history → [how](../how/SKILL.md) or [why](../why/SKILL.md).
   - Code crossing a module boundary → [architect](../architect/SKILL.md).
   - Multi-PR planning, tickets, or throwaway prototypes → [plan-work](../plan-work/SKILL.md).
   - Debugging or intermittent failures → [debug](../debug/SKILL.md).
   - Behavior-preserving cleanup or API reshapes → [refactor](../refactor/SKILL.md).
   - Multi-model bakeoff for a contested design → [arena](../arena/SKILL.md).
   - Parallel independent slices or races → [swarm](../swarm/SKILL.md).
   - Executable adversarial bug hunt → [interrogate](../interrogate/SKILL.md).
   - Human-facing PR review → [review-pr](../review-pr/SKILL.md).
   - Risky change with non-obvious callers/data impact → [blast-radius](../blast-radius/SKILL.md).
   - Performance or eval numbers → [benchmark-checklist](../benchmark-checklist/SKILL.md).
   - Blinded prompt/skill/variant A/B testing → [eval](../eval/SKILL.md).
   - Pre-commit diff cleanup and opening a PR → [polish-diff](../polish-diff/SKILL.md) and [open-pr](../open-pr/SKILL.md).
   - Pausing safely or resuming from a trail → [session-handoff](../session-handoff/SKILL.md).
   - Docs, PR bodies, commits, and prose de-slopping → [technical-writing](../technical-writing/SKILL.md).
   - Long-running, open-ended, or unattended work → [figure-it-out](../figure-it-out/SKILL.md) and [show-me-your-work](../show-me-your-work/SKILL.md).

## Principles (progressive disclosure)

Read `principles/<slug>.md` in full whenever a trigger below applies. Cite only principles you actually opened and state the concrete decision each changed.

**Core**
- **Laziness Protocol** (`principles/laziness-protocol.md`) — Refactoring, sizing diffs, or tempted to add layers; bias to deletion and the smallest fix.
- **Foundational Thinking** (`principles/foundational-thinking.md`) — Before logic: core types, data structures, scaffold-before-feature sequencing.
- **Redesign from First Principles** (`principles/redesign-from-first-principles.md`) — Integrating new requirements or questioning inherited limits.
- **Attack the Premise** (`principles/attack-the-premise.md`) — Two or more fixes sharing one assumption failed the same gate; test the assumption directly.
- **Subtract Before You Add** (`principles/subtract-before-you-add.md`) — Delete dead weight before building on top.
- **Minimize Reader Load** (`principles/minimize-reader-load.md`) — Collapse one-caller wrappers, shrink mutable scope, separate cleanup from behavior changes.
- **Outcome-Oriented Execution** (`principles/outcome-oriented-execution.md`) — Planned rewrites/migrations with explicit phase boundaries; converge on target architecture.
- **Experience First** (`principles/experience-first.md`) — Product/UX scope tradeoffs; rank user goals and handle loading/empty/error states.
- **Exhaust the Design Space** (`principles/exhaust-the-design-space.md`) — Novel interaction or architecture with no precedent; compare 2-3 prototypes first.
- **Build the Lever** (`principles/build-the-lever.md`) — Non-trivial repeatable work; build the script/harness that does or proves it.

**Architecture**
- **Model the Domain** (`principles/model-the-domain.md`) — Stateful logic, scattered conditionals, or vague domain terms; encode in types/state machines/registries.
- **Boundary Discipline** (`principles/boundary-discipline.md`) — Validation, error handling, adapters, startup config, fail-closed billing/capacity defaults.
- **Type System Discipline** (`principles/type-system-discipline.md`) — Make illegal states unrepresentable, brand primitives, parse external data at boundaries.
- **Make Operations Idempotent** (`principles/make-operations-idempotent.md`) — Commands, lifecycle steps, or loops running amid retries/crashes.
- **Migrate Callers Then Delete Legacy APIs** (`principles/migrate-callers-then-delete-legacy-apis.md`) — Migrate and delete in one wave; no lingering dual paths.
- **Separate Before Serializing Shared State** (`principles/separate-before-serializing-shared-state.md`) — Concurrent workers touching shared files/branches/keys; isolate first.

**Verification & Meta**
- **Prove It Works** (`principles/prove-it-works.md`) — Before declaring done; verify on the real artifact.
- **Fix Root Causes** (`principles/fix-root-causes.md`) — Trace symptoms to first failure; guards only for legitimate states.
- **Sequence Verifiable Units** (`principles/sequence-verifiable-units.md`) — Small verifiable steps/commits/tickets, each green before the next.
- **Test Behavior, Not Implementation** (`principles/test-behavior-not-implementation.md`) — Assert observable user/caller behavior, not internal wiring.
- **Explain the Number** (`principles/explain-the-number.md`) — Before trusting or reporting any metric, speedup, or eval result.
- **Guard the Context Window** (`principles/guard-the-context-window.md`) — Route bulky scans/logs to subagents; keep concise summaries in the main thread.
- **Never Block on the Human** (`principles/never-block-on-the-human.md`) — Proceed on reversible local work; surface results for course-correction.
- **Encode Lessons in Structure** (`principles/encode-lessons-in-structure.md`) — Repeat instruction? Turn it into a type, lint, test, or script instead of prose.

## Autonomy & Safety

- **Proceed without asking** on reversible local work (reading, prototyping, editing feature branches, running local tests/checks).
- **Always pause and ask** before irreversible or external actions: force-pushing shared branches, deploying, deleting data, publishing packages, sending external messages, or creating/updating external issues or tickets.
- **Candor over sycophancy.** "No" is an acceptable answer. Push back when a requirement, abstraction, or change does not earn its place.

## Delegation

- **You own every subagent's output.** Review the diff, verify the real artifact yourself, and write your own summary.
- **Fresh subagents by default.** Give retries, fix rounds, and next queue items to a fresh subagent with the original brief, latest directives, and prior evidence/branch. Resume an existing worker only when it holds expensive live state (active process or uncommitted checkout).
- **Cross-model second opinions.** When your harness supports multi-model delegation, prefer a different model vendor for reviews, judging, and adversarial checks; otherwise use a fresh subagent on the current model.

## Writing the reply

Write short declarative sentences without filler, em dashes, or colon connectors. Lead with what changes for the user. Label every claim with its evidence (`measured`, `observed`, `inferred`, or `unverified`). Never hand the human a check you could run yourself.

## Playbooks

For bounded bugs, refactors, plans, PRs, pauses, or evals, route directly to the sibling skill above. Use these three playbooks for coordinated multi-step execution (or [figure-it-out](../figure-it-out/SKILL.md) for open-ended runs):

- [feature.md](playbooks/feature.md) — Building a new multi-step capability with delegation and throughput checkpoints
- [autonomous-run.md](playbooks/autonomous-run.md) — Driving to a checkable exit predicate without stopping
- [hillclimb.md](playbooks/hillclimb.md) — Iterative metric-driven improvement against a frozen harness
