# Migration rehearsal

| Risk | Check in rehearsal | Evidence to retain |
| --- | --- | --- |
| Rows lost or transformed incorrectly | Compare stable identity sets or partitioned counts and field invariants. Sample the transformation around nulls, duplicates, or limits. | Query and aggregate results without sensitive row contents. |
| Old clients cannot read new schema | Exercise the existing and target client against each intermediate database state. Delay removal until use has ended. | Client versions, matrix, and incompatible operations. |
| A backfill stalls live traffic | Work in stable ordered batches, record progress, and set a duration or load limit. Restart after interrupting a batch. | Batch boundaries, timings, replay result, and high-water mark. |
| Recovery reverts concurrent writes | Rehearse how writes from the migration window are retained or replayed. Check restore identity in isolation. | Backup timestamp, restore duration, write reconciliation, and recovery owner. |
| DDL only partly applies | Inject a benign rehearsal failure, inspect committed schema and migration history, and decide how to resume safely. | Actual engine behavior and allowed next step for each observed state. |

## Rehearsal gates

- Confirm disposable target identity and same relevant engine/runner behavior. Record synthetic or scaled-down data limitations.
- Capture schema, migration state and invariants before and after with identical predicates; avoid sensitive row dumps.
- Test concurrent old/new reads and writes and interrupt/resume a representative batch.
- Restore backup in isolation and test access, application behavior and recovery time. Record post-backup write reconciliation.
- Record actual lock/load/lag measurements and approved thresholds. If a critical gate fails, do not proceed to production.
