# Research and design record

Research checkpoint 2026-12-29. HTTPS requests to the specification, GitHub, GitHub Raw and API, the Codex and Claude documentation, Codeberg, GitLab, jsDelivr, and the OpenAI evaluation article timed out in the available environment. The source list below is a verification queue. The installed Codex authoring guidance and validator were available locally. Current upstream claims and license versions require independent confirmation.

| Verification target | Source |
| --- | --- |
| Metadata and reference validator | [Agent Skills specification](https://agentskills.io/specification), [official repository](https://github.com/agentskills/agentskills) |
| Skill structure and authoring | [Anthropic Skills](https://github.com/anthropics/skills), [authoring guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), [OpenAI Skills](https://github.com/openai/skills), [Microsoft Skills](https://github.com/microsoft/skills) |
| Installation and discoverability | [Skills ecosystem](https://skills.sh/), [Codex](https://developers.openai.com/codex/skills), [Claude Code](https://code.claude.com/docs/en/skills) |
| Controlled outcome comparisons | [OpenAI evaluation guide](https://developers.openai.com/blog/eval-skills), [SkillsBench](https://arxiv.org/abs/2602.12670) |

The locally installed authoring guidance describes discovery metadata, concise execution instructions, and optional file-backed resources. PAS follows that structure. It uses a local semantic check for links and case coverage, with an available secondary metadata validator. Controlled baseline comparisons and fixed outcome rubrics are the project's evaluation design. Upstream methodology details remain to be rechecked.

Local README and manifest review at the following revisions identified useful optional workflows:

| Project | Observed interface | PAS decision |
| --- | --- | --- |
| [WikiDoctor](https://github.com/Reality361/WikiDoctor) `d0d708a` | `wikidoctor scan [directory]`, `check-links`, and `report` in v0.1.0. | Optional diagnostics for an existing installation. PAS maintenance works with file and link inspection alone. |
| [AgentBridge](https://github.com/Reality361/AgentBridge) `12ca0eb` | `agentbridge snapshot`, `handoff --target codex`, `verify`, and `resume` in v0.1.0. | Optional structured capture. PAS uses an ordinary evidence-linked handoff. |
| [Doc2Wiki](https://github.com/Reality361/Doc2Wiki) `c606ef2` | `doc2wiki --wiki PATH import SOURCE` and plan review, apply, and undo in v0.1.0. | Optional extraction tool. PAS separates conversion fidelity, reconciliation, and authorized application. |
| [SkillContract](https://github.com/Reality361/SkillContract) `bb321a0` | `skillcontract validate CONTRACT` and `demo CONTRACT` in v0.1.0. | Use observable preconditions and postconditions without requiring a runner. |
| [SkillDrift](https://github.com/Reality361/SkillDrift) `f63ae0f` | `python -m skilldrift` with `--skills` and `--format json` in v0.1.0. | Keep the initial validator focused on local structure and references. |

The five local snapshots lacked a top-level license file and a license declaration in their package manifests. Their interfaces were inspected, not executed. PAS did not include their code, tests, or skill prose. PyYAML is a separate development dependency, distributed under its upstream MIT terms. GitHub Actions use upstream actions by reference. Review versions and the corresponding licenses before vendoring or redistributing third-party material.
