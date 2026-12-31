# Maintainer handoff

The current tree contains 12 portable skills with expanded workflows and reference playbooks. See the [changelog](../CHANGELOG.md#unreleased) for the expansion, the [initial release report](release-v0.1.0.md) for historical validation, and the [roadmap](roadmap.md) for open work.

From the repository root, run the setup and validation commands in the [README](../README.md). Check that each skill has four activation prompts and one outcome fixture. The dataset case has runnable CSV fixtures, and the remaining fixtures are in the [case file](../evaluations/cases/v0.1.0.json).

Once public upstream sources are reachable, begin with the verification queue in the [research record](research.md). Record source revisions, test manual installation in Codex and Claude Code, then run activation trials in fresh sessions. Keep published artifacts free of user paths, credentials, private logs, and restricted data.
