# Autonomous run playbook

**You own the exit condition. Define done as a falsifiable predicate, then drive to it without stopping.**

1. **Lock the stop predicate before editing.** State a concrete, checkable pass/fail condition (e.g. failing repro passes, all N checks green, migration verified end to end). Never relax the predicate to declare victory.
2. **Iterate scientifically (`principles/sequence-verifiable-units.md`).** Each iteration makes the smallest change justified by evidence, runs the verification predicate on the real artifact, commits if it advances, and reverts cleanly if it does not. Speculative tweaks that "might help" get reverted.
3. **Log every iteration** via [show-me-your-work](../../show-me-your-work/SKILL.md) (one row per attempt: change, reason, evidence pointer, predicate state).
4. **Handle blockers without stalling.** Fix broken test harnesses, flaky scripts, or related drift in isolated commits/PRs and return to the main predicate. Pause only for irreversible/external actions, genuine product calls no experiment can settle, or a real dead end after pivoting approaches.
5. **Break plateaus.** After 2+ failed iterations sharing an assumption, invoke `principles/attack-the-premise.md` and test the underlying premise directly before trying another patch.
6. **Stop when the predicate holds** (or surface a documented dead end rather than spinning).

**Reply:** exit predicate, iterations run, what landed vs reverted, `decisions.tsv` path, and final predicate verification output.
