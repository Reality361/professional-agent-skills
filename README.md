# Professional Agent Skills

Professional Agent Skills (PAS) packages engineering workflows as portable, independently installable [Agent Skills](https://agentskills.io/specification). Each skill gives an agent a decision path and observable completion criteria for work that benefits from repeatable professional practice.

![PAS architecture showing three skill families and the evaluation suite](docs/images/pas-architecture.png)

## Skill catalog

| Area | Skill | Use it to |
| --- | --- | --- |
| Software | [systematic-debugging](skills/systematic-debugging/SKILL.md) | Isolate a regression and verify the fix at the failing entry point. |
| Software | [architecture-review](skills/architecture-review/SKILL.md) | Trace critical behavior and rank evidence-backed design findings. |
| Software | [codebase-onboarding](skills/codebase-onboarding/SKILL.md) | Find the entry point, first change, and test command in an unfamiliar repository. |
| Software | [git-safe-workflow](skills/git-safe-workflow/SKILL.md) | Make scoped Git changes while preserving other staged and unstaged work. |
| Software | [cross-platform-shell](skills/cross-platform-shell/SKILL.md) | Verify quoting, exit codes, paths, and encodings across shells. |
| Software | [safe-database-migration](skills/safe-database-migration/SKILL.md) | Rehearse restores, check preservation, and decide when to stop or proceed. |
| Knowledge | [knowledge-ingestion](skills/knowledge-ingestion/SKILL.md) | Import authorized evidence with provenance and fidelity checks. |
| Knowledge | [knowledge-maintenance](skills/knowledge-maintenance/SKILL.md) | Diagnose broken navigation, stale claims, and reconciliation candidates. |
| Knowledge | [context-handoff](skills/context-handoff/SKILL.md) | Transfer verified work and a runnable next step. |
| Knowledge | [source-verification](skills/source-verification/SKILL.md) | Verify versioned claims against authoritative evidence. |
| Research | [reproducible-experiment](skills/reproducible-experiment/SKILL.md) | Specify a controlled comparison and retain the artifacts for a rerun. |
| Research | [dataset-validation](skills/dataset-validation/SKILL.md) | Audit dataset constraints and check split leakage with single or composite identifiers. |

## Install and use

Copy each selected skill directory into a discovery location supported by your host. Keep its internal resource paths intact. The [installation guide](docs/installation.md) covers one skill, selected skills, repository and user scope, and explicit loading. Check the [compatibility matrix](docs/compatibility.md) for the evidence behind each host and platform.

Example requests:

- “The CLI began dropping parameters after the last release. Reproduce the failure and verify the smallest fix.”
- “Review this migration and define a rehearsal, restore check, and stop criteria.”
- “Check train and test for subject overlap. Report counts without listing subject identifiers.”

The dataset skill includes two standalone Python checkers for exact CSV identifiers. Run the single-key example from the repository root:

```sh
python skills/dataset-validation/scripts/check_split_overlap.py --key subject evaluations/fixtures/dataset/train.csv evaluations/fixtures/dataset/test.csv
```

The synthetic example returns exit status 1 and one shared key. Status 0 means no exact key overlap on valid inputs. Status 2 indicates invalid input or a read failure. The helper reads UTF-8 CSVs, optionally with a BOM, and holds each split's distinct keys in memory. It reports counts by argument order and leaves inputs untouched. Exact matching covers only the specified identifiers. Inspect temporal leakage and upstream transformations separately.

![Abbreviated output from the synthetic CSV example showing one shared subject identifier and exit status 1](docs/images/dataset-overlap-example.png)

When subject IDs are local to each site, use the composite identity:

~~~sh
python skills/dataset-validation/scripts/check_composite_overlap.py --key site --key subject evaluations/fixtures/dataset/train.csv evaluations/fixtures/dataset/test.csv
~~~

The same subject value occurs at different sites in this fixture, so the composite check finds zero shared keys and exits with status 0. Choose key columns according to how entities are identified in the dataset. See the [dataset validation playbook](skills/dataset-validation/references/validation-playbook.md) for the checkers' limits and other leakage checks.

## Development and evidence

PAS uses ordinary Markdown, standard metadata, and optional per-skill resources. The validation tool requires Python 3.11+ and PyYAML. Both CSV checkers and their bundled tests use the standard library.

```sh
python -m pip install -r requirements-dev.txt
python tools/validate.py
python -B -m unittest discover -s tests -v
python -B -m unittest discover -s skills/dataset-validation/scripts -v
```

The [evaluation protocol](docs/evaluation-methodology.md) defines structure, deterministic tests, activation trials, controlled task outcomes, and regression checks. The [v0.1.0 report](docs/release-v0.1.0.md) records observed results and outstanding evidence. Runtime selection and cross-host behavior require separate trials.

See [contributing](CONTRIBUTING.md), [security](SECURITY.md), and the [roadmap](docs/roadmap.md). PAS is distributed under the [MIT License](LICENSE).
