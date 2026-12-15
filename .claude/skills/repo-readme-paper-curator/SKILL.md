---
name: repo-readme-paper-curator
description: "Add, correct or classify paper entries in this repository’s paired README catalogs and synchronize their Quarto pages. Excludes standalone paper summaries and reading notes."
---

For new entries or field corrections use [source, format and parity rules](../../../docs/curation/papers.md). For placement or heading changes consult [taxonomy](../../../docs/curation/taxonomy.md). Preserve both generated Notes and Blogs sections. After edits use [generation and checks](../../../docs/curation/checks.md).

Refresh the [discovery index](../../../docs/curation/discovery.md) before rendering. Reuse local embeddings when available. Report lexical fallback if semantic results are stale.

## User-Learned Best Practices & Constraints

> **Auto-Generated Section**: This section is maintained by `skill-evolution-manager`. Do not edit manually.

### User Preferences
- README paper resources must use the repository's canonical HTML icon anchors in both languages; do not mix in text-only Markdown links.

### Known Fixes & Workarounds
- Reject empty anchors and restore the matching local icon, localized alt label, and width="20" attributes.
- Keep each paper title and Description/描述 line terminated by a space plus backslash, with a blank line before the next paper.
- Before regenerating Quarto pages, verify English and Chinese paper order, category/subcategory slugs, dates, titles, and resource kind/URL sequences are identical.
