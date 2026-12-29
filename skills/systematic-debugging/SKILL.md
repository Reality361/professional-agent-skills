---
name: systematic-debugging
description: Reproduce and isolate software regressions, crashes, incorrect results, or flaky tests, then verify a minimal fix. Use when a failure needs causal evidence or a repair needs regression coverage.
---
# Systematic debugging

1. Record the failing entry point, exact input, observed and expected results, and relevant build or environment. Agree on a measurable failure signal. Preserve the original failure before editing. For intermittent failures, record attempts and frequency against equivalent conditions. Treat a clean rerun as one observation.
2. Find the smallest reproduction that still fails through the relevant entry point. Compare a working case or known good revision with one variable changed at a time. If access or data prevents reproduction, identify the missing evidence and use a safe substitute with its limitations recorded.
3. Find the earliest observable deviation. Trace values, ordering, and configuration across that boundary. Write a hypothesis with a prediction and a result that would disprove it. Run the cheapest discriminating probe. Remove temporary instrumentation when finished.
4. Correct the cause at the lowest boundary that owns the invariant. When practical, show the regression check failing before the fix and passing with it. Exercise the normal caller, a nearby working case, and any supported input affected by the fix.
5. Report the reproduction command, causal evidence, changed behavior, and verified checks. Distinguish a confirmed repair from a mitigation or an unverified hypothesis. For a flaky issue, report the post-fix sample size and conditions.

Use synthetic or authorized inputs and sanitize logs. Apply this workflow to ordinary software correctness. Route security incidents to the appropriate defensive process.
