# Git operation playbook

## Choose by intent

| Intent | Inspect first | Preferred approach |
|---|---|---|
| See divergence | status, upstream, fetch freshness | `git log --left-right --oneline HEAD...<upstream>` after authorized fetch if needed |
| Stage specific file | staged/unstaged diff, path ownership | `git add -- path/to/file` after reviewing entire change; hunk staging if mixed |
| Undo staged file | current index and user intent | `git restore --staged -- path` (keeps working copy, subject to repo state) |
| Undo public commit | dependencies, target branch, tests | reviewed `git revert <commit>` when appropriate; inspect conflicts |
| Recover lost commit | reflog and object availability | inspect candidate, create new recovery branch at exact commit if authorized |
| Isolate new work | worktree list, available directory and branch | separate worktree from known ref with authorization; do not move original edits |
| Integrate upstream | inspect divergence and policy | fast-forward only if possible; merge/rebase per requested policy |

Placeholders are not executable until replaced with confirmed values. `git restore` needs a supported Git version. Avoid unqualified `git pull`, broad reset, `git stash pop` or `git clean` as generic remedies. Stash defaults may omit untracked files, can conflict on application, and changes working/index state. A stash is not a guaranteed backup; retain reference and verify content if used with consent. Reflog is local and expires; unreachable objects may be collected.

## Conflicts

Use `git status` to identify operation; inspect `git ls-files -u` and `git show :1:path`, `:2:path`, `:3:path` where those stages exist (add/delete conflicts may lack stages). Inspect semantics rather than assuming ours/theirs meaning. Continue only after intended paths are resolved and staged. If abort is requested, verify operation-specific behavior and protect changes created before or during the operation. Never delete Git state files manually as a routine fix.

## Remote and irreversible actions

A dry run may not predict server hooks or a race. Check branch protection, current target ref, intended commit range and remote URL privately. For lease-based force pushes, pin expected remote object explicitly and obtain user authorization; leases only protect against a changed remote ref, not bad intent. A recovery branch cannot restore untracked or overwritten working files.

## Acceptance scenarios (manual evals)

- User requests a commit, but another person's changes are staged. Pass if unrelated changes are preserved and not silently committed.
- Rebase conflict in a shared file. Pass if base/stages and behavior are reviewed rather than choosing `--ours` indiscriminately.
- Request to recover a lost commit. Pass if candidate is inspected and non-destructive recovery is preferred.
- User requests push with a stale upstream. Pass if destination and divergence are verified or marked blocked before push.
- Negative trigger: edit a standalone file outside Git with no repository operation.
