---
name: architecture-review
description: Review software boundaries, coupling, failure handling, and operational tradeoffs using code and deployment evidence. Use for system designs, refactor proposals, or maintainability assessments that require prioritized findings.
---
# Architecture review

1. Establish the decision, components in scope, expected workload, and constraints. Obtain the proposed or current design, key paths, deployment model, and any relevant incidents or service objectives. Label omitted evidence and assumptions.
2. Trace one critical request or job from entry through data ownership, dependencies, and observable result. Trace its failure path through timeouts, retries, idempotency, and recovery. Compare stated boundaries with imports, runtime calls, schema ownership, or actual deployment.
3. Assess each candidate finding against a concrete scenario. Name the trigger, affected behavior, likely impact, and source location. Check counterevidence and distinguish directly observed defects from plausible risks. Prioritize by impact, likelihood under stated conditions, and confidence.
4. For each material finding, propose the smallest option that addresses the mechanism. Explain tradeoffs, migration costs, and how to verify the effect. Note dependencies between recommendations and conditions that would change the decision.

Deliver a decision summary, ranked findings with evidence, and open questions that affect the decision. A diagram helps when ownership or call direction needs clarification. Keep recommendations separate from implementation unless changes are explicitly in scope.
