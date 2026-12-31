---
name: architecture-review
description: Review software architecture, service and module boundaries, coupling, scalability, data ownership, reliability, and operational tradeoffs. Use for architecture assessments, design proposals, refactor decisions, system evolution, and prioritizing technical debt against concrete scenarios; not for routine code review or isolated bug repair.
---

# Architecture review

Produce a decision-ready review, not a catalogue of architectural patterns. Prefer the smallest change that improves a measured or evidenced quality attribute. An architecture review is read-only unless implementation is requested.

## 1. Establish the review contract

- Identify the decision, stakeholders, scope, current/proposed alternatives, maturity, and deadline. Determine the critical user journeys, expected traffic/data size, SLOs, security/privacy constraints, team capabilities, and deployment budget. Mark unknowns rather than inventing requirements.
- Locate source of truth: repository revision, dependency manifests, deployment configuration, schemas, API contracts, telemetry, incidents, and ADRs. Read applicable project instructions. Separate **as designed**, **as implemented**, and **as operated**; diagrams and README claims are not proof of runtime behavior.
- Choose a depth: targeted decision (one boundary), system review (critical flows and top risks), or migration review (old/new compatibility, rollout and recovery). Ask only for a missing decision-changing constraint; otherwise record assumptions and proceed.

## 2. Build an evidence map

Trace at least one representative request/job from entry point to observable outcome and one failure path. Include synchronous calls, async messages, data writes, authorization decisions, external dependencies and recovery. Identify where invariants are enforced and who owns data/schema/contracts. Check imports, actual calls, config, deployment units, persistence and tests for counterexamples.

Map critical dependencies and their blast radius. Examine timeouts, retry budgets, idempotency, queue bounds, backpressure, concurrency, cancellation, partial success, failover and observability where relevant. Do not claim a service is isolated simply because it is deployed separately. Label untested performance or reliability hypotheses as such.

## 3. Evaluate by scenario

For each significant quality attribute, describe a stimulus, operating condition, response and acceptance measure. Example: payment provider times out during an accepted order; the system should not double-charge, should converge to a known state, and should expose reconciliation status. Derive thresholds from requirements; use proposed thresholds only when clearly labeled.

Read [review playbook](references/review-playbook.md) for distributed systems, schema boundaries, security/operability, risk ranking and migration options. Skip irrelevant dimensions. Compare the candidate design against the existing design or a do-nothing baseline; consider organizational and operating costs, not just technical elegance.

## 4. Decide and prioritize

For each finding record the evidence locator, failure mechanism, scenario/impact, confidence, counterevidence, and minimal remedy. Rank critical correctness/data-loss/security/availability issues ahead of cosmetic restructuring. Avoid numerical risk scores that imply precision without supporting data. Distinguish confirmed defect, plausible risk, and open question.

Compare feasible options by constraints, quality attributes, delivery cost, migration complexity, reversibility, and residual risk. Recommend incremental seams, explicit contracts, instrumentation or load tests before a rewrite unless a rewrite is genuinely justified. Identify irreversible decisions and owners/approval gates. Do not propose invasive validation on live systems without permission.

## 5. Deliver and verify

Provide a decision summary, scope and assumptions, evidence map (diagram only if useful), ranked findings, options and recommendation, and a staged validation/rollout plan with success signals and rollback triggers. For each proposed change name a test, benchmark, trace, invariant or operational signal that would establish improvement. Call out evidence unavailable and conditions that could reverse the recommendation.

Before finishing, verify evidence locators, remove duplicate findings, and confirm recommendations address mechanisms rather than symptoms. For a concrete failure use systematic debugging first; for schema rollout use safe database migration. Do not implement changes as part of a review-only task.
