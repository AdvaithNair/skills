---
name: refactor
description: "Restructure code while preserving behavior: pin the contract first, subtract dead weight, migrate callers and delete legacy APIs in one wave, and prove equivalence."
---

# Refactor

The structure changes; observable behavior does not. If cleanup reveals a bug or missing feature, split it out and ship the structural change first against the pinned contract. For large cross-cutting migrations, use [figure-it-out](../figure-it-out/SKILL.md).

1. **Pin behavior first.** Write a characterization test, snapshot, or equivalence script capturing current behavior before moving code. Typecheck and lint are not a behavior pin.
2. **Justify the target shape.** Apply `../handoff/principles/model-the-domain.md` and `../handoff/principles/redesign-from-first-principles.md`. Keep boring local code alone if a reshape adds indirection without deleting branches or invalid states. Use [architect](../architect/SKILL.md) when crossing module boundaries.
3. **Subtract before you add.** Delete dead code, collapse one-caller wrappers, and remove unused references before reshaping (`../handoff/principles/subtract-before-you-add.md`, `../handoff/principles/laziness-protocol.md`).
4. **Move in small green steps.** Keep the pin passing after every step. For internal API reshapes, migrate every caller and delete the old API in one wave (`../handoff/principles/migrate-callers-then-delete-legacy-apis.md`). Spot-check strings, configs, and docs for missed renames.
5. **Prove equivalence on the real artifact.** Diff old-vs-new outputs, replay recorded inputs, or run the real app smoke check.
6. **Confirm reader load dropped.** Apply `../handoff/principles/minimize-reader-load.md`. If the diff is not easier to trace, revert it.
7. **Ship.** Order commits cleanly (subtraction first, then reshape) and finish with [open-pr](../open-pr/SKILL.md) when ready.

**Reply:** structure changed, behavior pin used, equivalence proof, reader-load delta, and anything reverted.
