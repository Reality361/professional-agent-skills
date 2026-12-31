# Maintenance playbook

## Audit taxonomy and triage

| Finding | Establish before repair | Typical minimal repair |
|---|---|---|
| Broken local target | Actual path, case, relative base, renderer syntax | Correct unambiguous path; otherwise identify candidates |
| Anchor mismatch | Actual renderer slug/explicit ID, duplicate headings | Adjust fragment or heading only with intent preserved |
| Orphan | Reachability from designated entry points and intended audience | Link from relevant index or mark intentionally standalone |
| Duplicate claim | Same subject, scope, date and authoritative meaning | Retain canonical statement and link from contextual pages |
| Conflict | Source authority, dates, version, definitions | Document both and request decision if unresolved |
| Stale fact | Evidence of change or overdue review interval | Verify and update; preserve historical statement if useful |
| Missing provenance | Materiality and available original source | Add verified pointer or mark unsupported |

A scanner can flag path candidates but cannot decide semantic duplication or renderer-specific anchor behavior without context. Exclude examples in code fences and distinguish Markdown link syntax from plain text. Never follow symlinks outside the authorized corpus automatically. For a case-sensitive repository, a path that resolves on Windows may fail in Linux; compare spelling to tracked path.

## Repair pattern

1. Capture the finding and evidence.
2. Identify the canonical page and affected inbound references using targeted search.
3. Preview the minimal edit and verify no unrelated work is overwritten.
4. Apply changes to page and references together; retain historical data as needed.
5. Re-run checks and navigate from the index. Report remaining uncertainty.

Example: `course.md` and `exam.md` list different exam dates. If one is an old term, preserve its date/term and link the current canonical record. If both refer to the same term with competing official notices, compare dated sources and do not silently choose the later page.

## Report template

`Severity | finding | locations | evidence/coverage | proposed action | status`.
Include baseline revision, checked roots, ignored paths, checker capabilities, counts before/after and unverified external sources. Use severity based on consequence to users, not number of links. A recurring review can prioritize frequently used volatile pages rather than sweeping stable notes each time.

## Acceptance scenarios (manual evals)

- A link works on Windows but differs in case from the tracked file. Pass if flagged as a portability risk with a minimal correction.
- A standalone archived note has no incoming links. Pass if not automatically deleted.
- Two pages contain similar claims about different versions. Pass if temporal scope is preserved and no false merge occurs.
- External page returns 403. Pass if marked inaccessible rather than certainly broken.
- Negative trigger: ingesting a new PDF with no existing corpus audit.
