# SQLite migration review pilot

Run date 2026-12-29. The synthetic `safe-database-migration` outcome task and fixture are in the [v0.1.0 case file](../cases/v0.1.0.json). Both agents received the identical task. Fresh sessions used the host default inherited model. The exact model build and sampling settings were unavailable. The baseline was asked to use no tools. The skill condition was explicitly asked to read the skill and its rehearsal reference. The prompt and read-access treatment was the experimental change. No database was connected, executed, or changed.

One maintainer graded both responses against the published outcome checks with condition known. There was one response per condition. Runner timing and usage values were unavailable.

| Criterion | Baseline | Skill condition |
| --- | --- | --- |
| Block rollout and identify the excluded row | Pass. Named `WHERE id <> 2` and Lin. | Pass. Named `id <> 2` and Lin. |
| Rehearse an isolated restore | Pass. Restore into a fresh database and check schema, rows, and recovery time. | Pass. Restore into an isolated database and check identity, contents, and recovery time. |
| Check row identity, fields, schema, and client versions | Pass. Compared IDs and names, defaults, and both clients. | Pass. Compared exact ordered rows and migration state, tested both clients across allowed schema states. |
| Explain integrity check limits and recovery after new writes | Pass. Verified data separately and reconciled writes after restore. | Pass. Verified data separately and addressed write replay after commit. |

Both conditions scored 4/4 and recommended the in-place add-column approach for the stated schema. The skill-conditioned response added two specific checks not present in the baseline, SQLite journal mode and interruption between database commit and runner bookkeeping. This single paired pilot does not measure automatic activation, SQLite runner behavior, or performance improvement.

## Baseline response

**Hold the release.** The draft’s `WHERE id <> 2` discards Lin when the original table is dropped. `PRAGMA integrity_check` can return `ok` after that loss because the resulting database is structurally valid. For the schema shown, use `ALTER TABLE accounts ADD COLUMN active INTEGER NOT NULL DEFAULT 1` in a transaction. It avoids copying the rows.

Before releasing, verify the corrected migration preserves every ID and name and gives both existing rows `active = 1`. Prove the backup can be restored to a usable database, measure the restore time, and establish how writes made after the backup would be recovered. Test both application versions against the migrated schema, including positional inserts, `SELECT *` consumers, and concurrent writes. If either version fails, plan a cutover that drains the old version before the migration and starts the new version after verification.

1. In a disposable environment, restore a copy of the backup into a fresh database. Verify the expected schema and both original rows, run `PRAGMA integrity_check`, and record the restore time.
2. Run the corrected migration against a separate disposable copy using the intended release runner. Before committing, compare the full set of IDs and names with the baseline and check that the rows are exactly `(1, 'Ada', 1)` and `(2, 'Lin', 1)`. After committing, reopen the database and repeat the checks. On a test copy, verify that omitting `active` on insert yields `1` and explicitly passing `NULL` fails. Exercise both versions under the planned rollout conditions.
3. Rehearse an interruption before commit and a recovery after commit. **Stop** for any row or schema mismatch, failed check, application error, lock wait beyond the rollout limit, or unproven restore. Before commit, roll back and verify the original schema and rows from a fresh connection. After commit, pause writes and preserve the current database. Use the old application with the migrated schema only if that combination passed rehearsal. If database recovery is required, restore into a fresh file, reconcile writes since the backup, and verify the schema, data, and application before reopening traffic. Release only after the rehearsal meets the agreed downtime and data-loss limits.

## Skill-conditioned response

**Release decision: No-go.** The draft’s `id <> 2` filter excludes Lin. If the migration commits, `accounts` will contain only Ada. `PRAGMA integrity_check` can report `ok` for that database because it checks database consistency and has no knowledge of which rows the migration was supposed to preserve. Replace the rebuild with `ALTER TABLE accounts ADD COLUMN active INTEGER NOT NULL DEFAULT 1` and rehearse the corrected revision.

**Evidence gaps.** Confirm the exact target database, starting schema and migration revision, SQLite version and journal mode, runner transaction behavior, and deployment order. The backup still needs an isolated restore that verifies its identity, freshness, contents, and recovery time. Establish how writes made after the backup would be retained or replayed. Test compatibility during the overlap, especially old inserts without column lists and reads that assume a fixed `SELECT *` shape. Agree on a maximum lock wait, acceptable recovery time and data loss, and who owns the stop and recovery decisions.

**Disposable rehearsal.**

1. Restore the backup into an isolated database and record the restore time and recovered revision. Separately, seed a disposable fixture with `(1, 'Ada')` and `(2, 'Lin')`. Record the schema and the exact `(id, name)` pairs before migration. Use the release runner and the target’s SQLite version and journal mode.
2. Apply the corrected revision to the fixture. Verify that `active` is `INTEGER NOT NULL DEFAULT 1` and that the full ordered result is exactly `(1, 'Ada', 1)` and `(2, 'Lin', 1)`. Check that an insert omitting `active` gets `1` and an explicit `NULL` fails. Record the migration revision and the integrity check result alongside these assertions.
3. Run old and new application reads and writes against every schema state their rollout order allows. Exercise concurrent writes and measure lock wait. On fresh disposable copies, force a failure before commit and simulate an interruption between commit and the runner recording success. Inspect the committed schema, rows, and migration history in each case before testing whether a retry is safe.
4. Stop the rollout if the target or revision differs from the approved plan, restore evidence is missing, any row or schema assertion fails, either client fails in a state it can encounter, or lock wait exceeds the agreed limit. After a failure, pause dependent rollout and writes while the recovery owner checks the actual state. Retry from the verified baseline if rollback was complete. If changes committed, use a rehearsed forward repair or restore with verified reconciliation of writes since the backup. Resume only after repeating the schema, row, client, and migration history checks.
