# Experience First

When implementation convenience conflicts with user delight, choose delight.

- Every feature, control, and option must be justified
- Ship less, ship better (polished experience with three features beats rough one with ten)
- Prototype before committing (design decisions are cheaper in throwaway HTML than production code)
- Get the details right (transitions, alignment, spacing, feedback, error states)
- Tighten the core loop (every feature should serve the central workflow or get out of the way)

The user is whoever consumes the work. For a UI that is the end user. For a library or an internal API it is the colleague who imports it. The engineer who maintains the code next is a user too. Weigh their experience the same way, and explain impact from their perspective.

Foundations should serve the experience. Foundational thinking governs the *sequence* of work. This principle governs the *target*.

## Plan a user-facing change

Read the project's product brief when one exists (or start a short `PRODUCT.md` when product docs are in scope). Record intended users and rank their goals.

1. Name the decision the user needs to make and check what happens before and after it.
2. Rank observed problems by frequency and impact, accounting for user experience and time pressure.
3. Choose a useful default. Add a setting only when users need different outcomes.
4. Put the primary answer where users look first. Reveal detail on demand.
5. Walk through the prototype as a new user. Find the first confusing step and simplify it.
6. Show what users see while waiting, when data is absent, or when a request fails.
