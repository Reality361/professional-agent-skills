---
name: git-safe-workflow
description: Inspect and safely update Git branches, stage scoped changes, resolve conflicts, or recover local work while preserving user edits. Use when repository state or Git history affects an intended operation.
---
# Safe Git workflow

1. Check the repository and worktree, branch or detached HEAD, staged and unstaged changes, and any merge, rebase, or cherry-pick in progress. Use `git status --short --branch`, `git diff`, `git diff --cached`, and targeted logs. Treat remote-tracking refs as last fetched. Fetch only when needed and authorized.
2. State what the operation changes in the worktree, index, refs, or remote. For a dirty tree, preserve user edits by limiting paths or using a clean, separate worktree when appropriate. Before a risky local history change, identify a recoverable ref and a recovery command. Untracked files require separate care.
3. During a conflict, inspect the base and both sides, including tests and callers that reveal intent. The meaning of ours and theirs differs between merge and rebase. Resolve at file or hunk level. Review and stage only selected paths.
4. Before committing, verify the staged diff and the expected tests. Before a requested remote update, verify the destination ref and scope. Rewriting shared history, discarding changes, force-pushing, or deleting refs requires authorization for the affected work.
5. Reinspect the index, worktree, and changed refs afterward. If interrupted, identify the in-progress operation and choose its specific continue or abort path only after checking how it affects local changes. Report commits, remaining changes, and any remote operation that actually occurred.
