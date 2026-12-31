---
name: systematic-debugging
description: Reproduce, isolate and repair software defects using causal evidence and regression tests. Use for crashes, incorrect results, regressions, flaky tests, build/runtime errors, concurrency and performance anomalies, and suspected configuration issues; includes safe triage, hypothesis testing and fix verification.
---

# Systematic debugging

Find the earliest violated invariant and correct its cause. Do not start by guessing a patch, upgrading everything, suppressing errors or weakening tests. Keep the original failure observable and distinguish mitigation from confirmed repair.

## 1. Establish the failure signal

Record exact entry point, input, expected vs observed behavior, error/stack trace, revision and dirty state, environment/runtime, config names (no secrets), dependencies and recent changes. Define a measurable failure condition and impact. Preserve relevant logs or a sanitized reproduction before editing. For flaky failures record attempts, failure frequency, conditions, seed/timing and observations; one passing rerun does not establish a fix. For a live incident prioritize authorized containment and evidence preservation, then diagnose in a safe environment; do not run invasive probes on production without permission.

## 2. Reproduce and narrow

Reproduce through the relevant public entry point before reducing. Find the smallest input/setup that retains the same failure mechanism, not just a similar error string. Compare known-good input/revision/environment and vary one dimension at a time. Trace external dependencies, configuration, data, timing and version differences; use fixtures or synthetic data if access is constrained. If reproduction is blocked, record what is missing and run discriminating read-only checks, not speculative mutations. Protect unrelated user edits and avoid installing or changing dependencies without authorization.

## 3. Form and test hypotheses

Trace backward from symptom or forward from entry until the earliest observable deviation. Inspect control/data flow, state transitions, boundaries, inputs, ownership and error propagation. For each plausible hypothesis write a prediction, a disconfirming result, and the cheapest safe probe. Rank by evidence and cost; test one variable at a time. Use logs, breakpoints, assertions, focused tests, traces or profiling as appropriate. Keep temporary instrumentation bounded and sanitize logs. Record failed hypotheses so they are not repeated. Read [debugging playbook](references/debugging-playbook.md) for diagnostic patterns, regression design and escalation.

If several plausible causes remain, explicitly state uncertainty and choose a probe that separates them. Avoid confusing correlation with causation: a changed environment or restart may mask a defect. For performance issues measure baseline and representative workload before optimizing. For suspected security incidents route to the appropriate defensive incident process; preserve evidence.

## 4. Apply a minimal fix and regression check

Identify the boundary that owns the invariant. Prefer a small change that fixes all affected callers without unrelated refactoring. Where practical, add a regression test that fails on the original implementation and passes after the fix; ensure it fails for the intended reason. Test normal callers, nearby valid and invalid inputs, error paths and relevant supported platforms. For flaky/concurrent issues use a deterministic trigger or repeated controlled trials and report sample size. Do not alter expected outputs or skip failing tests merely to get green status. Remove temporary instrumentation, review diff and assess side effects/rollback. If only a workaround is possible, label it and retain a root-cause follow-up.

## 5. Verify and report

Run relevant focused tests and broader impacted checks within scope. Record exact command, environment, status, failures and limitations; distinguish not run from passed. Deliver reproduction, root cause and evidence, minimal changes, before/after validation, residual risk and next action. If access prevents a confirmed repair, deliver the most likely hypothesis and specific next probe instead of claiming resolution. Stop when acceptance criteria are met; do not expand into unrelated cleanup.
