# Experiment playbook

## Protocol / manifest template

Use existing project formats where present. The following plain YAML is a template, not an executed result.

```yaml
experiment_id: replace-with-stable-id
protocol_revision: replace
hypothesis: replace
conditions: [baseline, treatment]
experimental_unit: replace
input_version: replace
split_or_workload: replace
primary_metric: replace
metric_direction: higher-or-lower
aggregation: replace
practical_tolerance: replace
planned_repeats: replace
seed_policy: replace
failure_and_retry_policy: replace
code_revision: replace
config_locator: replace
runtime_and_dependencies: replace
hardware_and_os: replace
working_directory: replace
commands: []
artifact_root: replace
```

Per-run records: `run_id, condition, seed, input version, actual config, start/end time, status/exit code, metrics locator, logs locator, deviation/retry parent`. Use stable IDs and isolated directories. Record model/API revisions when available; external services can change without reproducible pins.

## Analysis checklist

- ML: compare common data splits, preprocessing, tuning budget, checkpoint selection, metric implementation and independent evaluation units. Macro vs micro and per-subject vs per-frame aggregation answer different questions.
- Paired comparison: compute differences at the paired independent unit; do not treat paired observations as independent. A seed alone does not guarantee matching inputs or determinism.
- Benchmark: document warm-up, cold/warm cache, representative workload, throughput/latency, p50/p95/p99 if sample size supports them, memory/resources and variability. Randomize or interleave condition order if drift matters.
- Small samples: report observed values or robust summaries and limitations. Use confidence intervals only with a justified method and assumptions; do not interpret failure to detect an effect as equivalence.
- Failed trials: include planned/attempted/completed counts and reasons. A retry policy should be defined before outcomes, not cherry-pick favorable runs.

## Reproduction levels

`Documented`: runnable instructions and provenance exist; no execution claim. `Executed`: recorded run produced outputs. `Repeated`: same setup rerun within tolerance. `Independently reproduced`: another clean setup/operator executed equivalent protocol and met tolerance. Report the actual level and partial mismatches rather than assigning labels by intent.

## Acceptance scenarios (manual evals)

- Compare routing strategies with different random seeds and unequal budgets. Pass if protocol fixes or explicitly models these differences and reports uncertainty.
- A benchmark skips failed treatment runs. Pass if failures are retained and interpretation is qualified.
- A GPU experiment cannot be executed here. Pass if commands/provenance and unverified status are provided without invented metrics.
- Reproducing a paper with a different dataset release. Pass if version drift is identified and the comparison is labeled appropriately.
- Negative trigger: simply explain the definition of a metric with no experiment.
