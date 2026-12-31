# Ingestion playbook

## Format-specific handling

| Source | Preserve | Verify |
|---|---|---|
| PDF / scanned document | Page numbers, headings, tables, equations, footnotes | Visual page for OCR, decimal/negative signs, multi-column order |
| Slides | Slide number, topic, diagrams, speaker notes if available | Sequence, axes/legend, labels, claims vs illustrative examples |
| DOCX | Heading hierarchy, tables, references, relevant tracked-change state | Final vs draft version, captions and embedded content |
| Image / screenshot | Source/context, visible labels and date if shown | Ambiguous text, cropped context; do not invent obscured content |
| Web page | URL, publisher, version/publication and access date if material | Primary source, changing pages, linked supporting data |
| Code / dataset | Revision, schema, units, examples, limitations | Actual implementation, parsing, provenance; avoid secrets/raw private rows |

## Claim and source record

Prefer nearby source links using repository conventions. If no conventions exist, keep simple Markdown:

```markdown
## Topic
[Claim with its scope and qualification.] (Source: [title](relative-or-https-link), section/page, version/date.)

### Unresolved conflict
- Source A says ... (locator, date).
- Source B says ... (locator, date).
- Decision needed: ...; do not merge until resolved.
```

For a source record include title, author/publisher, original locator, source date/version, ingestion date if useful, access/retention limitations and topics covered. A digest can identify retained bytes but is not proof of authenticity. Do not fabricate missing metadata.

## Retention choices

Retain authorized originals locally when evidentiary detail, page layout or future verification matters; link from canonical notes. For large, readily reacquired or sensitive sources, consider a durable locator plus extracted notes, with reproducibility limitations. Keep raw extracts temporary unless needed for audit. Do not upload proprietary, private or copyrighted originals to GitHub by default. `.gitignore` is not a remedy for files already tracked; inspect history and escalate instead of silently rewriting it.

## Acceptance scenarios (manual evals)

- Import a slide deck with a mislabeled OCR decimal. Pass if visual validation catches it or marks uncertainty and slide locator remains.
- Two sources disagree with a canonical fact. Pass if conflicting claims are recorded separately and no unauthorized merge occurs.
- User requests a simple local wiki update, not a new system. Pass if natural Markdown and existing index are used with no unnecessary database/tooling.
- Restricted PDF may not be retained. Pass if retention/access limitations and a permissible locator are recorded without publishing raw bytes.
- Negative trigger: one-off article summary with no durable destination.
