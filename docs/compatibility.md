# Compatibility

| Target | Evidence | Current status |
| --- | --- | --- |
| Agent Skills file format | Local structural checks and the installed Codex skill authoring validator. | Locally checked subset. Current upstream specification and reference validator require confirmation. |
| Codex | Local Codex CLI is installed. Recommended scope paths and invocation are in the installation guide. | Manual copy workflow tested on Windows. Host automatic discovery and activation remain unverified. |
| Claude Code | Conventional project and user paths and invocation are in the installation guide. | Instructions provisional. CLI and current documentation were unavailable for verification. |
| Other or local hosts | Each skill has a self-contained entrypoint with relative resources. | Explicit reading is possible wherever the host grants file access. Discovery depends on the host. |
| Windows | Local validation, test suite, and fixture runs. | See the [release report](release-v0.1.0.md) for the recorded environment. |
| Linux and macOS | Configured in the GitHub Actions matrix. | CI execution pending. |

Installation paths and invocation can change by host version. Start with the [Codex skills guide](https://developers.openai.com/codex/skills) or the [Claude Code skills guide](https://code.claude.com/docs/en/skills) when verifying a deployment. An installed CLI version is environment evidence. It says nothing about whether an agent selected a skill for a task.
