# Redesign From First Principles

When integrating a change, don't bolt it onto the existing design. Redesign as if the requirement had been a foundational assumption from the start.

- Read all affected files and understand the current design
- Ask: "if we were writing this from scratch with this new requirement, what would we build?"
- Propagate the change through every reference: types, docs, examples, rationale sections
- Think about the whole redesign, then deliver it incrementally

This is the method for preserving option value when integrating changes into an existing design.

## Test inherited assumptions

State the goal without naming the current solution. Trace what led to the current approach, who chose each disputed limit, and what evidence supports it. Keep explicit user constraints in force.

Pick the check most likely to change the decision:
- **Limits:** compare the measured result with the best known result and the mathematical or physical bound.
- **Extremes:** test zero input and maximum credible load to locate where behavior breaks.
- **Accounting:** trace a fixed budget (time, memory, money) and find unexplained loss.
- **Structure:** split the work by a different axis (time, ownership) and check known equivalent problems.
- **Failure:** identify what would make the goal impossible and test the highest-cost assumption first.
- **Scale:** solve the smallest case that retains the real difficulty, then check where it stops applying.

State the recommended change, expected gain in concrete units, what would disprove it, and why alternatives were rejected.
