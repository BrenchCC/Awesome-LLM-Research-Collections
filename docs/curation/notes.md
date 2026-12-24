# Bilingual notes

## Pair and metadata

Use `notes/en/<topic>/<slug>/index.qmd` and `notes/zh/<topic>/<slug>/index.qmd`. Follow existing note topic paths, which can differ from paper slugs. For example, agent design and evaluation use `agents` and RL training uses `reinforcement-learning`. Keep notes separate from paper entries. Only an explicitly requested single-language draft may omit the translation. Such a draft is incomplete for publication.

```yaml
---
author: Brench
date: YYYY-MM-DD
date-modified: YYYY-MM-DD
title: "<localized title>"
description: "<localized one-sentence summary>"
order: 1
note_type: paper-reading
topic: <topic>
tags:
  - <tag>
---
```

Use all nine keys. Of these nine fields, localize only the title and description. Match the other seven across the pair. Use an integer `order`, nonempty tags and `paper-reading` or `technical-reflection`. For new notes set both dates to the current Asia/Shanghai calendar date. For changes to prose, structure, figures, math, links or metadata, preserve creation `date` and update `date-modified` in both languages before generation. It cannot predate creation. [Notes](../../scripts/sync_notes.py) sort by newest creation within each type.

Translate idiomatically. Preserve section structure, claims, equations, links, tables, image order, caveats and conclusions. Keep official titles, model names, benchmarks and established terms accurate. Localize headings, alt text, callout labels and explanations. Describe figure content and credit sources. Omit cropping and production details such as DPI in captions and prose.

## Figures

Share high-resolution originals under `notes/assets/<slug>/`. Use language folders only for localized figures. Size the rendered image in QMD, keeping order, width and alignment consistent across both pages.

```markdown
![Localized alt text](../../../assets/<slug>/<file>){width="90%" fig-align="center"}
```

Start around 70–80% for compact titles or text crops and 85–95% for wide figures or tables. Use `%%| fig-align: center` explicitly in both Mermaid cells. Inspect rendered pages and SVGs for horizontal centering, readability, overflow, blur and unintended scrolling. Adjust layout first. Prefer lossless file optimization and preserve source resolution.

Use [math checks](checks.md#math) for formulas and [download rules](downloads.md) for authorized attachments. Report missing metadata, incomplete translations, rendering failures and any unverified layout.

## Folder links and evidence

Use one globally unique slug per bilingual pair. The folder name supplies the discovery ID and the topic plus slug supplies the Wiki page key. Link to a sibling with `../<slug>/index.qmd`. Preserve previously published flat URLs with the page's Quarto `aliases` entry. The language-level index is generated.

The current [viewer](../../assets/js/evidence.js) reads `07-evidence/items.jsonl` and associates numbered Markdown records with Issue and PR metadata. For a different archive layout, check the input format and add coverage for its records before enabling the viewer. Ordinary notes need only the paired pages and any assets they use.

The oh-my-cli note declares one shared, read-only snapshot in both pages' `resources`. The JSON maps each original relative path to its UTF-8 text, including the upstream license. Treat every entry as public. Review the exact file set for authorization, credentials and personal data before replacing it. Never glob a neighboring repository into the website.

The `#archive` section links to `#evidence/README.md` and the article can cite any `#evidence/<path>`. A JSONL row uses a one-based line number after a colon. The browser loads the data on demand, displays scripts as text and uses creation dates in UTC and collection-time states for issue and PR filters. Historical counts in the article use the experiment cutoff instead. Check both language pages with `node tests/evidence.mjs`, then test filtering, navigation and refresh over HTTP. The existing PDF and TeX download workflow is independent.
