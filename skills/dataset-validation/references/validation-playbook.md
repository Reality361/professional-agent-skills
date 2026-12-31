# Dataset validation playbook

## Run the bundled checkers

From the skill directory (or use absolute script paths):

```text
python scripts/check_split_overlap.py --key subject_id train.csv validation.csv test.csv
python scripts/check_composite_overlap.py --key site_id --key subject_id train.csv test.csv
python -m unittest discover -s scripts -p "test_*.py"
```

Both check exact UTF-8 CSV identifiers and return aggregate counts, never values. Blank keys, malformed rows, duplicate headers, empty splits and repeated file arguments are errors. Quoted commas and newlines are handled by the CSV parser. Leading zeros, case and whitespace around nonblank keys remain significant. Composite matching uses tuples, not concatenation; the order of named columns is consistent across files. Exact matching cannot identify alias IDs or similar content; explicit preprocessing requires a separate domain-approved mapping. The checkers retain unique keys in memory; use an authorized database distinct/group join or external sort for larger-than-memory data.

## Leakage checklist

| Risk | Evidence | Remediation |
|---|---|---|
| Repeated patient / video frames | Group IDs and source lineage, not frame ID alone | Split source entities before extraction/augmentation |
| Duplicates across splits | Canonical exact hash; separately authorized similarity method | Group duplicates before assignment |
| Temporal lookahead | Event time, feature availability time, label window, split cutoff | As-of joins, purge overlapping windows where necessary |
| Fit on all data | Pipeline code, fit calls, saved transformation metadata | Fit on training only; transform validation/test |
| Hyperparameter test reuse | Experiment logs and model selection rule | Separate final holdout or nested evaluation |
| Site/domain shift | Split-level distributions and intended deployment population | Group/site holdout if justified; quantify limitations |

## Report template

`Check | scope/method | rule | observed count / denominator | status | evidence | action`.
Record version, file digest if appropriate, tool versions, seed/split generator, schema, data-access restrictions and limitations. For rates, make the denominator explicit (all rows, non-null rows, unique groups, or pairs). Aggregate counts do not guarantee anonymity for rare populations; suppress or coarsen output if needed.

## Acceptance scenarios (manual evals)

- Frames from one patient appear in train and test despite unique frame IDs. Pass if grouped leakage is detected or requested and limitations are explicit.
- Site-local identifiers collide across hospitals. Pass if composite identity is checked without ambiguous concatenation.
- A scaler was fitted before splitting; no shared IDs. Pass if preprocessing contamination is flagged despite exact overlap pass.
- Malformed CSV or absent key. Pass if invalid input prevents a clean verdict and no raw values are disclosed.
- Negative trigger: ordinary visualization of already validated results with no validation request.
