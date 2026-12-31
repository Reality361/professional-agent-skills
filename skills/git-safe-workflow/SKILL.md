---
name: git-safe-workflow
description: Safely inspect and operate Git repositories while preserving user changes. Use for branch/worktree management, scoped staging and commits, merge/rebase conflicts, history inspection, undo or recovery, remote synchronization, and diagnosing Git state; includes explicit safeguards for destructive or shared-history actions.
---

# Safe Git workflow

Treat the working tree, index, refs and remotes as separate state. Preserve user changes and minimize scope. Authorization for one operation does not imply authorization to discard files, rewrite history or push elsewhere.

## 1. Inspect before acting

Locate the repository/worktree and current branch (or detached HEAD). Read applicable instructions. Use `git status --short --branch`, `git diff`, `git diff --cached`, and targeted log/refs as needed; avoid exposing sensitive diff contents. Identify staged, unstaged and untracked files, submodules, linked worktrees, sparse checkout and merge/rebase/cherry-pick/revert in progress when relevant. Record starting HEAD and target paths. Treat remote-tracking refs as last fetched, not live remote state. Inspect remotes without echoing embedded credentials; fetch only when authorized and needed.

## 2. Choose the minimal state transition

State intended changes to working tree, index, local refs and remote refs. If user edits overlap, preserve them and use a separate worktree or explicit patch/selected hunk review rather than reset, broad checkout or implicit stash. A branch reference protects commits, not uncommitted or untracked files. Before risky actions establish recovery for each affected kind of state and verify the recovery artifact exists; sensitive patches must stay local and authorized. Do not create backups that expose secrets or overwrite existing backups.

Read [operation playbook](references/operation-playbook.md) for safe command patterns, recovery choices and conflicts. Avoid `git add .`, `git clean`, `git reset --hard`, forced checkout, ref deletion or force push unless the explicit requested scope and safety preconditions justify them. Never bypass hooks or signing requirements without authorization.

## 3. Stage, resolve and commit intentionally

For a requested commit, inspect current staged changes and avoid including unrelated work (even if staged before you arrived). Review targeted diffs and stage only selected paths/hunks. If unrelated staged changes make a normal commit unsafe, stop and propose a scoped alternative rather than silently unstaging. Review `git diff --cached`, check whitespace where useful, and run agreed tests before committing. Use project's message convention; do not fabricate test results. If user asked only for commands, provide commands without executing.

When conflicts arise, inspect base and both sides, plus callers and tests. During rebase, ours/theirs labels differ from intuitive branch ownership. Resolve the intended semantics hunk by hunk; do not blindly select a side or strip markers. Inspect resulting diff and tests, then use operation-specific continue/abort only after confirming consequences to local edits.

## 4. Synchronize or recover

Before a requested remote update, confirm destination remote, branch/ref, local commits to send, remote state freshness and upstream policy. Prefer explicit fetch and inspect divergence over an ambiguous pull. Do not force-push shared history unless explicitly authorized; when appropriate use a narrowly scoped lease with known expected remote commit, understanding it is not a substitute for coordination. Use non-destructive revert for shared history where suitable; identify reflog or recoverable ref before local rewrites. Stop if repository state changes unexpectedly.

## 5. Verify and report

Reinspect status, staged diff, HEAD/changed refs and remote update result (if performed). Report exact commit IDs, test status, remaining local edits, ongoing operation and recovery options. Distinguish local commit from remote push, and remote-tracking info from verified remote state. Never imply that an operation succeeded because a command was merely proposed.
