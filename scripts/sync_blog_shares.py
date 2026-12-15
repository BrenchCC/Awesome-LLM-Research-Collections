import os
import sys
import html
import logging
import argparse
from pathlib import Path

sys.path.append(os.getcwd())

from catalog.output import write_or_check
from catalog.blogs import (
    DATA_PATH,
    REQUIRED_FIELDS,
    BlogShare,
    LanguageConfig,
    LANGUAGE_CONFIGS,
    validate_url,
    validate_item,
    load_blog_shares,
    title_for_language,
    description_for_language
)

logger = logging.getLogger(__name__)


def parse_args():
    """Parse command-line arguments.

    No parameters.
    """
    parser = argparse.ArgumentParser(
        description = "Generate and check bilingual blogs README sections and Quarto indexes."
    )
    parser.add_argument(
        "--write",
        action = "store_true",
        help = "Write generated blogs files instead of only checking them."
    )
    return parser.parse_args()


def render_readme_entry(blog_share, config):
    """Render one README blog-share entry.

    Parameters:
        blog_share: Blog-share metadata record.
        config: Language-specific rendering configuration.
    """
    lines = [
        f"- **{title_for_language(blog_share, config)}** ({blog_share.date}) \\",
        f"  **{config.readme_description_label}**: {description_for_language(blog_share, config)} \\",
        f"  [[{config.readme_blog_label}]({blog_share.blog_url})]",
    ]
    if blog_share.github_url:
        lines.append(f"  [[{config.readme_github_label}]({blog_share.github_url})]")
    return "\n".join(lines)


def generate_readme_section(blog_shares, config):
    """Generate one README blog-share section.

    Parameters:
        blog_shares: Validated blog-share metadata records.
        config: Language-specific rendering configuration.
    """
    lines = [config.readme_heading, ""]
    if not blog_shares:
        lines.append(config.readme_empty_label)
        return "\n".join(lines).rstrip() + "\n"

    entries = [
        render_readme_entry(
            blog_share = blog_share,
            config = config
        )
        for blog_share in blog_shares
    ]
    lines.append("\n\n".join(entries))
    return "\n".join(lines).rstrip() + "\n"


def update_contents_section(content, config):
    """Update one README contents list with blog-share links.

    Parameters:
        content: Original README content.
        config: Language-specific rendering configuration.
    """
    lines = content.splitlines()
    contents_heading = "# Contents" if config.key == "en" else "# 目录"
    try:
        start_index = lines.index(contents_heading)
    except ValueError:
        raise ValueError(f"{config.readme_path} is missing {contents_heading}") from None

    end_index = None
    for index in range(start_index + 1, len(lines)):
        if lines[index].startswith("# "):
            end_index = index
            break

    if end_index is None:
        raise ValueError(f"{config.readme_path} has no content after {contents_heading}")

    old_block = lines[start_index + 1:end_index]
    remove_set = set(config.contents_lines)
    new_block = [line for line in old_block if line not in remove_set]
    while new_block and new_block[-1] == "":
        new_block.pop()
    new_block.extend(config.contents_lines)
    new_block.append("")

    updated = lines[:start_index + 1] + new_block + lines[end_index:]
    return "\n".join(updated).rstrip() + "\n"


def replace_readme_section(content, blog_section, config):
    """Replace or append one README blog-share section.

    Parameters:
        content: README content after contents-list normalization.
        blog_section: Generated blog-share section.
        config: Language-specific rendering configuration.
    """
    lines = content.splitlines()
    try:
        start_index = lines.index(config.readme_heading)
    except ValueError:
        prefix = "\n".join(lines).rstrip()
        return prefix + "\n\n" + blog_section

    end_index = len(lines)
    for index in range(start_index + 1, len(lines)):
        if lines[index].startswith("# "):
            end_index = index
            break

    prefix = lines[:start_index]
    while prefix and prefix[-1] == "":
        prefix.pop()
    suffix = lines[end_index:]
    joined = "\n".join(prefix).rstrip()
    if joined:
        joined += "\n\n"
    joined += blog_section.rstrip()
    if suffix:
        joined += "\n\n" + "\n".join(suffix).rstrip()
    return joined.rstrip() + "\n"


def expected_readme(blog_shares, config):
    """Build the expected README content for one language.

    Parameters:
        blog_shares: Validated blog-share metadata records.
        config: Language-specific rendering configuration.
    """
    content = config.readme_path.read_text(encoding = "utf-8")
    content = update_contents_section(
        content = content,
        config = config
    )
    blog_section = generate_readme_section(
        blog_shares = blog_shares,
        config = config
    )
    return replace_readme_section(
        content = content,
        blog_section = blog_section,
        config = config
    )


def render_resource_link(label, url, icon, prefix):
    """Render one resource link for a blog card.

    Parameters:
        label: Visible link label.
        url: Link URL.
        icon: Local icon filename.
        prefix: Relative path prefix from the index page to the repository root.
    """
    icon_path = f"{prefix}assets/icons/{icon}"
    return (
        f'<a class="resource-link" href="{html.escape(url, quote = True)}" target="_blank" rel="noopener">'
        f'<img src="{html.escape(icon_path, quote = True)}" alt="" aria-hidden="true" />{html.escape(label)}</a>'
    )


def render_blog_card(blog_share, config):
    """Render one blog card for the Quarto index page.

    Parameters:
        blog_share: Blog-share metadata record.
        config: Language-specific rendering configuration.
    """
    links = [
        render_resource_link(
            label = config.readme_blog_label,
            url = blog_share.blog_url,
            icon = "project.svg",
            prefix = "../../"
        )
    ]
    if blog_share.github_url:
        links.append(
            render_resource_link(
                label = config.readme_github_label,
                url = blog_share.github_url,
                icon = "github.svg",
                prefix = "../../"
            )
        )

    return f"""<article class="paper-card" id="{html.escape(blog_share.slug, quote = True)}">
  <div class="paper-meta">
    <span>{html.escape(blog_share.date)}</span>
    <span>{html.escape(config.card_type_label)}</span>
  </div>
  <h3>{html.escape(title_for_language(blog_share, config))}</h3>
  <p>{html.escape(description_for_language(blog_share, config))}</p>
  <div class="paper-links">
{chr(10).join(links)}
  </div>
</article>"""


def generate_index(blog_shares, config):
    """Generate one blog-share Quarto index page.

    Parameters:
        blog_shares: Validated blog-share metadata records.
        config: Language-specific rendering configuration.
    """
    latest = max((blog_share.date for blog_share in blog_shares), default = "N/A")
    cards = "\n".join(
        render_blog_card(
            blog_share = blog_share,
            config = config
        )
        for blog_share in blog_shares
    )
    content = (
        f'<p class="empty-state">{html.escape(config.readme_empty_label)}</p>'
        if not cards
        else f'<div class="paper-grid">\n{cards}\n  </div>'
    )

    return f"""---
title: "{config.site_title}"
page-layout: full
toc: false
---

```{{=html}}
<section class="category-hero">
  <p class="eyebrow">{html.escape(config.hero_eyebrow)}</p>
  <p class="category-summary">{html.escape(config.hero_summary)}</p>
  <div class="stat-strip compact-strip">
    <div><strong>{len(blog_shares)}</strong><span>{html.escape(config.entries_label)}</span></div>
    <div><strong>{len(blog_shares)}</strong><span>{html.escape(config.source_label)}</span></div>
    <div><strong>{html.escape(latest)}</strong><span>{html.escape(config.latest_label)}</span></div>
  </div>
</section>

<section class="paper-section">
  <div class="section-heading compact">
    <p class="eyebrow">{html.escape(config.browse_label)}</p>
    <h2>{html.escape(config.section_label)}</h2>
  </div>
  {content}
</section>
```
"""


def expected_files(blog_shares):
    """Build the expected generated file map.

    Parameters:
        blog_shares: Validated blog-share metadata records.
    """
    files = {}
    for config in LANGUAGE_CONFIGS.values():
        files[config.index_path] = generate_index(
            blog_shares = blog_shares,
            config = config
        )
        files[config.readme_path] = expected_readme(
            blog_shares = blog_shares,
            config = config
        )
    return files


def main():
    """Run the blog-share sync checker.

    No parameters.
    """
    args = parse_args()
    blog_shares = load_blog_shares()
    files = expected_files(blog_shares)
    out_of_sync = write_or_check(
        files = files,
        write = args.write
    )

    if args.write:
        logger.info("Wrote %d generated blogs files", len(files))
        return 0

    if out_of_sync:
        logger.error("Blogs files are out of sync: %s", ", ".join(out_of_sync))
        return 1

    logger.info("Blogs files are in sync")
    return 0


if __name__ == "__main__":
    logging.basicConfig(
        level = logging.INFO,
        format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers = [logging.StreamHandler()]
    )
    raise SystemExit(main())
