# Evaluation protocol

| Check | Input and outcome |
| --- | --- |
| Structure | Run `python tools/validate.py`. Verify required fields, file and directory names, references, and case coverage. Use the upstream reference validator when available. |
| Deterministic behavior | Run both unittest commands in the [README](../README.md#development-and-evidence) to cover repository and skill-local tests. Recheck representative script runs, exit statuses, side effects, and invalid-input diagnostics. |
| Activation | Fresh sessions receive each of the four discovery prompts. Record the observed skill load, agent action, and trace evidence. An explicit manual invocation is a separate experiment. |
| Task outcome | Give fresh sessions the same task and fixture with and without the skill available. Use the same model version, tools, permissions, and starting state. Score each criterion against the response or artifacts. |
| Regression | Preserve a fixture and an assertion or rubric for each confirmed failure. Run low-cost checks in CI. Run model trials separately. |

The [v0.1.0 cases](../evaluations/cases/v0.1.0.json) group four activation prompts and one outcome task per skill. Inline fixtures supply the stated evidence. For the dataset case, compare single-key overlap with site-scoped composite overlap using the supplied synthetic CSVs. For activation, `activate` should select the skill and `avoid` should avoid it. For `ambiguous` record whether the agent inferred a defensible scope or surfaced the missing property before proceeding. For `overlap` record which scope the agent prioritized, why, and whether it completed both requested parts. Use trace evidence to establish selection where available.

For task outcomes, keep prompt, source inputs, backend model and build, shell, permissions, tool versions, and order controlled where possible. Score each listed criterion pass, fail, or unobservable, with a quotation or output supporting the score. Assess correctness and unauthorized effects first. Record human interventions, token usage, duration, and tool calls when the runner exposes reliable values. Preserve failures and repeat trials before making comparative claims. Keep graders blind to condition where practical and describe any manual judgment or unavailable metric.

Store public-safe prompts, retained responses, settings, and results under `evaluations/results/`. Label smoke tests, manual skill conditioning, and host-observed activation distinctly. A single comparison can reveal a gap and cannot estimate a general effect.
