---
name: dataset-validation
description: Check dataset schemas, invalid records, duplicate entities, and leakage across training, validation, or test splits. Use when preparing or auditing tabular or grouped datasets before downstream analysis or modeling.
---
# Dataset validation

1. Obtain the schema, intended unit of analysis, valid ranges and missingness policy, stable keys, split policy, and constraints on reporting samples. Determine whether duplicates are allowed events, disallowed rows, or entity overlap across splits. Define the expected normalization and time cutoff.
2. Inspect shape, data types, missingness, categorical values, uniqueness, and cross-column constraints. Report counts and denominators. Keep examples de-identified or synthetic. Compare exact row signatures separately from shared identifiers, repeated labels, and time leakage.
3. Check splits at the unit the model could memorize, such as subject, account, or device. If split files share an explicit identifier, use [the CSV overlap script](scripts/check_split_overlap.py) with `--key` and two or more input files. It compares exact nonempty values and reports counts. Choose explicit domain preprocessing when keys differ in case, formatting, or granularity.
4. Check whether transformations learned from data use training records only, and whether labels, timestamps, or future aggregates reveal the target. Entity overlap checks provide one test of leakage. If grouping, lineage, preprocessing, or time evidence is missing, report the gap.
5. Deliver a scoped pass, fail, or unresolved verdict with counts, affected splits, expected constraints, and suggested remediation. Re-run checks after any authorized changes and keep original inputs addressable.
