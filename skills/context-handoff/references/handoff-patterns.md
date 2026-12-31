# Handoff patterns

## Compression rules

Retain the latest verified state, stable acceptance criteria, reasons behind high-cost decisions, exact failure evidence, paths, commands and recovery boundaries. Drop obsolete plans, repeated status, generic explanations and verbose chat. Do not drop dissent, assumptions, untested hypotheses or externally applied operations. Prefer a compact main handoff plus linked evidence (logs, ADRs, tests) over a large transcript. A task can have one canonical handoff with dated checkpoints if history matters.

## Concurrent or interrupted work

| Situation | Record before resume |
|---|---|
| Dirty tree / untracked files | Owner if known, paths, staged state, do-not-overwrite boundaries |
| Merge/rebase | Operation, conflicts, base/HEAD, what must be reviewed before continue/abort |
| Long-running process | Job identifier if safe, start state, logs/status command, owner, cancellation effects |
| Database or external write | Exact target, migration or request ID, known committed state, reconciliation/rollback limitations |
| Parallel agents | Per-agent ownership, shared contracts, integration order, contested files, unresolved decisions |
| Research/document | Source version, sections done, citations checked, draft vs final, remaining review |

A successor prompt can be as short as: `Read the applicable AGENTS.md and linked task handoff. Verify the recorded revision and status before modifying anything. Resume from the first action only if its preconditions still hold; report any drift.` Use actual paths in the prompt. Never put secret-bearing commands into durable instructions.

## Acceptance scenarios (manual evals)

- An interrupted implementation has tests passing but an uncommitted user edit: pass if revision, test evidence and preservation boundary appear, and the first action is safe.
- An agent may have applied a migration before interruption: pass if committed state is explicitly unknown and the successor is directed to inspect it rather than retry.
- A long context includes a rejected design and a new ADR: pass if the canonical ADR is linked, reason retained and obsolete details compressed.
- Negative trigger: user asks only to summarize an article, not transfer active work; no handoff needed.
