# Discovery and local previews

The public collection uses the same two paper catalogs, paired notes and blog JSON as the Wiki. Add a topic in `data/topics.json` using a stable URL key followed by its English label, Chinese label and aliases. Fields group existing categories for browsing. A field change does not move content or rename URLs.

## Local workflow

Run the [shared checks](checks.md) from the root. Fresh checkouts must build the discovery assets before rendering. Serve the rendered site over HTTP so browsers can load modules and JSON.

```bash
python scripts/build_search.py
node tests/search.mjs
quarto render --no-execute
python -m http.server 8000 --bind 127.0.0.1 --directory _site
```

After the initial full render, use `quarto render search/en/index.qmd --no-execute` for a single page, substituting the changed source. Shared template, navigation and release checks still require a full render. For live preview use `quarto preview --no-execute` after building the index.

Press Ctrl/Command + K or / to search. Try `2606.19348`, `type:note GRPO` or `year:2026 agent memory`. Arrow keys move between results. Stable links retain filters, sorting and pagination. Saved items, history and followed topics belong to the current browser origin. Export includes saved items, the reading queue and followed topics. Import merges those sets. History stays local and can be cleared separately.

## Semantic refresh

Use a compatible local text environment for the optional step below. The tested stack uses Torch, NumPy, SciPy, tqdm, safetensors and Transformers 4.41.2 with tokenizers 0.19.1 and huggingface-hub 0.34.4. Keep it separate from conflicting vision packages. Pages and the Wiki do not need this stack.

```bash
python scripts/build_related.py
python scripts/build_search.py
node tests/search.mjs
```

The first run downloads the pinned multilingual E5 small model. Set `E5_LOCAL` to an existing snapshot of the same revision for offline runs. Text stays local. Token IDs, preprocessing version and model revision determine the vector cache key. Change the version in `scripts/discovery/index.py` when changing preprocessing. The private cache lives under `.cache/vectors/`. The review file `.cache/clusters.json` lists candidates with the most central title first. Inspect them before changing public topic labels.

Only `data/related.json` needs version control after a semantic refresh. Recompute neighbors after any content change, even if unchanged segments were cached. The ranker uses corpus-centered cosine similarity (65%), shared labels (25%) and title terms (10%). Explicit citations appear separately. Stale and missing rows get lexical recommendations. Removed and stale targets are excluded. Queries use bilingual terms, note sections and the neighbors of strong matches. There is no live query encoder.

## Packaging

Run `python scripts/package_pages.py` after a full render with `cwebp` on PATH. The script prints a fresh staging directory under `.cache/`. It leaves source and Quarto output untouched. It converts eligible PNG figures to full-resolution lossless WebP only when smaller and updates HTML including lightbox references. Standalone image URLs may gain a `.webp` suffix. Authorized downloads retain their paths and SHA-256. Review the staged site locally before publishing. Generated discovery assets and model caches stay out of Git.

The Pages workflow builds public indexes with standard-library Python, runs regression checks, renders the site and uploads the staged tree. Do not add model weights, note downloads or private state to global Quarto resources.

## Validation snapshot

The local December 2026 catalog contained 243 papers, 35 notes and one blog share. The index joined 62 explicit citation edges, 29 curated topics and 1,535 directed semantic neighbors. 268 resources matched at least one curated topic. Records without a match remain searchable by category. Local hierarchical clustering suggested 33 groups containing at least three records. No headings were changed automatically.

| Check | Measurement |
| --- | --- |
| Original rendered website | 81,153,408 bytes across 100 pages and supporting assets |
| Staged Pages artifact | 47,451,702 bytes across 104 pages and supporting assets, down 41.5% |
| Compatibility | All 100 previous page paths and content IDs retained, 558 localized index destinations checked |
| Lossless images | 224 conversions matched the source RGBA pixels exactly, 14 PNG files retained |
| Public search data | 106,566 bytes for records plus topic definitions, gzipped |
| JavaScript | 12,936 bytes across all six custom modules, gzipped |
| Full render | 39.4 s before changes, 40.8 s with 104 pages in a local comparison |
| Single search page render | Median 2.36 s over five warm runs |
| Model cache | 2,303 new segments on the first run, zero on a repeat |
| Search quality | 40 of 40 curated regression queries returned an expected result in the top five |
| Local homepage | Five runs at each width, median LCP 40 ms at 375 px and 44 ms at 1440 px, maximum CLS 0.051 |

The search cases are regression fixtures selected from the catalog during development. They do not estimate accuracy for unseen queries. Exact titles can identify both a paper and its reading note. Both get the maximum title score. An arXiv number disambiguates the paper.

The browser checks used local HTTP and headless Chrome with external requests blocked. The local paint timings exclude network fonts and CDN scripts. They do not measure production performance. Full renders still process every source. The development time savings come from targeted previews, unchanged output timestamps and local vector caching.

An AI-assisted title review of the top five neighbors counted records addressing the same technique, model family or research question. DeepSeek-V4, GRPO loss, recursive self-improvement and FlashMemory each had five relevant results. Agentic RL trajectories, Qwen-VL and KL divergence each had four. Skill design had three. That gives 35 of 40 in this small, hand-picked sample. Broad skill-design and agent-training queries still produced weak matches. Independent relevance labels were unavailable.
