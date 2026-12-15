from dataclasses import dataclass
from typing import Dict, List, Optional


@dataclass
class Link:
    label: str
    url: str


@dataclass
class Paper:
    title: str
    date: str
    description: str
    links: List[Link]
    category: str
    subcategory: Optional[str]


@dataclass
class CollectionSummary:
    count: int
    secondary_count: int
    latest: str


@dataclass
class LanguageConfig:
    key: str
    readme_path: str
    index_path: str
    papers_dir: str
    site_title: str
    site_description: str
    description_label: str
    skipped_headings: List[str]
    category_descriptions: Dict[str, str]
    labels: Dict[str, str]
    asset_prefix: str
