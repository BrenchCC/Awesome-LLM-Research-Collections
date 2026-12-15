import re
import json
from typing import List
from pathlib import Path
from datetime import date
from urllib.parse import urlparse
from dataclasses import dataclass


DATA_PATH = Path("data/blog_shares.json")

REQUIRED_FIELDS = [
    "slug",
    "date",
    "title_en",
    "title_zh",
    "description_en",
    "description_zh",
    "blog_url",
    "github_url",
]


@dataclass
class BlogShare:
    slug: str
    date: str
    title_en: str
    title_zh: str
    description_en: str
    description_zh: str
    blog_url: str
    github_url: str


@dataclass
class LanguageConfig:
    key: str
    readme_path: Path
    index_path: Path
    site_title: str
    hero_eyebrow: str
    hero_summary: str
    latest_label: str
    entries_label: str
    source_label: str
    browse_label: str
    section_label: str
    readme_heading: str
    readme_description_label: str
    readme_empty_label: str
    readme_blog_label: str
    readme_github_label: str
    contents_lines: List[str]
    card_type_label: str


LANGUAGE_CONFIGS = {
    "en": LanguageConfig(
        key = "en",
        readme_path = Path("README.md"),
        index_path = Path("blogs/en/index.qmd"),
        site_title = "Blogs",
        hero_eyebrow = "Curated blogs",
        hero_summary = "Selected technical blog posts and long-form essays worth tracking alongside the paper catalog.",
        latest_label = "Latest date",
        entries_label = "Blogs",
        source_label = "Sources",
        browse_label = "Browse",
        section_label = "Latest Blogs",
        readme_heading = "# Blogs",
        readme_description_label = "Description",
        readme_empty_label = "No blogs yet.",
        readme_blog_label = "Blog",
        readme_github_label = "GitHub",
        contents_lines = [
            "- [Blogs](#blogs)",
        ],
        card_type_label = "Blog"
    ),
    "zh": LanguageConfig(
        key = "zh",
        readme_path = Path("README.zh-CN.md"),
        index_path = Path("blogs/zh/index.qmd"),
        site_title = "博客",
        hero_eyebrow = "博客",
        hero_summary = "与论文目录并行整理的技术博客、长文和研究分享。",
        latest_label = "最新日期",
        entries_label = "博客",
        source_label = "来源",
        browse_label = "浏览",
        section_label = "最新博客",
        readme_heading = "# 博客",
        readme_description_label = "描述",
        readme_empty_label = "暂无博客。",
        readme_blog_label = "博客",
        readme_github_label = "GitHub",
        contents_lines = [
            "- [博客](#博客)",
        ],
        card_type_label = "博客"
    ),
}


def validate_url(value, field, slug):
    """Validate one URL field.

    Parameters:
        value: URL string to validate.
        field: Field name used in error messages.
        slug: Blog-share slug used in error messages.
    """
    parsed = urlparse(value)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ValueError(f"{slug} has invalid {field}: {value}")


def validate_item(item, index):
    """Validate one raw blog-share record.

    Parameters:
        item: Raw JSON object for one blog share.
        index: Item position used in error messages.
    """
    if not isinstance(item, dict):
        raise ValueError(f"Blog-share item {index} must be an object")

    item_fields = set(item.keys())
    required_fields = set(REQUIRED_FIELDS)
    missing = sorted(required_fields - item_fields)
    extra = sorted(item_fields - required_fields)
    if missing:
        raise ValueError(f"Blog-share item {index} is missing fields: {', '.join(missing)}")
    if extra:
        raise ValueError(f"Blog-share item {index} has unknown fields: {', '.join(extra)}")

    slug = item["slug"]
    if not re.match(r"^[a-z0-9]+(?:-[a-z0-9]+)*$", slug):
        raise ValueError(f"Blog-share item {index} has invalid slug: {slug}")

    try:
        date.fromisoformat(item["date"])
    except ValueError as error:
        raise ValueError(f"{slug} has invalid date: {item['date']}") from error

    text_fields = [
        "title_en",
        "title_zh",
        "description_en",
        "description_zh",
        "blog_url",
    ]
    for field in text_fields:
        if not isinstance(item[field], str) or not item[field].strip():
            raise ValueError(f"{slug} has empty {field}")

    if not isinstance(item["github_url"], str):
        raise ValueError(f"{slug} has non-string github_url")

    validate_url(
        value = item["blog_url"],
        field = "blog_url",
        slug = slug
    )
    if item["github_url"]:
        validate_url(
            value = item["github_url"],
            field = "github_url",
            slug = slug
        )
        if "github.com" not in urlparse(item["github_url"]).netloc.lower():
            raise ValueError(f"{slug} github_url must point to github.com")

    return BlogShare(
        slug = slug,
        date = item["date"],
        title_en = item["title_en"].strip(),
        title_zh = item["title_zh"].strip(),
        description_en = item["description_en"].strip(),
        description_zh = item["description_zh"].strip(),
        blog_url = item["blog_url"].strip(),
        github_url = item["github_url"].strip()
    )


def load_blog_shares():
    """Load and validate blog shares from JSON.

    No parameters.
    """
    raw_data = json.loads(DATA_PATH.read_text(encoding = "utf-8"))
    if not isinstance(raw_data, list):
        raise ValueError(f"{DATA_PATH} must contain a list")

    blog_shares = [
        validate_item(
            item = item,
            index = index
        )
        for index, item in enumerate(raw_data, start = 1)
    ]

    seen_slugs = set()
    seen_blog_urls = set()
    for blog_share in blog_shares:
        if blog_share.slug in seen_slugs:
            raise ValueError(f"Duplicate blog-share slug: {blog_share.slug}")
        if blog_share.blog_url in seen_blog_urls:
            raise ValueError(f"Duplicate blog_url: {blog_share.blog_url}")
        seen_slugs.add(blog_share.slug)
        seen_blog_urls.add(blog_share.blog_url)

    return sorted(blog_shares, key = lambda blog_share: blog_share.date, reverse = True)


def title_for_language(blog_share, config):
    """Return the localized title for one blog share.

    Parameters:
        blog_share: Blog-share metadata record.
        config: Language-specific rendering configuration.
    """
    return blog_share.title_zh if config.key == "zh" else blog_share.title_en


def description_for_language(blog_share, config):
    """Return the localized description for one blog share.

    Parameters:
        blog_share: Blog-share metadata record.
        config: Language-specific rendering configuration.
    """
    return blog_share.description_zh if config.key == "zh" else blog_share.description_en
