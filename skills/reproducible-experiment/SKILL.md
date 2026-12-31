---
name: reproducible-experiment
description: Plan, execute, document or reproduce computational experiments and benchmarks with controlled comparisons, provenance, fixed protocols, seeds, metrics, uncertainty, raw results and environment capture. Use for ML/research experiments, ablations, performance benchmarks, replication and drift investigations; not for a one-off informal run.
---

# Reproducible experiment

Design experiments that can answer the stated question and be rerun by another operator. A successful run is not evidence of a valid comparison. Separate protocol design, execution, analysis and reporting; never fabricate results or claim a rerun that did not occur.

## 1. Define the protocol before observing outcomes

State hypothesis, estimand or comparison, baseline/treatment, experimental unit, target population/workload, controlled variables, splits/randomization, primary metric and decision rule. Specify metric direction, aggregation level, practical tolerance, repeat count or justified stopping rule, and uncertainty method appropriate to independent units. For stochastic or paired comparisons use a planned seed/instance pairing where appropriate. Treat exploratory analyses as exploratory; do not tune the primary result after seeing test data. Record resource/time constraints and distinguish pilot from confirmatory run.

For ML, verify group/time split boundaries, train-only fitting and final holdout isolation (use dataset validation where appropriate). For system benchmarks, specify workload, warm-up, concurrency, hardware, measurement boundary, caching and external load. Avoid comparing unlike configurations or budgets without explicitly making those the treatment.

## 2. Freeze provenance and execution plan

Record code revision and dirty changes, data/config versions or permitted hashes, dependency lockfiles, runtime/OS/hardware, seeds and deterministic settings, commands and working directories, metric definitions and output layout. Capture only environment variable names or allowlisted non-secret values. Do not dump full environment, credential-bearing URLs or restricted data. Note nondeterministic GPU kernels, dependency drift, unavailable artifacts and external services/API/model versions. Preserve the exact protocol revision and separate per-run outputs; avoid overwriting prior results.

Use [experiment playbook](references/experiment-playbook.md) for a run manifest, comparison pitfalls, metrics and recovery. Keep artifacts addressable without requiring a specific experiment tracker. Use an existing project runner where possible.

## 3. Pilot, execute and monitor

Run a small authorized pilot to validate I/O, metrics, runtime, failure reporting and storage. Confirm baseline/treatment differ only in declared dimensions and use comparable inputs/budgets. Freeze or explicitly version the protocol after pilot; do not mix pilot and confirmatory runs silently. Execute only within approved resource, data and network limits. Record each attempt's condition, seed, actual config, start/end, status, output locator and deviations. Preserve failures and interrupted runs; retries must be traceable and must not selectively exclude inconvenient results. Avoid silently reusing stale cached outputs.

If execution is blocked, deliver a runnable protocol and label all results unverified. If interrupted, inspect existing outputs and run IDs before resuming. Do not launch expensive or external jobs without authorization.

## 4. Analyze saved outputs

Recompute metrics from retained outputs using the predeclared method. Report per-condition planned/completed/failed counts, effect size, distribution/variability and uncertainty with assumptions. Distinguish independent observations from correlated frames, repeated folds, paired runs or pseudoreplication. Report failure handling and missingness explicitly. For multiple comparisons, predeclare primary analysis and label secondary/exploratory tests; use an appropriate correction if making simultaneous inferential claims. Do not equate statistical significance with practical relevance or generalization.

## 5. Deliver and verify reproduction

Provide protocol, manifest, exact commands, raw artifact locators, analysis code or calculation method, results, deviations and limitations. If practical, perform an independent clean-environment rerun and compare to declared tolerance; report exact conditions and discrepancies. Otherwise label the experiment documented, executed, partially reproduced or not reproduced (with reasons), not automatically reproducible. A result may be repeatable on one machine yet fail under another environment; distinguish those claims.
