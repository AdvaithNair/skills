# Minimize Reader Load

Reader load is the work a reader must do to understand code. It has two independent axes: layers to trace between the question and the answer, and hidden or mutable state to hold in their head. Guard both.

- Collapse layers that only forward: wrappers with one caller, adapters with no second implementation, pass-through methods. Inline them.
- Shrink state scope: returns over mutations, locals over fields, fields over module state, module state over globals. Derive instead of sync.
- Name an invariant once at the boundary, not in every consumer.

The test: can a new reader answer "where does X come from?" and "what can change X?" in under 30 seconds? If not, cut layers or cut state.

## Cleanup discipline

Check behavior before changing names. Limit cleanup to changed code and its direct dependencies.

- Describe each function in one sentence. Split unrelated work and name each result in domain terms.
- Keep helpers near their callers. Use comments only to explain decisions that the code cannot show.
- Check existing project helpers and native platform features before adding a dependency.
- Keep behavior changes separate from cleanup. Report broken rules first and label optional speed improvements.
