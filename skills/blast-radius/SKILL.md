---
name: blast-radius
description: "Trace what a risky change could break beyond grep (wire formats, schemas, teardown, downstream callers) and prove the safety fact by running code."
---

# Blast radius

Find what a change could break outside the diff before it ships. Listing direct callers is trivial—the real job is catching breakage grep will not show you, and proving the one fact that makes the change safe by **running real code**.

## Confidence ladder (push every key safety fact as far down as is cheap)

1. **You said so.** Worthless on its own.
2. **You pointed at the line.** Real `file:line` or pinned dependency source.
3. **You walked the failure path** and proved the bad case cannot reach.
4. **You ran it.** A small script or test importing the real code/library that fails loudly if you are wrong.
5. **You reproduced it in the running app.**

## Steps

1. **Read the real change.** Inspect the full diff, commits, added/changed/deleted symbols, and implicit behavior shifts.
2. **Identify the one load-bearing safety fact.** Most risky-looking changes are safe because of a single underlying invariant (for example, "this path only runs for already-expired entries"). Find that fact first instead of writing a laundry list of maybes.
3. **Look where grep stops:**
   - Pinned dependency internals and local patches.
   - Execution ordering: microtasks, async races, unmount/teardown, retries, idempotency.
   - Untyped boundaries: JSON/API payloads, DB columns/migrations/stored records, queues, caches, feature flags, cross-language consumers, and code three hops downstream.
   - If schemas, stored data, or wire formats change, also check [safe-migration](../safe-migration/SKILL.md).
4. **Separate confirmed risks from cleared checks.** Cite exact `file:line` for every risk with realistic likelihood and impact. Never fabricate callers or APIs.
5. **Prove the load-bearing fact with runnable code.** Write and run a small verification script or test against the real code and paste verbatim output. If you cannot prove it, mark it **UNPROVEN**.
6. For wide or high-stakes changes, consider running [arena](../arena/SKILL.md) or [interrogate](../interrogate/SKILL.md) so a second model probes independent failure paths.

## Reply

- **What changes** (including implicit effects).
- **Load-bearing safety fact** (ladder level reached + verbatim proof, or `UNPROVEN`).
- **Confirmed risks** (`file:line`, how it breaks, likelihood/impact, proof).
- **Cleared checks** (what you checked and ruled out).
- **Before merging** (the cheapest test or script that locks down the real risk).
