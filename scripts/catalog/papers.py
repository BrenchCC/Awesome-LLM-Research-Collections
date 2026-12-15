"""Read catalog entries and validate resource and translation parity."""

import os
import re
import sys
from pathlib import Path

sys.path.append(os.getcwd())

from .models import Link, Paper, CollectionSummary, LanguageConfig
from .taxonomy import (
    LABELS_EN,
    LABELS_ZH,
    CATEGORY_SLUGS,
    README_TITLE_EN,
    README_TITLE_ZH,
    LANGUAGE_CONFIGS,
    CATEGORY_DESCRIPTIONS_EN,
    CATEGORY_DESCRIPTIONS_ZH,
    slugify
)


LINK_ICONS = {
    "Paper": "arxiv.svg",
    "论文": "arxiv.svg",
    "Project": "project.svg",
    "项目": "project.svg",
    "Code": "github.svg",
    "代码": "github.svg",
    "Hugging Face": "huggingface.svg",
}

PAPER_LABELS = {"Paper", "论文"}

LINK_KINDS = {
    "Paper": "paper",
    "论文": "paper",
    "Project": "project",
    "项目": "project",
    "Code": "code",
    "代码": "code",
    "Hugging Face": "hugging_face",
}

LINK_KIND_ORDER = {
    "paper": 0,
    "project": 1,
    "code": 2,
    "hugging_face": 3,
}

LINK_LABELS_BY_LANGUAGE = {
    "en": {
        "Paper",
        "Project",
        "Code",
        "Hugging Face"
    },
    "zh": {
        "论文",
        "项目",
        "代码",
        "Hugging Face"
    },
}

SOURCE_ICON_LINK_PATTERN = re.compile(
    r'^  <a href="([^"]+)"><img src="assets/icons/([^"]+)" '
    r'alt="([^"]+)" width="20"></a>$'
)

SOURCE_EMPTY_LINK_PATTERN = re.compile(
    r'^\s*<a\b[^>]*>\s*</a>\s*$'
)

SOURCE_TEXT_LINK_PATTERN = re.compile(
    r'^\s+\[\[([^\]]+)\]\(([^)]+)\)\]\]?\s*$'
)


def parse_readme(readme_path, config):
    """Parse README paper entries into category collections.

    Parameters:
        readme_path: Path to the source README file.
        config: Language-specific parsing configuration.
    """
    category_order = []
    papers_by_category = {}
    current_category = None
    current_subcategory = None
    current_paper = None
    lines = readme_path.read_text(encoding = "utf-8").splitlines()
    description_pattern = (
        r"^\s+\*\*" + re.escape(config.description_label) + r"\*\*: (.+?) \\\s*$"
    )

    for line in lines:
        top_match = re.match(r"^# (.+)$", line)
        if top_match:
            heading = top_match.group(1).strip()
            current_paper = None
            current_subcategory = None
            if heading in config.skipped_headings:
                current_category = None
                continue

            current_category = heading
            if current_category not in papers_by_category:
                papers_by_category[current_category] = []
                category_order.append(current_category)
            continue

        if current_category is None:
            continue

        sub_match = re.match(r"^## (.+)$", line)
        if sub_match:
            current_subcategory = sub_match.group(1).strip()
            current_paper = None
            continue

        title_match = re.match(
            r"^- \*\*(.+)\*\* \((\d{4}\.\d{2})\) \\\s*$",
            line
        )
        if title_match:
            current_paper = Paper(
                title = title_match.group(1).strip(),
                date = title_match.group(2),
                description = "",
                links = [],
                category = current_category,
                subcategory = current_subcategory
            )
            papers_by_category[current_category].append(current_paper)
            continue

        if current_paper is None:
            continue

        desc_match = re.match(description_pattern, line)
        if desc_match:
            current_paper.description = desc_match.group(1).strip()
            continue

        html_icon_link_match = SOURCE_ICON_LINK_PATTERN.match(line)
        if html_icon_link_match:
            url = html_icon_link_match.group(1).strip()
            label = html_icon_link_match.group(3).strip()
            current_paper.links.append(
                Link(
                    label = label,
                    url = url
                )
            )

    return category_order, papers_by_category


def canonical_link_kind(label):
    """Return the language-independent resource kind.

    Parameters:
        label: Localized resource label.
    """
    return LINK_KINDS.get(label)


def paper_catalog_rows(readme_path, config):
    """Return numbered lines that belong to paper categories.

    Parameters:
        readme_path: Source README path.
        config: Language-specific parsing configuration.
    """
    lines = readme_path.read_text(encoding = "utf-8").splitlines()
    rows = []
    active = False
    for line_number, line in enumerate(lines, start = 1):
        top_match = re.match(r"^# (.+)$", line)
        if top_match:
            active = top_match.group(1).strip() not in config.skipped_headings
            continue
        if active:
            rows.append((line_number, line))
    return lines, rows


def validate_readme_source(readme_path, config):
    """Validate canonical paper formatting in one README source.

    Parameters:
        readme_path: Source README path.
        config: Language-specific parsing configuration.
    """
    errors = []
    lines, rows = paper_catalog_rows(readme_path, config)
    expected_title = f"# {config.skipped_headings[0]}"
    if not lines or lines[0] != expected_title:
        errors.append(f"{readme_path}:1: expected document title {expected_title!r}")

    title_pattern = re.compile(r"^- \*\*(.+)\*\* \(\d{4}\.\d{2}\)(.*)$")
    description_pattern = re.compile(
        r"^  \*\*" + re.escape(config.description_label) + r"\*\*: (.*)$"
    )
    for line_number, line in rows:
        location = f"{readme_path}:{line_number}"
        if line != line.rstrip():
            errors.append(f"{location}: trailing whitespace in paper catalog")

        title_match = title_pattern.match(line)
        if title_match:
            if title_match.group(2) != " \\":
                errors.append(f"{location}: paper title must end with a space and backslash")
            if line_number > 1 and lines[line_number - 2] != "":
                errors.append(f"{location}: expected a blank line before paper entry")
            continue
        if line.lstrip().startswith("- **"):
            errors.append(f"{location}: malformed paper title line")
            continue

        if description_pattern.match(line):
            if not line.endswith(" \\"):
                errors.append(
                    f"{location}: paper description must end with a space and backslash"
                )
            continue
        if line.lstrip().startswith(f"**{config.description_label}**:"):
            errors.append(f"{location}: malformed paper description line")
            continue

        if SOURCE_EMPTY_LINK_PATTERN.match(line):
            errors.append(f"{location}: empty resource anchor is not allowed")
            continue
        if SOURCE_TEXT_LINK_PATTERN.match(line):
            errors.append(f"{location}: paper resources must use HTML icon links")
            continue

        if re.match(r"^\s*<a\b", line):
            icon_match = SOURCE_ICON_LINK_PATTERN.match(line)
            if not icon_match:
                errors.append(f"{location}: malformed paper resource link")
                continue
            url, icon, label = icon_match.groups()
            if label not in LINK_LABELS_BY_LANGUAGE[config.key]:
                errors.append(f"{location}: invalid {config.key} resource label {label!r}")
                continue
            expected_icon = link_icon(Link(label = label, url = url))
            if icon != expected_icon:
                errors.append(
                    f"{location}: {label} must use assets/icons/{expected_icon}"
                )
        elif line.lstrip().startswith("["):
            errors.append(f"{location}: paper resources must use HTML icon links")

    category_order, papers_by_category = parse_readme(readme_path, config)
    papers = all_papers(category_order, papers_by_category)
    if not category_order:
        errors.append(f"{readme_path}: paper catalog must contain at least one category")
    if not papers:
        errors.append(f"{readme_path}: paper catalog must contain at least one paper")

    paper_urls = {}
    for paper in papers:
        kinds = [canonical_link_kind(link.label) for link in paper.links]
        if not paper.description:
            errors.append(f"{readme_path}: missing description for {paper.title}")
        if any(kind is None for kind in kinds):
            continue
        if kinds.count("paper") != 1:
            errors.append(f"{readme_path}: expected one Paper resource for {paper.title}")
        if len(kinds) != len(set(kinds)):
            errors.append(f"{readme_path}: duplicate resource kind for {paper.title}")
        if kinds != sorted(kinds, key = LINK_KIND_ORDER.get):
            errors.append(f"{readme_path}: invalid resource order for {paper.title}")
        for link, kind in zip(paper.links, kinds):
            if kind != "paper":
                continue
            if link.url in paper_urls:
                errors.append(
                    f"{readme_path}: duplicate Paper URL for {paper.title} "
                    f"and {paper_urls[link.url]}: {link.url}"
                )
            else:
                paper_urls[link.url] = paper.title

    return errors


def all_papers(category_order, papers_by_category):
    """Flatten category-indexed papers.

    Parameters:
        category_order: Ordered list of top-level category names.
        papers_by_category: Mapping from category name to paper entries.
    """
    papers = []
    for category in category_order:
        papers.extend(papers_by_category.get(category, []))
    return papers


def catalog_records(config):
    """Build language-independent records in README order.

    Parameters:
        config: Language-specific parsing configuration.
    """
    category_order, papers_by_category = parse_readme(Path(config.readme_path), config)
    records = []
    for paper in all_papers(category_order, papers_by_category):
        resources = tuple(
            (canonical_link_kind(link.label), link.url)
            for link in paper.links
        )
        paper_url = next(url for kind, url in resources if kind == "paper")
        records.append(
            (
                paper_url,
                slugify(paper.category),
                slugify(paper.subcategory) if paper.subcategory else "",
                paper.title,
                paper.date,
                resources
            )
        )
    return records


def validate_bilingual_catalog(english_config, chinese_config):
    """Validate structural and resource parity across both README catalogs.

    Parameters:
        english_config: English parsing configuration.
        chinese_config: Chinese parsing configuration.
    """
    errors = []
    english_records = catalog_records(english_config)
    chinese_records = catalog_records(chinese_config)
    if len(english_records) != len(chinese_records):
        return [
            "Bilingual paper count mismatch: "
            f"{len(english_records)} != {len(chinese_records)}"
        ]

    field_names = [
        "Paper URL",
        "category",
        "subcategory",
        "title",
        "date",
        "resources"
    ]
    for english_record, chinese_record in zip(english_records, chinese_records):
        paper_url = english_record[0]
        for field_name, english_value, chinese_value in zip(
            field_names,
            english_record,
            chinese_record
        ):
            if english_value != chinese_value:
                errors.append(
                    f"Bilingual {field_name} mismatch near {paper_url}: "
                    f"{english_value!r} != {chinese_value!r}"
                )
    return errors


def link_icon(link):
    """Choose the local icon for a resource link.

    Parameters:
        link: Parsed resource link.
    """
    if link.label in PAPER_LABELS and "arxiv.org" not in link.url:
        return "paper.svg"
    return LINK_ICONS.get(link.label, "project.svg")
