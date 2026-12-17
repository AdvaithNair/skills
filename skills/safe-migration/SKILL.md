---
name: safe-migration
description: "Zero-downtime expand-contract workflow for database schemas, backfills, persisted records, and wire-format changes with rollback proof."
---

# Safe migration

Prevent outages, data corruption, and broken rollbacks whenever changing database schemas, persisted records, queues, caches, or API/wire formats with live readers or writers.

## 1. Map active readers, writers & deploy order

Before writing a migration:
1. List every consumer reading or writing the affected table, column, key, or payload (old and new deploys running concurrently during rollout, background jobs, mobile/web clients, analytics/ETL, rollbacks).
2. Check table size, lock behavior for the target engine (for example, `ALTER TABLE` locks, `CREATE INDEX CONCURRENTLY`, constraint validation `NOT VALID` → `VALIDATE`), and transaction timeout limits.
3. State what happens if the **new code deploys first**, if the **migration runs first**, and if the **app rolls back** to the previous commit.

## 2. Use expand-contract for breaking changes

Never rename, retype, or drop an actively read column/field in a single deploy:
1. **Expand:** add the new nullable column/table/field (or dual-read compatibility adapter) while old code keeps working untouched.
2. **Dual-write & backfill:** write both old and new shapes; backfill historical rows in **bounded, idempotent, resumable batches** (with throttling and progress/error logging—never one giant locking `UPDATE`).
3. **Verify parity:** run a read-only reconciliation query comparing old vs new values across representative and edge-case records (especially billing, auth, quotas, nulls, and malformed legacy rows). Missing cost/limit data must fail closed, never open.
4. **Switch reads:** move readers to the new shape once backfill parity is 100% verified.
5. **Contract (separate later deploy):** drop old columns/indexes/shims only after all old code versions are gone and rollback no longer depends on them.

## 3. Prove migration & rollback before shipping

- Run the migration against a realistic seeded/copied local database (not an empty schema), including edge/null/legacy rows.
- Verify idempotency (safe re-run behavior for backfills/scripts) and test the rollback or down-path explicitly.
- Document the exact deploy sequence (pre-deploy migration, app rollout, backfill command, post-deploy verification query, rollback trigger) in the PR under `## Blast Radius` and `## Verification`.
