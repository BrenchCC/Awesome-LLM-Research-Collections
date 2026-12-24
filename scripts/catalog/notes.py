from pathlib import Path
from typing import Dict, List
from dataclasses import dataclass
from datetime import date as date_type


REQUIRED_METADATA = [
    "title",
    "date",
    "date-modified",
    "description",
    "author",
    "order",
    "note_type",
    "topic",
    "tags",
]

NOTE_TYPE_ORDER = [
    "paper-reading",
    "technical-reflection",
]


@dataclass
class Note:
    language: str
    source_path: Path
    relative_path: Path
    title: str
    date: str
    date_modified: str
    description: str
    author: str
    order: int
    note_type: str
    topic: str
    tags: List[str]


@dataclass
class LanguageConfig:
    key: str
    notes_dir: Path
    index_path: Path
    readme_path: Path
    site_title: str
    hero_eyebrow: str
    hero_summary: str
    notes_label: str
    topics_label: str
    latest_label: str
    created_label: str
    updated_label: str
    browse_label: str
    no_notes_label: str
    readme_heading: str
    readme_description_label: str
    readme_empty_label: str
    readme_note_label: str
    readme_alt_label: str
    contents_lines: List[str]
    section_labels: Dict[str, str]


LANGUAGE_CONFIGS = {
    "en": LanguageConfig(
        key = "en",
        notes_dir = Path("notes/en"),
        index_path = Path("notes/en/index.qmd"),
        readme_path = Path("README.md"),
        site_title = "Notes",
        hero_eyebrow = "Research notes",
        hero_summary = "Bilingual notes for paper readings and technical reflections around LLM research and engineering.",
        notes_label = "Notes",
        topics_label = "Topics",
        latest_label = "Latest creation",
        created_label = "Created",
        updated_label = "Updated",
        browse_label = "Browse",
        no_notes_label = "No notes yet.",
        readme_heading = "# Notes",
        readme_description_label = "Description",
        readme_empty_label = "No notes yet.",
        readme_note_label = "Note",
        readme_alt_label = "中文",
        contents_lines = [
            "- [Notes](#notes)",
            "  - [Paper Readings](#paper-readings)",
            "  - [Technical Reflections](#technical-reflections)",
        ],
        section_labels = {
            "paper-reading": "Paper Readings",
            "technical-reflection": "Technical Reflections",
        }
    ),
    "zh": LanguageConfig(
        key = "zh",
        notes_dir = Path("notes/zh"),
        index_path = Path("notes/zh/index.qmd"),
        readme_path = Path("README.zh-CN.md"),
        site_title = "笔记",
        hero_eyebrow = "研究笔记",
        hero_summary = "围绕 LLM 研究与工程实践整理的双语论文解读和技术思考。",
        notes_label = "笔记",
        topics_label = "主题",
        latest_label = "最近创建",
        created_label = "创建",
        updated_label = "更新",
        browse_label = "浏览",
        no_notes_label = "暂无笔记。",
        readme_heading = "# 笔记",
        readme_description_label = "描述",
        readme_empty_label = "暂无笔记。",
        readme_note_label = "笔记",
        readme_alt_label = "English",
        contents_lines = [
            "- [笔记](#笔记)",
            "  - [论文解读](#论文解读)",
            "  - [技术思考](#技术思考)",
        ],
        section_labels = {
            "paper-reading": "论文解读",
            "technical-reflection": "技术思考",
        }
    ),
}


def strip_yaml_value(value):
    """Strip a simple YAML scalar value.

    Parameters:
        value: Raw scalar value after the front matter key delimiter.
    """
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        return value[1:-1]
    return value


def parse_front_matter(path):
    """Parse simple front matter from a qmd file.

    Parameters:
        path: Source qmd path to read.
    """
    lines = path.read_text(encoding = "utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError(f"{path} is missing YAML front matter")

    end_index = None
    for index, line in enumerate(lines[1:], start = 1):
        if line.strip() == "---":
            end_index = index
            break

    if end_index is None:
        raise ValueError(f"{path} has unterminated YAML front matter")

    metadata = {}
    list_key = None
    for line in lines[1:end_index]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if list_key and line.startswith("  - "):
            metadata[list_key].append(strip_yaml_value(line[4:]))
            continue
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = strip_yaml_value(value)
        if value:
            metadata[key] = value
            list_key = None
        else:
            metadata[key] = []
            list_key = key

    missing = [key for key in REQUIRED_METADATA if key not in metadata]
    if missing:
        raise ValueError(f"{path} is missing note metadata: {', '.join(missing)}")

    if metadata["note_type"] not in NOTE_TYPE_ORDER:
        allowed = ", ".join(NOTE_TYPE_ORDER)
        raise ValueError(f"{path} has unsupported note_type: {metadata['note_type']} (allowed: {allowed})")

    try:
        metadata["order"] = int(metadata["order"])
    except ValueError as error:
        raise ValueError(f"{path} has non-integer order: {metadata['order']}") from error

    parsed_dates = {}
    for field in ["date", "date-modified"]:
        try:
            parsed_dates[field] = date_type.fromisoformat(metadata[field])
        except ValueError as error:
            raise ValueError(
                f"{path} has invalid {field}: {metadata[field]} (expected YYYY-MM-DD)"
            ) from error

    if parsed_dates["date-modified"] < parsed_dates["date"]:
        raise ValueError(
            f"{path} has date-modified earlier than date: "
            f"{metadata['date-modified']} < {metadata['date']}"
        )

    if not metadata["tags"]:
        raise ValueError(f"{path} has no tags")

    return metadata


def scan_notes(config):
    """Scan note qmd files for one language.

    Parameters:
        config: Language-specific notes configuration.
    """
    notes = []
    if not config.notes_dir.exists():
        return notes

    for path in sorted(config.notes_dir.rglob("*.qmd")):
        if path == config.index_path:
            continue
        relative_path = path.relative_to(config.notes_dir)
        if len(relative_path.parts) != 3 or path.name != "index.qmd":
            raise ValueError(f"Expected <topic>/<slug>/index.qmd: {path}")
        metadata = parse_front_matter(path)
        notes.append(
            Note(
                language = config.key,
                source_path = path,
                relative_path = relative_path,
                title = metadata["title"],
                date = metadata["date"],
                date_modified = metadata["date-modified"],
                description = metadata["description"],
                author = metadata["author"],
                order = metadata["order"],
                note_type = metadata["note_type"],
                topic = metadata["topic"],
                tags = metadata["tags"]
            )
        )

    return notes


def validate_bilingual_pairs(notes_by_language):
    """Validate that English and Chinese notes are paired.

    Parameters:
        notes_by_language: Mapping from language key to scanned note records.
    """
    en_notes = {note.relative_path: note for note in notes_by_language["en"]}
    zh_notes = {note.relative_path: note for note in notes_by_language["zh"]}

    missing_en = sorted(zh_notes.keys() - en_notes.keys())
    missing_zh = sorted(en_notes.keys() - zh_notes.keys())
    if missing_en or missing_zh:
        details = []
        if missing_en:
            details.append("missing English: " + ", ".join(path.as_posix() for path in missing_en))
        if missing_zh:
            details.append("missing Chinese: " + ", ".join(path.as_posix() for path in missing_zh))
        raise ValueError("Bilingual note pairs are incomplete: " + "; ".join(details))

    for relative_path, en_note in en_notes.items():
        zh_note = zh_notes[relative_path]
        comparable_fields = [
            "date",
            "date_modified",
            "author",
            "order",
            "note_type",
            "topic",
            "tags",
        ]
        for field in comparable_fields:
            if getattr(en_note, field) != getattr(zh_note, field):
                raise ValueError(
                    f"Bilingual note metadata mismatch for {relative_path}: {field}"
                )
