---
name: repo-notes-site-curator
description: "Create, translate, revise or migrate paired Quarto research notes, including figures, evidence citations and online archives. Excludes read-only recommendations."
---

Edit `notes/{en,zh}/<topic>/<slug>/index.qmd` as a pair. Share files in `notes/assets/<slug>/`. Keep the slug stable and globally unique. The language-level indexes are generated. Follow [metadata and translation](../../../docs/curation/notes.md) and identify explicitly requested single-language drafts as drafts.

- For moves and cross-links, follow [folder links and evidence](../../../docs/curation/notes.md#folder-links-and-evidence). Preserve published aliases, discovery IDs and Wiki keys.
- For [figures](../../../docs/curation/notes.md#figures), use `../../../assets/<slug>/` from each note page.
- For online archives, confirm the material is authorized for public inclusion. Preserve the source language and paths, cite matching records in both notes and check viewer compatibility before importing a new format. Test direct links, filtering and reload in both languages.
- For PDF or TeX files, follow the [download rules](../../../docs/curation/downloads.md). Preserve existing downloads. Permission to display evidence does not authorize additional downloads.

Run the applicable [generation and checks](../../../docs/curation/checks.md). Refresh the [discovery index](../../../docs/curation/discovery.md) before rendering. Reuse local embeddings when available. Report lexical fallback if semantic results are stale.

## User-Learned Best Practices & Constraints

> **Auto-Generated Section**: This section is maintained by `skill-evolution-manager`. Do not edit manually.

### User Preferences
- When writing or editing notes, do not mention image cropping or crop-production details such as DPI in prose or figure captions. Describe only the figure content and include necessary source attribution.
