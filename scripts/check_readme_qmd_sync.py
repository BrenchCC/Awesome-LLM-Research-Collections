import os
import sys
import logging
import argparse
from pathlib import Path

sys.path.append(os.getcwd())

from catalog.output import write_or_check
from catalog.papers import (
    README_TITLE_EN,
    README_TITLE_ZH,
    CATEGORY_SLUGS,
    LINK_ICONS,
    PAPER_LABELS,
    LINK_KINDS,
    LINK_KIND_ORDER,
    LINK_LABELS_BY_LANGUAGE,
    SOURCE_ICON_LINK_PATTERN,
    SOURCE_EMPTY_LINK_PATTERN,
    SOURCE_TEXT_LINK_PATTERN,
    Link,
    Paper,
    CollectionSummary,
    LanguageConfig,
    LABELS_EN,
    LABELS_ZH,
    CATEGORY_DESCRIPTIONS_EN,
    CATEGORY_DESCRIPTIONS_ZH,
    LANGUAGE_CONFIGS,
    slugify,
    parse_readme,
    canonical_link_kind,
    paper_catalog_rows,
    validate_readme_source,
    all_papers,
    catalog_records,
    validate_bilingual_catalog
)
from catalog.render import (
    yaml_quote,
    paper_count_text,
    link_icon,
    render_resource_link,
    render_language_switch,
    note_summary,
    blog_summary,
    render_paper_card,
    category_index_href,
    render_category_card,
    render_recent_item,
    collection_href,
    render_collection_metric,
    render_collection_card,
    generate_home_index,
    generate_papers_index,
    group_by_subcategory,
    category_language_href,
    generate_category_page,
    expected_files_for_config
)

logger = logging.getLogger(__name__)


def parse_args():
    """Parse command-line arguments.

    No parameters.
    """
    parser = argparse.ArgumentParser(
        description = "Check or regenerate localized Quarto qmd pages from README paper entries."
    )
    parser.add_argument(
        "--write",
        action = "store_true",
        help = "Write generated qmd pages instead of only checking them."
    )
    parser.add_argument(
        "--language",
        choices = ["all", "en", "zh"],
        default = "all",
        help = "Language set to check or regenerate."
    )
    parser.add_argument(
        "--readme",
        default = None,
        help = "Optional custom README path for legacy single-language checks."
    )
    return parser.parse_args()


def selected_configs(args):
    """Select language configurations for the current command.

    Parameters:
        args: Parsed command-line arguments.
    """
    if args.readme:
        config = LANGUAGE_CONFIGS["en"]
        return [
            LanguageConfig(
                key = config.key,
                readme_path = args.readme,
                index_path = config.index_path,
                papers_dir = config.papers_dir,
                site_title = config.site_title,
                site_description = config.site_description,
                description_label = config.description_label,
                skipped_headings = config.skipped_headings,
                category_descriptions = config.category_descriptions,
                labels = config.labels,
                asset_prefix = config.asset_prefix
            )
        ]

    if args.language == "all":
        return [LANGUAGE_CONFIGS["en"], LANGUAGE_CONFIGS["zh"]]

    return [LANGUAGE_CONFIGS[args.language]]


def validate_sources(args):
    """Validate selected README sources before checking generated pages.

    Parameters:
        args: Parsed command-line arguments.
    """
    errors = []
    for config in selected_configs(args):
        errors.extend(
            validate_readme_source(
                readme_path = Path(config.readme_path),
                config = config
            )
        )

    if not errors and args.readme is None and args.language == "all":
        errors.extend(
            validate_bilingual_catalog(
                english_config = LANGUAGE_CONFIGS["en"],
                chinese_config = LANGUAGE_CONFIGS["zh"]
            )
        )

    return errors


def expected_files(args):
    """Build the expected qmd file map.

    Parameters:
        args: Parsed command-line arguments.
    """
    files = {}
    for config in selected_configs(args):
        files.update(expected_files_for_config(config))
    return files


def main():
    """Run the sync checker.

    No parameters.
    """
    args = parse_args()
    source_errors = validate_sources(args)
    if source_errors:
        for error in source_errors:
            logger.error(error)
        return 1

    files = expected_files(args)
    out_of_sync = write_or_check(
        files = files,
        write = args.write
    )

    if args.write:
        logger.info("Wrote %d qmd files", len(files))
        return 0

    if out_of_sync:
        logger.error("QMD pages are out of sync: %s", ", ".join(out_of_sync))
        return 1

    logger.info("QMD pages are in sync")
    return 0


if __name__ == "__main__":
    logging.basicConfig(
        level = logging.INFO,
        format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers = [logging.StreamHandler()]
    )
    raise SystemExit(main())
