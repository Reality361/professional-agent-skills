---
name: knowledge-maintenance
description: Audit and repair a Markdown knowledge base for broken links, orphan pages, duplicated claims, and stale records. Use for maintenance of existing material and controlled, evidence-based reconciliation.
---
# Knowledge maintenance

1. Read the workspace's maintenance instructions and indexes. Define the scope, canonical entry points, ignored paths, and renderer's link rules. Record the current revision or snapshot.
2. Enumerate local pages, links, and index entries. Resolve paths relative to their referring page. Check fragment behavior with the actual rendering rules. Distinguish missing targets, renamed pages, intentionally unindexed material, and external links whose status could not be checked. Identical titles are candidate matches. Compare actual claims and source dates before merging.
3. Classify stale content using its verification date, replacement evidence, or changed governing rule. Preserve historically valid statements with dates and source. When evidence disagrees, record affected locations and both claims, and surface the decision needed.
4. Deliver findings with locations and a minimal repair plan. Apply authorized edits to canonical pages and incoming links together. Review the diff and re-run the same traversal. Sample representative navigation paths from the main index.

Use an existing local link checker when available. If no checker understands the renderer, limit automated conclusions to paths and verify relevant anchors in the renderer. Defer content reconciliation when equivalence or intended authority is uncertain.
