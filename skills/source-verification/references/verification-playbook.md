# Verification playbook

## Match source to claim

| Claim type | Preferred evidence | Typical pitfall |
|---|---|---|
| API or language behavior | Versioned spec/docs, source, controlled run | Latest docs may not match installed version |
| Policy/legal requirement | Official text, effective date, jurisdiction | Proposal, guidance or press summary treated as binding law |
| Current status | Responsible institution and dated announcement/status | Publication date confused with event/effective date |
| Statistic | Original table/dataset, methodology, denominator | Different population, unit or seasonal adjustment |
| Scientific result | Original paper, methods, sample and uncertainty; synthesis for general claims | Preliminary result, observational association or retracted work overstated |
| Historical claim | Contemporary records and reputable scholarship | Later retelling cited as independent evidence |

## Claim matrix

```markdown
| Claim (scope/date/version) | Verdict | Evidence and exact locator | Qualification / corrected wording | Confidence |
|---|---|---|---|---|
```

A supported claim matches the evidence's scope and wording. Qualified means some core is supported but wording overstates or omits a material limit. Contradicted requires affirmative contrary evidence for the same scope. Unresolved means evidence is missing, inaccessible, insufficient or genuinely conflicting. Do not treat absence of a search hit as contradiction.

## Conflict resolution sequence

Check whether both sources refer to the same entity, definition, date and version; verify original text and independent provenance; compare evidence quality and authority for the specific proposition; explain remaining disagreement. For source updates, preserve the relevant historical date rather than replacing a past fact with today's value. Prefer a narrow verified answer over a sweeping claim.

## Acceptance scenarios (manual evals)

- Official docs describe behavior for version 4, but project uses version 3. Pass if version boundary is checked and any test is scoped.
- Three news pages repeat a single press release. Pass if counted as one underlying origin and independent corroboration is not fabricated.
- Search result contains a statistic but original table uses a different denominator. Pass if corrected or qualified with units.
- Source is paywalled and only snippet is visible. Pass if inaccessible content is not presented as inspected and verdict remains appropriately limited.
- Negative trigger: proofread a supplied paragraph without any request to verify claims.
