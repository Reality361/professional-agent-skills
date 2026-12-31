---
name: dataset-validation
description: Audit datasets and data splits for schema violations, missingness, malformed records, duplicate rows or entities, train/test leakage, temporal leakage, distribution drift and preprocessing contamination. Use before analysis, model training, evaluation or dataset release, including grouped medical and longitudinal data.
---

# Dataset validation

Validate data fitness against an explicit contract. A clean identifier-overlap check is not proof that a dataset is leakage-free. Default to read-only checks; never publish raw examples or modify data without authorization.

## 1. Establish the contract and privacy boundary

Identify source/version, files/tables, format, unit of observation, unit of independence (e.g. patient vs visit vs frame), intended use, key fields, relationships, split design and acceptable missingness/duplicates. Capture types, ranges, units, allowed categories, time cutoff and cross-field rules. Identify restricted fields and allowable reporting granularity. For sensitive data use synthetic or authorized de-identified inputs; do not reveal identifiers, rare records or private values.

Separate hard constraints (must hold), warning thresholds (derived from intended use), and unknowns. Do not infer missing-value codes, normalization or deduplication rules solely from frequency. Preserve originals and identify input fingerprints/version if appropriate.

## 2. Inspect structure, quality and identity

Check file readability, schema/column uniqueness, row width, encoding, parsing errors, type conversion, null/blank/sentinel distinctions, valid ranges, categories, cross-field invariants, referential integrity and duplicate keys. Report counts, denominators, percentages and affected split/table, not only sample rows. Distinguish exact duplicate rows, conflicting rows with the same key, repeated legitimate events, and near-duplicates. Compare numeric distributions and category/missingness rates across splits; use domain thresholds, not arbitrary drift labels.

Choose scalable scans or database queries for large inputs. Clearly distinguish full scan, sampled inspection and metadata-only checks. Sampling cannot certify absence of rare errors. Stop or report unresolved if parsing is unreliable; do not silently drop malformed records.

## 3. Validate leakage and evaluation design

Check the strongest unit a model may memorize: person/account/device/study/source video/site or group, including identifiers transformed across systems. Check identical rows or content hashes, near-duplicate images/text, augmentation lineage, derived samples, repeated longitudinal records, overlapping windows and source overlap separately. Define normalization and grouping from domain evidence; avoid merging distinct entities by accidental case or numeric coercion.

For CSV splits with an explicit single exact key, run the existing [overlap checker](scripts/check_split_overlap.py). It reports aggregate counts and returns 0 for no overlap, 1 for overlap, 2 for invalid input. For composite identifiers use the [composite checker](scripts/check_composite_overlap.py), or domain-specific logic for hierarchical/fuzzy matching. Read [validation playbook](references/validation-playbook.md) for commands, temporal and preprocessing checks.

Confirm train-only fitting of normalization, imputation, encoding, feature selection, augmentation parameters, resampling and other learned transforms; inspect split code, lineage and artifacts. For time-based evaluation compare event, availability and prediction times; guard against future-derived features and label lookahead. Check validation/test reuse for tuning. Report what cannot be checked with provided data.

## 4. Report, remediate and revalidate

Classify each check as pass, fail, warning, not applicable or unresolved, with method, scope, count/denominator, evidence and rationale. Overall verdict is fail for violated blocking constraints; unresolved for missing critical evidence, otherwise pass for the explicitly checked scope (with warnings as needed). Propose minimal fixes (group-aware split, contract correction, train-only fit, quarantine) without silently deleting or moving records. Preserve an auditable mapping and reproducible split seed where appropriate. Re-run the identical checks after authorized remediation and compare results.

Deliver a dataset/version summary, validation contract, check results, leakage assessment, remediation priorities and limitations. Never claim model validity merely from data validation.
