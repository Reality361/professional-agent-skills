---
name: safe-database-migration
description: Plan, rehearse, review or execute authorized database schema and data migrations safely. Use for DDL, backfills, constraints, index changes, mixed-version deployments, migration failures, rollback or forward repair involving persistent data, production or staging databases, and migration runners.
---

# Safe database migration

Protect data integrity, availability and recoverability. A migration runner reporting success is not sufficient; verify schema, data and application behavior. Default to planning/read-only inspection until the specific target and mutation are authorized. Never infer production authorization from development access.

## 1. Identify target and migration contract

Confirm engine/version, database/cluster identity, environment, migration runner and current revision, schema baseline, deployment topology, old/new application versions, data volume/traffic, authorization and maintenance window. Check server identity through a safe query and independently compare it with the approved target; a connection string or database name alone is insufficient. Avoid logging credentials or sensitive rows. If target cannot be confidently identified, do not execute.

Define preconditions, postconditions, ownership, downtime/lock budget, recovery point and recovery time objectives, abort thresholds and who can authorize continuation. Check engine/version-specific DDL transactionality, implicit commits, table rewrite/lock behavior and replication effects from authoritative docs or rehearsal; do not assume transactional DDL across engines.

## 2. Design the smallest compatible transition

Choose additive changes first where mixed versions operate: expand schema, deploy compatible readers/writers, backfill, validate, switch traffic/read path, then contract only after old clients are retired. Specify each intermediate state, backward/forward compatibility, dual-write or reconciliation semantics, and deployment dependencies. For data transformations define null/default semantics, uniqueness, referential constraints, conversion loss and conflict policy. For large backfills use stable resumable batches, idempotent predicates and progress tracking; account for concurrent writes, not only initial rows.

Use [migration rehearsal](references/rehearsal.md) and [migration playbook](references/migration-playbook.md) to design tests, select recovery options and consider engine-specific constraints. Prefer a small reversible change over destructive rename/drop/type conversion when feasible. Do not promise rollback where data or intervening writes would be lost.

## 3. Capture and rehearse

Record schema/migration metadata and bounded data invariants (stable IDs, partition counts, nulls, uniqueness, foreign keys, domain aggregates). Create a permitted backup/snapshot and verify recovery by restoring into an isolated disposable target; capture timestamp, restore duration and limitations. A backup that has never been restored is not verified recovery. Use authorized representative data or synthetic substitutes; document scale and concurrency gaps.

Run the same migration runner/engine/version where possible. Exercise old/new application reads and writes, constraints, partial failures, retry, backfill interruption and rollback/forward repair. Measure duration, locks, load and replication lag against declared limits. Check schema and migration history independently. If rehearsal or restore is unavailable, deliver a plan and flag the execution gate; do not claim safety.

## 4. Apply only within the approved scope

Recheck target, starting revision, baseline, backup evidence, stop thresholds, active transactions and deployment readiness. Apply in the planned order; monitor locks, failures, latency, replication and invariants as applicable. Pause on threshold violation or unexpected revision/target. Do not automatically retry a migration with unknown committed state; inspect schema, metadata and data first. Stop dependent rollout when postconditions fail. Select a verified recovery path that reconciles writes since the baseline, with the authorized owner; never blindly drop data or restore over a live target.

## 5. Verify and report

Validate schema, data preservation/transformation, application behavior, migration metadata and operational signals. Report target (non-secret identity), revision, baseline and postconditions, execution/rehearsal status, evidence, deviations, residual risks and recovery status. For a plan-only request provide gated steps and explicitly label unexecuted commands. Keep rollback/forward-repair instructions tied to the actual state and engine behavior.
