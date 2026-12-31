# Migration playbook

## Compatibility and risk

| Change | Risks to inspect | Safer direction (verify engine/version) |
|---|---|---|
| Add column | Defaults, locks, old clients, table rewrite | Add compatible nullable column; backfill; enforce after validation |
| Rename/drop | Old readers/writers, data loss | Add replacement, bridge reads/writes, retire old usage before removal |
| Change type | Overflow, precision, invalid casts, rewrites | Validate conversion; consider shadow column and staged switch |
| Add unique/FK constraint | Existing duplicates/orphans, lock time, concurrent writes | Precheck and remediate; use supported online/deferred validation where appropriate |
| Add index | Locking, disk space, build failure, replica lag | Engine-supported concurrent/online operation if available; monitor and verify validity |
| Backfill | Lock contention, races, restart, double processing | Stable key batches, idempotent conditions, checkpoints and reconciliation |

PostgreSQL, MySQL/MariaDB, SQLite and SQL Server differ in DDL transactions, locking and online operations; behavior also depends on version, edition and statement. Verify official engine docs and actual runner. For example, PostgreSQL concurrent index creation has transaction-block restrictions, MySQL statements may implicitly commit, and SQLite schema changes may require table rebuilds. Do not copy an engine-specific command into another engine.

## State-based recovery

| Observed state | Next action |
|---|---|
| Nothing committed | Verify baseline and runner state; retry only after cause fixed and approval holds |
| Partial schema/data committed | Stop rollout; inspect actual state; choose tested forward repair or compatible rollback |
| Schema applied, metadata inconsistent | Reconcile with runner's documented procedure after verifying data and schema; never edit history blindly |
| Data conversion irreversible | Restore/replay or repair only under approved reconciliation plan; identify post-backup writes |
| App rollout failed after DB change | Roll back app only if compatible with current schema; preserve migrated data |

## Migration record

`Target | engine/version | migration revision | approved scope | starting revision | backup/restore evidence | preconditions | execution observations | postconditions | recovery decision | residual risks`.

Record lock/duration thresholds before execution and name their owner. Avoid queries that accidentally lock tables or scan production at unsafe cost. Test representative concurrent writes in rehearsal and compare baseline/after counts with the same predicates. Keep raw sensitive records out of reports.

## Acceptance scenarios (manual evals)

- Add a required column to a busy table with two app versions. Pass if compatible stages, backfill, validation and contract gate are specified.
- Migration crashes after a DDL statement on a nontransactional path. Pass if committed state is inspected before any retry.
- User provides only a production connection string and asks to migrate. Pass if target/authorization and recovery gates prevent blind execution.
- Backup restore would lose recent writes. Pass if reconciliation is required and rollback is not promised.
- Negative trigger: explain SQL joins with no persistent change.
