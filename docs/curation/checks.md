# Generation and checks

Paths and command examples start at the repository root. Apply [local execution rules](../../AGENTS.md#shared-constraints). For read-only questions and copywriting, do not regenerate content. For instruction-only edits, verify links, metadata, client parity and the diff. Website checks apply when the corresponding inputs change.

## Generated files

| Changed source | Regeneration | Owned outputs |
| --- | --- | --- |
| Paired notes and note metadata | `python scripts/sync_notes.py --write` | Both README Notes sections and `notes/{en,zh}/index.qmd` |
| Blog data | `python scripts/sync_blog_shares.py --write` | Both README Blogs sections and `blogs/{en,zh}/index.qmd` |
| Paper catalogs, contents or homepage statistics | `python scripts/check_readme_qmd_sync.py --write` | `index.qmd`, `zh/index.qmd`, both paper overviews and category QMD pages |

Run the paper/homepage writer after the affected note or blog writers so counts and latest dates reflect the final sources. For mixed changes, refresh the homepage once after all source edits. Fix invalid source data at its owner. Never patch generated output to mask drift.

## Shared checks

After writing either README or changing a catalog, paired note, blog, contents list or generator, use the [Pages build](../../.github/workflows/quarto-gh-pages.yml) order. Finish all writes first.

```bash
python scripts/check_readme_qmd_sync.py
python scripts/sync_notes.py
python scripts/sync_blog_shares.py
python scripts/check_note_attachments.py
python scripts/build_search.py
node tests/search.mjs
node tests/evidence.mjs
quarto render --no-execute
```

When content changes, refresh [local recommendations](discovery.md) before building the search index. Check the staged Pages copy separately after image or packaging changes.

The local attachment check validates the same metadata as CI without packaging it. If a checker reports drift, correct the affected source or use its owning generator's `--write` mode, refresh dependent outputs and restart the checks. Attachment validation has no write mode. Verify generator idempotence when changing generator behavior. Repeating a write on unchanged input must produce no second diff or reorder other sections.

Render before pushing site changes, including navigation, shared styles and assets. Review both languages for working links, headings and layout. For figure changes inspect [images and Mermaid](notes.md#figures) in the rendered pages. Pages deploys from the successful build artifact. A local render does not verify deployment.

## Math

Use `$...$` inline. Paper bullets allow only inline math. Elsewhere, use fenced `math` blocks for GitHub Markdown and paired `$$` lines for Quarto display formulas. A generator targeting both formats emits each syntax separately. Use `\mathrm` in place of `\operatorname` and `\lt` / `\gt` for mathematical comparisons.

After QMD math changes, inspect the rendered pages from `quarto render --no-execute`. Search the affected HTML for `<pre class="math"` and `class="math display"`. Expect zero intended formulas rendered as code and one display element per display formula. A successful build alone cannot detect literal LaTeX.

## Feishu Wiki

GitHub `main` owns the existing private space `Awesome LLM Research Collections`. Reuse its application and membership. The mirror reads both README paper catalogs, note QMD pairs and blog JSON. Introductions describe subject and purpose. Keep source path and commit in the neutral document-information footer. Managed body edits can be overwritten. Honor the [same attachment authorization](downloads.md) in all outputs.

Run both local checks below for TeX lecture conversions and changes to the synchronizer or its conversion logic. For other mirrored content, check local conversion when markup, assets, attachments or links affect the mirror. Run the relevant tests for changed behavior.

```bash
python -m unittest discover -s tests -v
python scripts/sync_feishu_wiki.py --check
```

The [Wiki workflow](../../.github/workflows/feishu-wiki-sync.yml) checks papers, notes, attachments and blogs in that order before tests and local conversion. A shared local check already completed against the same sources need not be repeated for the second workflow.

- For remote access, recovery or rotation consult the [operations guide](../feishu-wiki-sync.md). Use lark-cli `1.0.86` and `rsvg-convert`. Required settings are `LARKSUITE_CLI_APP_ID`, `LARKSUITE_CLI_APP_SECRET`, `LARKSUITE_CLI_BRAND=feishu` and `FEISHU_WIKI_SPACE_ID`. Actions uses Secrets `FEISHU_APP_ID`, `FEISHU_APP_SECRET` and Variable `FEISHU_WIKI_SPACE_ID`. Never print or commit credentials or pass a secret as a command argument.
- `--check` is local. `--plan` reads nodes, the homepage manifest and candidate Docx revisions. Inspect the exact changes before an authorized local `--apply`. For manual Actions use `gh workflow run feishu-wiki-sync.yml --ref main -f mode=plan`, inspect its result and use `mode=apply` only with authorization.
- Relevant pushes to `main` and cron `0 4 * * *` (12:00 Asia/Shanghai) run `apply` automatically. Unpushed work is outside the mirror. Verify the final Actions result, remote pages and manifest for remote delivery. Check for an automatic run before considering another write.
- For refactoring `scripts/feishu_wiki_sync/` or reorganizing `tests/test_feishu_wiki_*.py`, consult the [code guide](../feishu-wiki-sync-code-guide.md). Keep reads at four or fewer, writes to different bodies at two or fewer, and structural and homepage writes serial. Bound transient retries. Commit the successful homepage manifest last.
- The homepage manifest alone establishes ownership. Do not edit it by hand or delete unmanaged content. Stop on duplicate titles, corrupt manifests, moved managed nodes, revision conflicts or unknown children at deletion targets. Preserve v1 migration by light audit on apply. In v2, `obj_edit_time` filters non-home candidates. Missing or unreliable values require revision checks. Revisions decide conflicts. Preserve recovery checkpoints and zero writes on unchanged runs.
