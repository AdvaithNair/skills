# Feature playbook

**You own the design, review, and verification.** Plan, delegate implementation where helpful, and verify against the real artifact.

1. **Trace the affected subsystem.** Read the real callers, types, and entry points.
2. **Design the shape.** If the change crosses module boundaries, run [architect](../../architect/SKILL.md). Name the data shape and organizing structure (`principles/model-the-domain.md`) before writing logic.
3. **Throughput checkpoint.** Record four brief items (mark `n/a: <reason>` if single-file):
   - **Blocking first steps:** gates that must run before parallel work.
   - **Independent workstreams:** disjoint files/layers that can parallelize.
   - **Shared mutable state:** isolate via separate files/worktrees before serializing (`principles/separate-before-serializing-shared-state.md`).
   - **Smallest safe decomposition:** if one worker is best, say why.
4. **Implement cleanly.** Give each delegate a tight scope (exact paths, named data shape, success criteria). For contested implementations with multiple valid shapes, run [arena](../../arena/SKILL.md). Port shared-primitive improvements to all consumers and verify each.
5. **Verify on the real surface.** Drive the real app (via a project `verify-<app>` skill, browser, CLI, or integration check), not just unit tests or typecheck. `INCONCLUSIVE` or wrong-surface is not a pass.
6. **Sequence commits & check risk.** Rebase into small, independently verifiable commits (`principles/sequence-verifiable-units.md`). If the change is risky or contested, run [blast-radius](../../blast-radius/SKILL.md) or [interrogate](../../interrogate/SKILL.md).
7. **Ship.** Run [open-pr](../../open-pr/SKILL.md).

**Reply:** what you built, key design choices and why, the throughput checkpoint, verification evidence, and any open decisions.
