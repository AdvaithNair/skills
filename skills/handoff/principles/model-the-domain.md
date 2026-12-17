# Model the Domain

Encode the domain in a data structure instead of scattering it across conditionals. The right structure makes invalid states unrepresentable and deletes branches.

Reach for a state machine instead of scattered booleans or phase checks, a typed model instead of loose parameters, a map, registry, or discriminated union instead of branching spread across files, a reducer instead of ad hoc mutations, and an index, queue, or normalized collection where the access pattern calls for it.

Do not force it. Keep boring code when the shape is clear, local, and unlikely to grow, and distrust an abstraction that adds indirection without removing branches or invalid states.

The sign that you skipped this: a feature that grows an if/else chain by one more branch, or a second boolean that must stay in sync with the first.

## Nail down domain terms

Read the project glossary and relevant design decisions, and compare the terms with the code. Test vague terms against concrete edge cases (for example, does a refunded order still count as a sale?).

Use the agreed term consistently in code and tests. Record a design decision when reversal would be costly and a future reader could miss why the team chose it, including the constraint and the real alternative rejected.
