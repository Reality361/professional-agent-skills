---
name: knowledge-maintenance
description: Audit and maintain existing Markdown knowledge bases, local LLM wikis, and documentation repositories. Use for broken relative links and anchors, orphan pages, navigation drift, duplicate or contradictory claims, stale information, source provenance, and safe canonicalization or cleanup.
---

# Knowledge maintenance

Keep a knowledge base coherent, navigable and trustworthy with minimal changes. A maintenance audit is not permission to delete, merge, rewrite history or invent new organization. Prefer the repository's existing conventions and human-readable Markdown.

## 1. Establish scope and baseline

Read root and nested maintenance instructions, main indexes, README, link conventions and ignored/archive/raw-source paths. Record revision or snapshot and whether the user wants an audit, repair, deduplication or a targeted update. Identify canonical entry points and the renderer's relative-link/anchor rules. Preserve dirty work and avoid broad traversal into `.git`, dependencies, binaries, caches or sensitive folders. Distinguish pages intentionally outside the index from accidental orphans.

## 2. Audit navigation and structure

Enumerate relevant pages and links using an existing checker when available; use bounded read-only inspection otherwise. Resolve paths relative to the referring file, respect case/encoding, fragments and renderer-specific slug rules. Distinguish missing target, wrong case, moved/renamed page, unresolved anchor, external status unknown, generated link and unsupported syntax. Check inline and reference-style Markdown links if supported. Do not flag an external link as broken based solely on network failure or authorization denial. Do not claim full link coverage when a checker ignores HTML, wiki syntax or anchors.

Traverse from canonical indexes and identify unreachable pages, missing index entries, duplicated navigation paths and obsolete redirects. A page with no incoming link is a candidate, not proof of irrelevance. Read [maintenance playbook](references/maintenance-playbook.md) for audit taxonomy and reconciliation patterns.

## 3. Audit meaning, currency and provenance

Detect candidate duplication by titles, links and terminology, then compare actual claims, source dates and scope. A repeated overview or intentional index is not necessarily harmful. Identify unsupported material, stale status, conflicts and ambiguous canonical ownership. Distinguish durable facts, time-sensitive facts, historical records, plans, preferences, external evidence and AI inference. Treat age as a reason to verify, not proof of falsehood. Preserve past truth with dated context. If external verification is unavailable, mark review due/unknown rather than silently updating.

For each conflict record exact locations, competing claims, their evidence and impact. Resolve only when authority and equivalence are established and the requested scope permits it. User-stated facts/preferences should not be overridden by speculative inference. Never fabricate a source to repair provenance.

## 4. Plan and apply safe repairs

Rank navigation blockers and material factual conflicts above cosmetic cleanup. Provide a minimal patch plan listing affected canonical pages, inbound links, indexes, archive/redirect considerations and unresolved decisions. Apply low-risk authorized fixes, such as correcting an unambiguous relative target. For ambiguous merges, deletions, reorganizations, restricted material or disputed facts, obtain authorization before mutation. When moving/renaming a page, update affected references together and preserve useful history. Avoid replacing all links indiscriminately; confirm target semantics. Do not impose new frontmatter or folder hierarchy without demonstrated need.

## 5. Verify

Re-run the same traversal/checks after repair, compare before/after findings, inspect changed paths, and manually sample consumer routes from the main index. Confirm meaningful claims still have a single canonical source and context/provenance survived. Report fixes, remaining findings by severity, false positives/exceptions, evidence gaps and maintenance suggestions. State if only an audit was performed. For newly imported sources use knowledge ingestion instead of treating source material as an existing canonical fact.
