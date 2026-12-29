---
name: codebase-onboarding
description: Map an unfamiliar repository so a developer can make a first change confidently. Use for first-pass repository orientation, tracing entry points, build and test commands, and local conventions.
---
# Codebase onboarding

1. Identify the intended first task, repository root, current revision, and applicable contributor instructions. For a monorepo, locate the relevant package before exploring beyond it.
2. Inspect manifests, workspace configuration, CI, and documented setup. Trace a representative user-facing entry through its implementation, state or external dependency, and test. Cite source paths. Use actual build or CI configuration to resolve command discrepancies.
3. Find the minimum command sequence for the first task. Identify required tools, versions, config variable names, optional services, and generated files using existing documentation or code. Keep secrets and local values outside the handoff. Verify safe read-only or local checks when available. Preserve existing workspace changes and scope any installation or service launch to the user's authorization.
4. Deliver an entry-point map, the first change and test locations, commands with their working directory, and open questions. Mark each command as run, documented, or blocked. Identify obsolete documentation when source or CI demonstrates the mismatch.

Use this for orientation or a bounded walkthrough. A comparative design decision needs an architecture review.
