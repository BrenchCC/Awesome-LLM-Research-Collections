# Awesome LLM Research Collections

Current user instructions take precedence over skill instructions. Preserve security, permissions and downstream formats. Resolve consequential conflicts before making the affected change. Keep unrelated edits intact.

## Choose the source

Use the matching project skill in your client's skills directory. The links below open the same requirements for both clients. Consult only the sections that apply.

| Requested result | Editable source and skill |
| --- | --- |
| Add, correct or classify papers | Both README catalogs, `repo-readme-paper-curator`. See [entries](docs/curation/papers.md) and [classification](docs/curation/taxonomy.md). |
| Write, translate or migrate notes, revise prose or curate evidence archives | Paired `notes/{en,zh}/<topic>/<slug>/index.qmd`, `repo-notes-site-curator`. See [notes](docs/curation/notes.md). |
| Convert or correct a TeX lecture | `repo-tex-lecture-note-curator` for fidelity, then the same note rules. [Downloads](docs/curation/downloads.md) require an explicit request. |
| Add or update a blog recommendation | `data/blog_shares.json`, `repo-blog-share-curator`. See [blog records](docs/curation/blogs.md). |
| Recommend an existing note on XHS | `repo-note-xhs-recommender`. Return [Chinese copy](docs/curation/xhs.md) only. No edits, images, build or publication. |

## Shared constraints

- Preserve bilingual parity. Classify agent design, use and evaluation under `agents` for notes or Agents Application for papers. Agentic RL, rewards, rollout data, token masks/log probabilities and credit assignment belong to `reinforcement-learning` when training is the contribution.
- Keep `README.md` and `README.zh-CN.md` aligned. Paper entries use local HTML icon links. Generate Notes and Blogs sections from their sources. Keep Notes / 笔记 immediately before Blogs / 博客 in both contents lists. Preserve other generators' sections and links.
- Keep `index.qmd` and `zh/index.qmd` as three-entry hubs for Papers, Notes and Blogs. Categories and recent papers belong on `papers/{en,zh}/index.qmd`. Retain card layouts, `styles.css`, `assets/favicon.svg` and `assets/icons/`. Change `_quarto.yml` only for affected render paths or navigation.
- For source or generator changes use [generation and checks](docs/curation/checks.md). A README write requires the whole shared check sequence. Check rendered math and figures when affected. Do not edit or commit `_site/` or `.quarto/`. Limit changes under `.codex/`, `.claude/`, `.omc/` and `.omx/` to tooling tasks.
- For local Python, use `conda_env` from ignored `.codex/project.local.json` with `conda run -n <env> python ...`. Respect any required host confirmation. If the value is absent, ask before running Python. Keep README examples portable with `python` and `pip`.
- Protect credentials and existing work. Confirm scope before deletion, payment, irreversible changes or external publication. A file on disk grants no permission to distribute it. Preserve authorized attachment links and original bytes unless instructed otherwise.
- Commit, push, trigger Actions or apply Wiki changes only with explicit authorization. Relevant pushes to `main` can publish Pages and automatically apply Wiki changes. For [mirror operations](docs/curation/checks.md#feishu-wiki), review the plan before manual writes. Never claim or delete nodes by title.

## Contributions

Keep diffs focused and avoid formatting churn. Prefer one paper batch per PR and Conventional Commits (`docs`, `chore`, `style`). Explain affected sections, classification and taxonomy changes, bilingual contents updates, regeneration and render results. For blog changes include the blog write and check status. Identify failed or unverified checks and distinguish local work from remote delivery.
