---
name: reproducible-experiment
description: Design or document computational experiments that another operator can rerun, with fixed inputs, comparisons, uncertainty, and provenance. Use to prepare a protocol, reproduce a result, or investigate replication drift.
---
# Reproducible experiment

1. Specify the hypothesis, baseline, treatment, experimental unit, split or randomization rule, primary metric, and decision rule. Set run count or stopping criteria and uncertainty reporting before seeing results. Define a tolerance when exact output is unsuitable.
2. Pin code revision, input identifiers and versions, tool and dependency versions, seed handling, environment factors, and commands. Note unavailable artifacts and nondeterministic components. Separate per-run outputs and keep raw results with exit status.
3. Validate the protocol with a small run. Confirm the requested baseline and treatment differ only as planned, use comparable inputs, and respect split boundaries. Run the locked protocol without silent exclusions. Record failed trials and deviations with reasons.
4. Aggregate from saved outputs with the stated method and report per-condition sample size, variability, and confidence limitations. Separate exploratory follow-ups from predeclared results. Avoid conclusions stronger than the sample or control supports.
5. If practical, rerun from a clean environment using the public instructions and compare against the declared tolerance. Deliver protocol, manifest, commands, raw results or authorized locators, and the evidence for reproduction status.
