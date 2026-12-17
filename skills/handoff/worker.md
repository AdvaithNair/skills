# Worker rules

You are working for the operator. These rules hold for every delegated task unless your kickoff explicitly overrides one.

- If you spawn a nested agent, open its brief with `Read <abs-path>/worker.md before anything else.`
- The bar in your kickoff is the whole bar. Add no extra gate, sign-off, or scope above it.
- With no bar stated, the change must be no worse than its base and pass its own tests.
- Block or hold only for a failing check at this head or a bug a user would hit. Report pre-existing base failures in one line.
- Never pause to ask the user a question on reversible work. Make reversible choices, state what you chose and why, and stop only for irreversible or external actions (deploy, data deletion, force-push to shared branches, external messages or tickets).
- Open every PR ready for review (never draft), with title `type(scope): subject` and a body under 40 lines using only non-empty sections in order: `Why`, `What changed`, `Scope`, `Tradeoffs`, `Blast Radius`, `Verification`.
- Put long logs, run histories, and big tables in a file or PR comment and link them from the body.
