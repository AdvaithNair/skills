# Sequence work into verifiable units

Order work as small units that each end in a state you can check, and do not advance until the current one is green.

In a sweep, migration, or run of similar edits, each unit is a bracket: known-good state, one change, run the check, proceed. Run the per-unit check even when a tool does the edits.

Deliver in the order that proves the work: the failing test first, then the fix. The subtraction before the reshape. The baseline before the treatment. Each commit lands on its own.

## Splitting features into tickets or PRs

Start from agreed scope and exclusions, and mark open decisions before drafting tickets. Give each ticket an observable user outcome and a check that proves it (for example, let a user save and reopen one note before adding bulk edits). List only real blockers, mark a ticket ready when blockers clear, and link the source spec when available. Publish external tickets only on explicit request.
