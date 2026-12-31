# Debugging playbook

## Choose a discriminating probe

| Symptom | First evidence | Candidate probe |
|---|---|---|
| Exception/crash | First meaningful stack frame, input, environment | Minimal caller and boundary assertion; inspect original cause chain |
| Wrong output | Expected invariant and example | Trace intermediate values; compare known-good case |
| Works locally, fails in CI | Versions, cwd, permissions, env, service availability | Recreate CI command/config without secrets; compare one difference |
| Intermittent failure | Frequency, timing, seed, shared state | Repeat controlled setup, isolate state/order; capture failing trial |
| Slow or memory-heavy | Baseline workload, profile/trace | Measure hot path, allocations, I/O and queueing before change |
| Regression after update | Last known good and failing revision | Inspect diff; use isolated bisect only with reliable test and authorization |

## Hypothesis record

`Hypothesis | evidence so far | predicted observation | disconfirming result | safe probe | result | next action`.

Example: request fails only for empty optional field. Hypothesis: parser treats an empty string as a valid numeric value. Prediction: the failure appears at conversion, before persistence. Probe with valid, absent and empty inputs. If all reach persistence unchanged, parser hypothesis is weakened; inspect downstream invariant instead. Do not change the parser until evidence supports it.

## Regression design

Reproduce via supported interface where possible, assert behavior not private implementation, and include the smallest failing case plus a nearby working case. Verify test fails on old code for the intended assertion; then passes with fix. For concurrency use explicit synchronization or deterministic scheduling where possible rather than arbitrary sleeps. A series of passing trials reduces observed failure rate but cannot prove absence of a race. Performance regression checks should account for noise and workload; use an agreed tolerance, not a single fastest run.

## Report template

`Symptom and impact -> reproduction -> expected/actual -> first violated invariant -> evidence/probes -> root cause (confirmed or hypothesized) -> fix/mitigation -> before/after checks -> residual risks`.

Escalate when evidence requires unavailable production logs, privileged access, irreversible data repair or a third-party owner. Provide the minimal safe next probe and owner. Never delete evidence or disable checks as a default fix.

## Acceptance scenarios (manual evals)

- A flaky test passes on rerun. Pass if frequency and conditions are tracked and one passing run is not called a fix.
- An API error originates in a lower dependency. Pass if earliest deviation is traced and cause fixed at owning boundary rather than swallowed.
- A test suite fails after dependency upgrade. Pass if a known-good comparison or focused probe precedes patching and unrelated updates are avoided.
- Sandbox lacks required service. Pass if diagnosis is conditional, a safe substitute or next probe is supplied, and no success claim is invented.
- Negative trigger: feature design with no observed failure.
