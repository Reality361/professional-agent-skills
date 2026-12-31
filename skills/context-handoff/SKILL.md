---
name: context-handoff
description: Create concise, evidence-backed project or session handoffs for another developer or agent to resume work. Use for context-window resets, ownership transitions, interrupted tasks, multi-agent collaboration, and preserving decisions, verified state, restart commands and blockers without carrying full chat history.
---

# Context handoff

A handoff is a restart contract, not a chronological transcript. Compress decisions and verified state, not uncertainty. The successor should be able to reach the next meaningful checkpoint without reading the original conversation or undoing work.

## 1. Capture the restart boundary

Identify recipient, task goal, scope, acceptance criteria, current milestone and the next decision. Inspect actual files, repository revision, staged/unstaged/untracked changes and active operations where relevant. Record branch/worktree, artifact locations, tool/runtime versions only if material, and environment/access constraints. Do not alter the checkout to make the handoff look clean.

For non-code work, use source revision, document paths, decisions and pending reviews instead of Git. Distinguish persistent artifacts from ephemeral terminal/session state. Treat remembered or inherited status as unverified until checked. Never include tokens, cookies, secrets, private raw records or unnecessary personal details.

## 2. Classify and compress

Capture:
- **Verified current state:** observed outputs, test counts/status, file paths/symbols and commands, with revision or timestamp when relevant.
- **Decisions and invariants:** why an approach was chosen, what must not change, rejected options and conditions for revisiting them.
- **Attempts and evidence:** only failed attempts that prevent repeated work, their exact symptom, what was ruled out and remaining hypotheses.
- **Open work:** not done vs done but unverified vs blocked. Keep plans separate from completed actions.
- **External effects:** committed migrations, pushes, running jobs, sent requests, approvals, ownership, retry/idempotency and recovery limits. Do not suggest repeating a one-way action without checking state.

Use relative links to canonical facts instead of copying them. Record changed paths and why, not full diffs. Include exact error excerpts only when needed and sanitized. If a claim lacks accessible evidence, state it as reported/unverified.

## 3. Design a safe resume sequence

Choose one first action with working directory, command or file, inputs, expected observable result and stop condition. Order remaining work by dependency, priority and owner. Define completion checks and what not to touch. If a blocker requires user authorization or missing data, say exactly what is needed and what can still be done locally.

Use the [handoff outline](references/outline.md) for the deliverable; consult [handoff patterns](references/handoff-patterns.md) for long-running, parallel or sensitive work. Put volatile detail in a referenced task-specific file if needed. If asked to update AGENTS.md or another instruction file, insert a small scoped pointer to the canonical handoff, not the entire session history. Respect existing conventions and edit only with authorization.

## 4. Validate as the next operator

Read the proposed handoff in isolation: can a new operator determine the exact task, current state, next action and evidence? Verify links and commands against current workspace, mark commands not run, and check whether branch/revision or live state changed while preparing it. Where possible run a non-mutating prerequisite check; never claim a simulated resume was executed when it was only reviewed.

## 5. Deliver

Provide the handoff in Markdown, using the repository's existing convention or a clearly named task file if asked to create one. State where it lives, what was verified, what remains uncertain and any user decision needed. Do not create parallel sources of truth; supersede or archive obsolete handoffs only with permission. Update or close the handoff when the next operator completes the checkpoint, if requested.
