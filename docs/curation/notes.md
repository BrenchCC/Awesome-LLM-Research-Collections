# Bilingual notes

## Pair and metadata

Use `notes/en/<topic>/<slug>.qmd` and `notes/zh/<topic>/<slug>.qmd`. Follow existing note topic paths, which can differ from paper slugs. For example, agent design and evaluation use `agents` and RL training uses `reinforcement-learning`. Keep notes separate from paper entries. Only an explicitly requested single-language draft may omit the translation. Such a draft is incomplete for publication.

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
![Localized alt text](../../assets/<slug>/<file>){width="90%" fig-align="center"}
```

Start around 70–80% for compact titles or text crops and 85–95% for wide figures or tables. Use `%%| fig-align: center` explicitly in both Mermaid cells. Inspect rendered pages and SVGs for horizontal centering, readability, overflow, blur and unintended scrolling. Adjust layout first. Prefer lossless file optimization and preserve source resolution.

Use [math checks](checks.md#math) for formulas and [download rules](downloads.md) for authorized attachments. Report missing metadata, incomplete translations, rendering failures and any unverified layout.
