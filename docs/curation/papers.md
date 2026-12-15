# Paper entries

## Evidence and batching

Accept one or many arXiv links. Normalize PDF and versioned URLs to `https://arxiv.org/abs/<id>` and deduplicate by canonical ID within the batch and against both catalogs. Leave existing records intact unless a refresh was requested. Resolve each paper independently and apply validated entries together. Report unresolved sources without guessing.

Use the official title in both languages and the original arXiv submission month in `YYYY.MM`. Summarize the problem and main contribution from the abstract in one or two sentences per language. For an ambiguous title, abstract or formula, prefer the abstract page's TeX Source link, with `https://arxiv.org/e-print/<id>` as fallback. Inspect only relevant TeX, including the main file and directly included title or abstract files. Handle compressed single submissions and archives without executing their contents.

Look for an official project in arXiv metadata and external links first. Check referenced author or organization pages when the project is missing. For missing code or models, check the project navigation, footer and buttons, one hop to likely resources, demos, weights or download pages, then linked author or organization releases. Keep one verified canonical HTTPS URL per kind, stripping tracking parameters where safe. Use GitHub repository roots and Hugging Face model, dataset or Space roots.

## README syntax

Use English in `README.md` and Chinese in `README.zh-CN.md`. These examples show all resource kinds in parser order.

```markdown
- **<Paper Title>** (YYYY.MM) \
  **Description**: <English abstract summary> \
  <a href="<arxiv_abs_url>"><img src="assets/icons/arxiv.svg" alt="Paper" width="20"></a>
  <a href="<project_url>"><img src="assets/icons/project.svg" alt="Project" width="20"></a>
  <a href="<github_url>"><img src="assets/icons/github.svg" alt="Code" width="20"></a>
  <a href="<hf_url>"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>
```

```markdown
- **<Paper Title>** (YYYY.MM) \
  **描述**: <中文摘要> \
  <a href="<arxiv_abs_url>"><img src="assets/icons/arxiv.svg" alt="论文" width="20"></a>
  <a href="<project_url>"><img src="assets/icons/project.svg" alt="项目" width="20"></a>
  <a href="<github_url>"><img src="assets/icons/github.svg" alt="代码" width="20"></a>
  <a href="<hf_url>"><img src="assets/icons/huggingface.svg" alt="Hugging Face" width="20"></a>
```

Keep exactly one Paper link, using `paper.svg` for non-arXiv sources. Omit missing optional resources entirely. No empty anchors, Markdown links, duplicate kinds or placeholder values. Indent continuation lines by two spaces. End the title and description with a space followed by one backslash, with no trailing whitespace. Leave one blank line between entries.

Prefer prose. For essential math use short inline `$...$`, ideally one expression per sentence and at most two per description. Normalize `\(...\)` and preserve title meaning. Avoid display math, `\newcommand` and `\def`. Simplify fragile notation without altering meaning. See [math conventions](checks.md#math).

## Acceptance

Within each section insert newest months first. Keep existing ties stable and append new papers after the same month's entries. Respect explicit section policies. Check [headings and placement](taxonomy.md) for the batch. Before regeneration compare both languages in order on paper URL, category and subcategory slugs, title, month and ordered resource kind/URL pairs. The [checker](../../scripts/check_readme_qmd_sync.py) validates sources before writing. Keep unrelated entries, Notes, Blogs and their contents links intact.
