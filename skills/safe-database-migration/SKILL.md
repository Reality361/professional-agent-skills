---
name: safe-database-migration
description: Review, rehearse, and verify database schema or data migrations with restore evidence, compatibility checks, and explicit go or stop criteria. Use before applying migrations or diagnosing a partially applied change.
---
# Safe database migration

1. Confirm the engine and version, exact target identity, deployment sequence, schema starting point, expected data transitions, and authorization. Identify DDL transaction behavior, lock exposure, compatibility with old and new app versions, and recovery limits. Consult [the rehearsal checklist](references/rehearsal.md) for backfills, mixed-version deployments, or recovery planning.
2. Define preconditions and postconditions before changing anything. Capture a bounded baseline for owned data, including stable identifiers or aggregate invariants suited to the migration. Verify a backup or snapshot by restoring it to a disposable target. Record freshness and recovery time. Use an authorized data copy or synthetic substitute and report differences from production.
3. Rehearse using the same migration runner and relevant engine behavior. Exercise partial failure or retry where practical. Check schema, data preservation, application reads and writes, and migration state. Set stop thresholds for lock time and failed invariants, with an owner and recovery method.
4. Apply only within the approved target and window. Before execution, recheck target identity, current revision, restore evidence, and stop criteria. On failure, inspect committed changes and migration metadata before retrying. A failed postcondition requires stopping dependent rollout and selecting a verified rollback or forward repair that accounts for writes since the baseline.
5. Report environment, migration revision, preconditions and postconditions with observed results, remaining uncertainty, and recovery status.
