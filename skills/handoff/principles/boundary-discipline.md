# Boundary Discipline

Validate, narrow types, and handle errors where data crosses a system boundary (CLI args, config files, external APIs, network). Inside, trust the types: no re-validation and no redundant nil checks. Parse raw data into domain types at the boundary, and keep transport and framework types out of the public surface. Business logic lives in pure functions with no framework dependencies. The shell that calls them is thin.

Two tests. Is this data crossing a boundary right now? If not, the validation is redundant. Can this be a pure function the shell just calls? If yes, extract it.

## Check defaults before committing

For each fallback in changed code, identify the state it represents and the caller that needs it. Block changes that hide failures in required operations.

- Parse one setting per concept at startup. Reject missing required values and conflicting aliases.
- Report malformed stored rows at read time. Keep old formats in migration tools or adapters until all callers and data migrate.
- Test rejected inputs before removing compatibility code. Check deployed clients and stored records first.
- For billing or capacity allocation, compare outcomes on representative records before and after the change. Missing cost data must raise an error. A missing capacity limit must never grant unlimited capacity.

Report any new defaults and optional fields, naming the rule each protects and the test that proves it.
