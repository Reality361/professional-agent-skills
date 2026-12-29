# Manual installation

Run the commands from the root of a local PAS copy with Python 3.11 or later. Select and inspect each skill, including its bundled scripts. Copy the whole directory so its relative resource paths stay valid.

## Choose the destination

| Host | Repository scope | User scope |
| --- | --- | --- |
| Codex | `<target-repo>/.agents/skills` | `~/.agents/skills` |
| Claude Code | `<target-repo>/.claude/skills` | `~/.claude/skills` |
| Other Agent Skills hosts | Use the project's skill discovery setting. | Use the host's documented user skill location. |

The [compatibility matrix](compatibility.md) records how the paths were established and the host tests still due. The copy command expands a leading tilde itself. On Windows it also accepts an absolute path such as `D:/work/example/.agents/skills`. Use the appropriate destination for your host and scope.

## Copy one skill

```sh
python -c "from pathlib import Path; from shutil import copytree; import sys; copytree(Path('skills') / sys.argv[2], Path(sys.argv[1]).expanduser() / sys.argv[2])" "D:/work/example/.agents/skills" systematic-debugging
```

On macOS and Linux, substitute an absolute POSIX path. For user scope, for example, replace the first argument with `"~/.claude/skills"` for Claude Code. `copytree` fails if the chosen skill destination already exists. Inspect the installed copy and choose how to update it before trying again.

## Copy selected skills

Repeat the single-skill command for each selected name and the same destination. To install `context-handoff` and `dataset-validation` for one repository, run once with each as the last argument. Each skill is independently installable. Keep unselected entries out of the target discovery directory.

Start a new agent session in the target project and ask for a catalogued task. Use explicit invocation if the host offers it, such as `$systematic-debugging` in Codex or `/systematic-debugging` in Claude Code. When discovery is unavailable, ask the agent to read the selected `SKILL.md` by path and use its local resources within the granted permissions.

[Ecosystem installers](https://skills.sh/) are an option to evaluate after the repository is published. Review their official syntax, target scope, and file effects first. PAS currently documents the manual route.
