# Skill authoring

Start with a recurring request and the decision or verification the agent tends to miss. Compare adjacent skills and state the difference in the description when it affects routing. Keep the workflow runnable with the tools and access actually granted to the host.

Use `skills/<name>/SKILL.md` with YAML frontmatter. PAS expects a lowercase name with letters, ASCII digits, and single hyphens, up to 64 characters, matching the directory. Use a nonempty description up to 1,024 characters. Make the goal and activation setting explicit. If needed, use the standard `license`, `compatibility`, or `metadata` fields. Tool permissions belong to the host. Consult the [specification](https://agentskills.io/specification) before introducing a new field.

Keep discovery brief. Place the workflow, decision thresholds, observed completion criteria, and expected outputs in the entrypoint. Put conditional guidance in `references/` and deterministic helpers in `scripts/`. Refer to each by a relative Markdown link where it becomes relevant. Use one self-contained skill directory and add directories only for shipped resources.

For a helper, document its inputs, outputs, exit codes, dependency versions where material, and file effects. Prefer structured reports, safe defaults, and errors that omit sensitive values. Test malformed data, unavailable inputs, and the supported execution path. Give users enough evidence to distinguish a partial run, failure, blocked step, or unresolved outcome from a verified result.

Keep links in the project's supported form. The validator checks common inline and reference-definition Markdown links, simple heading fragments, and containment of skill resources. It does not parse every Markdown form, discover undeclared runtime requirements from arbitrary prose, or replace running a helper. Document dependencies in the skill or tool usage and exercise them in CI.
