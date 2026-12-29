# v0.1.0 release readiness

Status as of 2026-12-29: local release candidate. The [catalog](../README.md#skill-catalog) contains 12 independent skills. Evaluation materials include 48 activation prompts and 12 outcome cases. The project uses MIT for its own code and instructions. The [research record](research.md) describes optional local tools and the upstream verification queue.

| Gate | Evidence |
| --- | --- |
| Structure and references | Run `python tools/validate.py` from the repository root. A secondary check used the installed Codex authoring validator. |
| Deterministic behavior | Run `python -B -m unittest discover -s tests -v` from the repository root. |
| Manual copy | Single and selected copies preserved resources and rejected existing destinations. Tested both path layouts in temporary folders containing spaces and Unicode. This checked file behavior only. |
| Runnable example | The dataset fixture returns exit 1 and one cross-split key. The clean comparison returns exit 0. |
| Task outcome | One manual migration comparison scored 4/4 for both conditions. See the [retained responses and rubric](../evaluations/results/migration-smoke.md). |
| Model activation | Cases are prepared. Native host selection has yet to be measured. |
| Platform and upstream evidence | See [compatibility](compatibility.md). GitHub Actions execution and current upstream reference validation remain outstanding. |

Local checks ran on Windows 11 with PowerShell 7.7.0, Python 3.12.0, and PyYAML 6.0.5. The installed Codex CLI reported version 0.163.0.

The release workflow uses a Python development dependency, a local metadata and link check, and provider-independent tests. Installation does not require the validation package. The project has no GitHub publication, uploaded artifact, or remote release as of this checkpoint.

Suggested GitHub description:

> Engineering-grade Agent Skills for software development, knowledge engineering, and research. Portable workflows with reproducible checks.

Suggested topics: `agent-skills`, `ai-agents`, `developer-tools`, `software-engineering`, `knowledge-engineering`, `reproducibility`, `python`.

Before claiming host compatibility, verify the current specification, run its reference validator, confirm discovery paths in supported hosts, and run the CI matrix. Keep the next publication decision and open verification work in the [handoff](handoff.md).
