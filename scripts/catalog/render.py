import os
import sys
import html
from pathlib import Path

sys.path.append(os.getcwd())

from .blogs import load_blog_shares
from .notes import LANGUAGE_CONFIGS, scan_notes
from .models import CollectionSummary
from .taxonomy import slugify
from .papers import link_icon, all_papers, parse_readme


def yaml_quote(text):
    """Quote text for a simple YAML scalar.

    Parameters:
        text: Text value to quote.
    """
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def paper_count_text(count, config):
    """Format a localized paper-count label.

    Parameters:
        count: Number of papers.
        config: Language-specific rendering configuration.
    """
    if config.key == "zh":
        return f"{count} {config.labels['paper_plural']}"

    unit = config.labels["paper_singular"] if count == 1 else config.labels["paper_plural"]
    return f"{count} {unit}"


def render_resource_link(link, prefix):
    """Render one paper resource link as HTML.

    Parameters:
        link: Parsed resource link.
        prefix: Relative path prefix from the current qmd file to repository root.
    """
    icon = link_icon(link)
    label = html.escape(link.label)
    url = html.escape(link.url, quote = True)
    icon_path = f"{prefix}assets/icons/{icon}"
    return (
        f'<a class="resource-link" href="{url}" target="_blank" rel="noopener">'
        f'<img src="{icon_path}" alt="" aria-hidden="true" />{label}</a>'
    )


def render_language_switch(config, href):
    """Render a compact language switch link.

    Parameters:
        config: Language-specific rendering configuration.
        href: Relative URL to the alternate-language page.
    """
    return (
        '<div class="language-switch">'
        f'<a href="{html.escape(href, quote = True)}">{html.escape(config.labels["language_label"])}</a>'
        '</div>'
    )


def note_summary(config):
    """Summarize notes for the language in config."""
    notes = scan_notes(LANGUAGE_CONFIGS[config.key])
    return CollectionSummary(
        len(notes), len({n.topic for n in notes}), max((n.date for n in notes), default = "N/A")
    )


def blog_summary():
    """Summarize validated blog records for the home page."""
    blogs = load_blog_shares()
    return CollectionSummary(
        len(blogs), len({b.blog_url for b in blogs}), max((b.date for b in blogs), default = "N/A")
    )


def render_paper_card(paper, prefix):
    """Render one paper card.

    Parameters:
        paper: Parsed paper entry.
        prefix: Relative path prefix from the current qmd file to repository root.
    """
    title = html.escape(paper.title)
    description = html.escape(paper.description)
    section = html.escape(paper.subcategory or paper.category)
    date = html.escape(paper.date)
    links = "\n".join(render_resource_link(link, prefix) for link in paper.links)

    return f"""<article class="paper-card" id="{slugify(paper.title)}">
  <div class="paper-meta">
    <span>{date}</span>
    <span>{section}</span>
  </div>
  <h3>{title}</h3>
  <p>{description}</p>
  <div class="paper-links">
{links}
  </div>
</article>"""


def category_index_href(category, config, context = "home"):
    """Build a category URL from a generated index page.

    Parameters:
        category: Top-level category name.
        config: Language-specific rendering configuration.
        context: Page context that owns the link.
    """
    slug = slugify(category)
    if context == "papers":
        return f"{slug}.html"
    if config.key == "zh":
        return f"../papers/zh/{slug}.html"
    return f"papers/en/{slug}.html"


def render_category_card(category, papers, config, context = "home"):
    """Render one homepage category card.

    Parameters:
        category: Top-level category name.
        papers: Papers under the category.
        config: Language-specific rendering configuration.
        context: Page context that owns the link.
    """
    description = config.category_descriptions.get(category, config.site_description)
    subcategories = sorted({paper.subcategory for paper in papers if paper.subcategory})
    subcategory_text = "、".join(subcategories) if config.key == "zh" else ", ".join(subcategories)
    subcategory_text = subcategory_text if subcategory_text else config.labels["direct_collection"]
    latest = max((paper.date for paper in papers), default = config.labels["no_papers"])
    href = category_index_href(
        category = category,
        config = config,
        context = context
    )
    return f"""<a class="category-card" href="{href}">
  <span class="category-count">{paper_count_text(len(papers), config)}</span>
  <h3>{html.escape(category)}</h3>
  <p>{html.escape(description)}</p>
  <div class="category-foot">
    <span>{html.escape(latest)}</span>
    <span>{html.escape(subcategory_text)}</span>
  </div>
</a>"""


def render_recent_item(paper, config, context = "home"):
    """Render one recent-paper row.

    Parameters:
        paper: Parsed paper entry.
        config: Language-specific rendering configuration.
        context: Page context that owns the link.
    """
    category = html.escape(paper.category)
    title = html.escape(paper.title)
    date = html.escape(paper.date)
    paper_slug = slugify(paper.title)
    href = (
        f"{category_index_href(paper.category, config, context = context)}"
        f"#{paper_slug}"
    )
    return f"""<a class="recent-row" href="{href}">
  <span>{date}</span>
  <strong>{title}</strong>
  <em>{category}</em>
</a>"""


def collection_href(collection, config):
    """Build a collection-card URL for the homepage.

    Parameters:
        collection: Collection key to link.
        config: Language-specific rendering configuration.
    """
    hrefs = {
        "papers": {
            "en": "papers/en/index.html",
            "zh": "../papers/zh/index.html",
        },
        "notes": {
            "en": "notes/en/index.html",
            "zh": "../notes/zh/index.html",
        },
        "blogs": {
            "en": "blogs/en/index.html",
            "zh": "../blogs/zh/index.html",
        },
    }
    return hrefs[collection][config.key]


def render_collection_metric(value, label):
    """Render one collection-card metric.

    Parameters:
        value: Metric value to display.
        label: Metric label to display.
    """
    return (
        '<span>'
        f'<strong>{html.escape(str(value))}</strong>'
        f'{html.escape(label)}'
        '</span>'
    )


def render_collection_card(collection, title, description, metrics, config):
    """Render one homepage collection card.

    Parameters:
        collection: Collection key used for styling and links.
        title: Localized card title.
        description: Localized card description.
        metrics: List of value-label metric tuples.
        config: Language-specific rendering configuration.
    """
    metric_markup = "\n    ".join(
        render_collection_metric(value, label)
        for value, label in metrics
    )
    return f"""<a class="collection-card collection-card-{collection}" href="{collection_href(collection, config)}">
  <span class="collection-kicker">{html.escape(collection.upper())}</span>
  <h2>{html.escape(title)}</h2>
  <p>{html.escape(description)}</p>
  <div class="collection-metrics">
    {metric_markup}
  </div>
  <span class="collection-action">{html.escape(config.labels["open_collection"])}</span>
</a>"""


def generate_home_index(category_order, papers_by_category, config):
    """Generate the Quarto homepage.

    Parameters:
        category_order: Ordered list of top-level category names.
        papers_by_category: Mapping from category name to paper entries.
        config: Language-specific rendering configuration.
    """
    papers = all_papers(category_order, papers_by_category)
    recent_papers = sorted(papers, key = lambda paper: paper.date, reverse = True)[:8]
    latest_month = recent_papers[0].date if recent_papers else "N/A"
    notes = note_summary(config)
    blogs = blog_summary()
    switch = render_language_switch(config, config.labels["language_href"])
    search = "搜索" if config.key == "zh" else "Search"
    hint = "输入论文名、技术主题或 arXiv ID" if config.key == "zh" else "Title, topic or arXiv ID"
    search_url = "../search/zh/index.html" if config.key == "zh" else "search/en/index.html"
    collection_cards = "\n".join(
        [
            render_collection_card(
                collection = "papers",
                title = config.labels["papers_title"],
                description = config.labels["papers_summary"],
                metrics = [
                    (len(papers), config.labels["papers"]),
                    (len(category_order), config.labels["categories"]),
                ],
                config = config
            ),
            render_collection_card(
                collection = "notes",
                title = config.labels["notes_title"],
                description = config.labels["notes_summary"],
                metrics = [
                    (notes.count, config.labels["notes"]),
                    (notes.secondary_count, config.labels["topics"]),
                ],
                config = config
            ),
            render_collection_card(
                collection = "blogs",
                title = config.labels["blogs_title"],
                description = config.labels["blogs_summary"],
                metrics = [
                    (blogs.count, config.labels["blogs"]),
                    (blogs.latest, config.labels["latest_blog"]),
                ],
                config = config
            ),
        ]
    )

    return f"""---
title: {yaml_quote(config.site_title)}
page-layout: full
toc: false
---

```{{=html}}
<section class="home-intro home-hub">
  {switch}
  <p class="eyebrow">{html.escape(config.labels["home_eyebrow"])}</p>
  <h1 class="home-title">{html.escape(config.labels["home_title"])}</h1>
  <p class="lede">{html.escape(config.labels["home_lede"])}</p>
  <form class="find" action="{search_url}" role="search">
    <input type="search" name="q" placeholder="{hint}" aria-label="{hint}">
    <kbd>⌘ K</kbd>
    <button>{search}</button>
  </form>
  <nav class="chips" id="popular" aria-label="{search}"></nav>
  <div class="stat-strip">
    <div><strong>{len(papers)}</strong><span>{html.escape(config.labels["papers"])}</span></div>
    <div><strong>{notes.count}</strong><span>{html.escape(config.labels["notes"])}</span></div>
    <div><strong>{blogs.count}</strong><span>{html.escape(config.labels["blogs"])}</span></div>
    <div><strong>{latest_month}</strong><span>{html.escape(config.labels["latest_paper"])}</span></div>
  </div>
</section>

<section class="section-block">
  <div class="section-heading">
    <p class="eyebrow">{html.escape(config.labels["home_collections_eyebrow"])}</p>
    <h2>{html.escape(config.labels["home_collections"])}</h2>
  </div>
  <div class="collection-grid">
{collection_cards}
  </div>
</section>
```
"""


def generate_papers_index(category_order, papers_by_category, config):
    """Generate the paper overview page.

    Parameters:
        category_order: Ordered list of top-level category names.
        papers_by_category: Mapping from category name to paper entries.
        config: Language-specific rendering configuration.
    """
    papers = all_papers(category_order, papers_by_category)
    recent_papers = sorted(papers, key = lambda paper: paper.date, reverse = True)[:8]
    latest_month = recent_papers[0].date if recent_papers else "N/A"
    resource_count = sum(len(paper.links) for paper in papers)
    category_cards = "\n".join(
        render_category_card(
            category = category,
            papers = papers_by_category.get(category, []),
            config = config,
            context = "papers"
        )
        for category in category_order
    )
    recent_rows = "\n".join(
        render_recent_item(
            paper = paper,
            config = config,
            context = "papers"
        )
        for paper in recent_papers
    )
    switch_href = "../zh/index.html" if config.key == "en" else "../en/index.html"
    switch = render_language_switch(config, switch_href)

    return f"""---
title: {yaml_quote(config.labels["paper_index_title"])}
page-layout: full
toc: false
---

```{{=html}}
<section class="category-hero papers-overview-hero">
  {switch}
  <p class="eyebrow">{html.escape(config.labels["paper_index_eyebrow"])}</p>
  <p class="category-summary">{html.escape(config.labels["paper_index_lede"])}</p>
  <div class="stat-strip">
    <div><strong>{len(papers)}</strong><span>{html.escape(config.labels["papers"])}</span></div>
    <div><strong>{len(category_order)}</strong><span>{html.escape(config.labels["categories"])}</span></div>
    <div><strong>{resource_count}</strong><span>{html.escape(config.labels["resource_links"])}</span></div>
    <div><strong>{latest_month}</strong><span>{html.escape(config.labels["latest_month"])}</span></div>
  </div>
</section>

<section class="section-block">
  <div class="section-heading">
    <p class="eyebrow">{html.escape(config.labels["browse"])}</p>
    <h2>{html.escape(config.labels["research_categories"])}</h2>
  </div>
  <div class="category-grid">
{category_cards}
  </div>
</section>

<section class="section-block">
  <div class="section-heading">
    <p class="eyebrow">{html.escape(config.labels["recent_eyebrow"])}</p>
    <h2>{html.escape(config.labels["recent_papers"])}</h2>
  </div>
  <div class="recent-list">
{recent_rows}
  </div>
</section>
```
"""


def group_by_subcategory(papers, config):
    """Group papers by visible section name.

    Parameters:
        papers: Papers from one top-level category.
        config: Language-specific rendering configuration.
    """
    groups = []
    group_index = {}
    for paper in papers:
        name = paper.subcategory or config.labels["featured"]
        if name not in group_index:
            group_index[name] = []
            groups.append((name, group_index[name]))
        group_index[name].append(paper)
    return groups


def category_language_href(category, config):
    """Build the alternate-language URL for a category page.

    Parameters:
        category: Top-level category name.
        config: Language-specific rendering configuration.
    """
    slug = slugify(category)
    if config.key == "zh":
        return f"../en/{slug}.html"
    return f"../zh/{slug}.html"


def generate_category_page(category, papers, config):
    """Generate one category Quarto page.

    Parameters:
        category: Top-level category name.
        papers: Papers under the category.
        config: Language-specific rendering configuration.
    """
    description = config.category_descriptions.get(category, config.site_description)
    groups = group_by_subcategory(papers, config)
    total_links = sum(len(paper.links) for paper in papers)
    latest = max((paper.date for paper in papers), default = config.labels["no_papers"])
    nav_links = "\n".join(
        f'<a href="#{slugify(group_name)}">{html.escape(group_name)}</a>'
        for group_name, _ in groups
    )
    if not nav_links:
        nav_links = f'<span class="empty-note">{html.escape(config.labels["empty_note"])}</span>'

    sections = []
    for group_name, group_papers in groups:
        cards = "\n".join(render_paper_card(paper, config.asset_prefix) for paper in group_papers)
        sections.append(
            f"""<section class="paper-section" id="{slugify(group_name)}">
  <div class="section-heading compact">
    <p class="eyebrow">{paper_count_text(len(group_papers), config)}</p>
    <h2>{html.escape(group_name)}</h2>
  </div>
  <div class="paper-grid">
{cards}
  </div>
</section>"""
        )

    if not sections:
        sections.append(
            f"""<section class="paper-section">
  <p class="empty-state">{html.escape(config.labels["empty_state"])}</p>
</section>"""
        )

    switch = render_language_switch(config, category_language_href(category, config))

    return f"""---
title: {yaml_quote(category)}
description: {yaml_quote(description)}
page-layout: full
toc: false
---

```{{=html}}
<section class="category-hero">
  {switch}
  <p class="eyebrow">{html.escape(config.labels["research_category"])}</p>
  <p class="category-summary">{html.escape(description)}</p>
  <div class="stat-strip compact-strip">
    <div><strong>{len(papers)}</strong><span>{html.escape(config.labels["papers"])}</span></div>
    <div><strong>{total_links}</strong><span>{html.escape(config.labels["resource_links"])}</span></div>
    <div><strong>{latest}</strong><span>{html.escape(config.labels["latest_month"])}</span></div>
  </div>
  <nav class="section-nav" aria-label="{html.escape(config.labels["subcategories"])}">
    {nav_links}
  </nav>
</section>

{chr(10).join(sections)}
```
"""


def expected_files_for_config(config):
    """Build the expected qmd file map for one language.

    Parameters:
        config: Language-specific rendering configuration.
    """
    readme_path = Path(config.readme_path)
    category_order, papers_by_category = parse_readme(readme_path, config)
    files = {
        config.index_path: generate_home_index(
            category_order = category_order,
            papers_by_category = papers_by_category,
            config = config
        ),
        f"{config.papers_dir}/index.qmd": generate_papers_index(
            category_order = category_order,
            papers_by_category = papers_by_category,
            config = config
        ),
    }
    for category in category_order:
        files[f"{config.papers_dir}/{slugify(category)}.qmd"] = generate_category_page(
            category = category,
            papers = papers_by_category.get(category, []),
            config = config
        )
    return files
