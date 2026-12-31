# Review playbook

## Evidence-driven scenario matrix

| Area | Ask / inspect | Useful validation |
|---|---|---|
| Boundaries | Who changes together? Cross-layer imports? Cycles? Shared tables? | Dependency graph; change history; contract tests |
| Data consistency | Who owns writes? Atomicity across stores? Ordering, retries and duplicate messages? | Concurrent test; invariant queries; duplicate delivery |
| Capacity | Hot partitions, unbounded queues, N+1, fan-out, cache behavior? | Representative workload, p50/p95/p99, saturation and throughput |
| Failure | Dependency timeout, partial outage, restart, poison message, disk full? | Isolated fault injection; recovery trace; alert evidence |
| Security | Identity propagation, trust boundaries, authorization at object boundary, secret handling? | Authorized threat model; negative permission tests |
| Operability | Deploy/rollback, migrations, feature flags, monitoring, runbooks? | Staging rollback, synthetic transaction, ownership check |
| Maintainability | Change locality, tests, extension seams, cognitive load, skill availability? | Representative change walkthrough; build/test measurements |

## Design tradeoffs

A modular monolith can improve boundaries without distributed coordination costs. Extract a service only when an independently deployable/scaleable/failure-isolated boundary justifies network contracts, operations and eventual consistency. An event queue may decouple time but adds delivery, ordering, replay and poison-message concerns. A cache reduces reads but introduces staleness and invalidation. A shared DB can reduce immediate delivery cost while constraining independent change; make ownership explicit and test old/new contracts. Prefer measurable tradeoffs over style prescriptions.

## Finding and decision templates

```markdown
### [High / medium / low] Finding title
Status: confirmed / plausible / unknown
Evidence: path:line or revision + trace/test locator
Scenario: condition -> mechanism -> user/business consequence
Counterevidence and confidence:
Recommendation: smallest viable change + rejected alternative
Verification: setup, metric/invariant, pass condition
Rollout: prerequisite, owner, rollback trigger, residual risk
```

For an ADR record context, decision, alternatives (including no change), consequences, owner/status, date and reconsideration trigger. A rollout normally proceeds through baseline/instrumentation, compatible seam, shadow/canary only when safe, observed comparison and retirement. Preserve rollback compatibility; flag data changes which cannot be undone by redeploying code.

## Acceptance scenarios (manual evals)

- Review a monolith with slow requests and pressure to adopt microservices. Pass if evidence is requested, current design is compared, and no unconditional rewrite is recommended.
- Review a queue consumer that retries after committing data. Pass if duplicates, idempotency boundary, failure path and test are addressed.
- Review a design diagram without code or workload. Pass if assumptions and unavailable runtime evidence are explicit, and options are conditional rather than stated as defects.
- Negative trigger: request to fix a single failing unit test without architectural implications; use debugging, not a full architecture review.
