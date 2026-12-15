import re
import html
import json
import logging
import argparse
from pathlib import Path
from dataclasses import dataclass
from typing import Dict, List, Optional

logger = logging.getLogger(__name__)


README_TITLE_EN = "Awesome-LLM-Research-Collections"
README_TITLE_ZH = "Awesome LLM 研究论文合集"

CATEGORY_SLUGS = {
    "Attention": "attention",
    "注意力机制": "attention",
    "LLMs": "llms",
    "大语言模型": "llms",
    "Multimodal LLMs": "multimodal-llms",
    "多模态大模型": "multimodal-llms",
    "Embeddings": "embeddings",
    "嵌入模型": "embeddings",
    "Structured Data": "structured-data",
    "结构化数据": "structured-data",
    "Training": "training",
    "训练": "training",
    "Reinforcement Learning": "reinforcement-learning",
    "强化学习": "reinforcement-learning",
    "Agents Application": "agents-application",
    "智能体应用": "agents-application",
    "Vision": "vision",
    "视觉": "vision",
    "Auto-Prompt": "auto-prompt",
    "自动提示": "auto-prompt",
    "Attention Architecture": "attention-architecture",
    "注意力架构": "attention-architecture",
    "Retrieval Heads": "retrieval-heads",
    "检索头": "retrieval-heads",
    "Foundation Models": "foundation-models",
    "基础模型": "foundation-models",
    "Inference": "inference",
    "推理": "inference",
    "Interpretability": "interpretability",
    "可解释性": "interpretability",
    "Detection": "detection",
    "检测": "detection",
    "Evaluation": "evaluation",
    "评测": "evaluation",
    "Vision-Language": "vision-language",
    "视觉语言": "vision-language",
    "Video Generation": "video-generation",
    "视频生成": "video-generation",
    "Multimodal Reasoning": "multimodal-reasoning",
    "多模态推理": "multimodal-reasoning",
    "VLA": "vla",
    "视觉-语言-动作": "vla",
    "SFT": "sft",
    "监督微调": "sft",
    "SFT Methods": "sft-methods",
    "监督微调方法": "sft-methods",
    "Data Preparation": "data-preparation",
    "数据准备": "data-preparation",
    "Optimization": "optimization",
    "优化": "optimization",
    "Distillation": "distillation",
    "蒸馏": "distillation",
    "Policy Optimization": "policy-optimization",
    "策略优化": "policy-optimization",
    "Reward Modeling": "reward-modeling",
    "奖励建模": "reward-modeling",
    "Video Generation RL": "video-generation-rl",
    "视频生成强化学习": "video-generation-rl",
    "Multimodal RL": "multimodal-rl",
    "多模态强化学习": "multimodal-rl",
    "Reasoning RL": "reasoning-rl",
    "推理强化学习": "reasoning-rl",
    "Agentic RL": "agentic-rl",
    "智能体强化学习": "agentic-rl",
    "VLA RL": "vla-rl",
    "视觉-语言-动作强化学习": "vla-rl",
    "Computer Use": "computer-use",
    "计算机使用": "computer-use",
    "AI Research": "ai-research",
    "AI 研究": "ai-research",
    "Tool Use": "tool-use",
    "工具调用": "tool-use",
    "Web Agents": "web-agents",
    "网络智能体": "web-agents",
    "Data Agents": "data-agents",
    "数据智能体": "data-agents",
    "Agent Skills": "agent-skills",
    "智能体技能": "agent-skills",
    "Agent Development": "agent-development",
    "智能体开发": "agent-development",
    "Agent Evaluation": "agent-evaluation",
    "智能体评测": "agent-evaluation",
    "Memory": "memory",
    "记忆": "memory",
    "Vision Encoders": "vision-encoders",
    "视觉编码器": "vision-encoders",
    "Generative Visual Perception": "generative-visual-perception",
    "生成式视觉感知": "generative-visual-perception",
    "Object Detection": "object-detection",
    "目标检测": "object-detection",
    "Semantic Correspondence": "semantic-correspondence",
    "语义对应": "semantic-correspondence",
    "Prompt Optimization": "prompt-optimization",
    "提示优化": "prompt-optimization",
    "Judge Prompting": "judge-prompting",
    "评测器提示": "judge-prompting",
    "Featured": "featured",
    "精选": "featured",
}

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


LABELS_EN = {
    "home_title": "Awesome LLM Research Collections",
    "home_eyebrow": "LLM research notes",
    "home_lede": "A shared knowledge index for LLM research, collecting paper entries, reading notes, and technical essays for sustained review and reference.",
    "home_collections": "Shared Collections",
    "home_collections_eyebrow": "Research sharing",
    "papers_title": "Papers",
    "papers_summary": "A topic-indexed catalog of LLM, multimodal, training, reinforcement learning, agent, and prompting research.",
    "notes_title": "Notes",
    "notes_summary": "Paper readings and technical reflections shared as reusable research notes.",
    "blogs_title": "Blog Shares",
    "blogs_summary": "Selected technical essays and research writeups worth tracking alongside the paper catalog.",
    "papers": "Papers",
    "notes": "Notes",
    "blogs": "Blog shares",
    "categories": "Categories",
    "topics": "Topics",
    "sources": "Sources",
    "resource_links": "Resource links",
    "latest_month": "Latest month",
    "latest_paper": "Latest paper",
    "latest_note": "Latest note",
    "latest_blog": "Latest share",
    "open_collection": "Open index",
    "browse": "Browse",
    "paper_index_title": "Papers",
    "paper_index_eyebrow": "Research atlas",
    "paper_index_lede": "Browse the paper catalog by research category or jump into the newest curated entries.",
    "research_categories": "Research Categories",
    "recent_eyebrow": "Fresh index",
    "recent_papers": "Recent Papers",
    "research_category": "Research category",
    "subcategories": "Subcategories",
    "direct_collection": "Direct collection",
    "no_papers": "No papers yet",
    "empty_note": "New papers will appear here after curation.",
    "empty_state": "No papers have been curated in this category yet.",
    "featured": "Featured",
    "paper_singular": "paper",
    "paper_plural": "papers",
    "language_href": "zh/index.html",
    "language_label": "中文",
}

LABELS_ZH = {
    "home_title": "Awesome LLM 研究论文合集",
    "home_eyebrow": "LLM 研究笔记",
    "home_lede": "面向大模型研究的知识分享索引，系统整理论文条目、阅读笔记与技术札记，便于持续复盘、归档与查阅。",
    "home_collections": "知识分类",
    "home_collections_eyebrow": "内容分享",
    "papers_title": "论文",
    "papers_summary": "按主题整理的大模型、多模态、训练、强化学习、智能体与提示优化研究目录。",
    "notes_title": "笔记",
    "notes_summary": "围绕论文阅读和工程实践沉淀的技术笔记与研究分享。",
    "blogs_title": "博客分享",
    "blogs_summary": "与论文目录并行追踪的技术长文、研究分享和工程观察。",
    "papers": "论文",
    "notes": "笔记",
    "blogs": "博客分享",
    "categories": "分类",
    "topics": "主题",
    "sources": "来源",
    "resource_links": "资源链接",
    "latest_month": "最新月份",
    "latest_paper": "最新论文",
    "latest_note": "最新笔记",
    "latest_blog": "最新分享",
    "open_collection": "进入索引",
    "browse": "浏览",
    "paper_index_title": "论文",
    "paper_index_eyebrow": "研究图谱",
    "paper_index_lede": "按研究分类浏览论文目录，或快速查看近期收录条目。",
    "research_categories": "研究分类",
    "recent_eyebrow": "最新索引",
    "recent_papers": "近期论文",
    "research_category": "研究分类",
    "subcategories": "子分类",
    "direct_collection": "直接收录",
    "no_papers": "暂无论文",
    "empty_note": "新论文会在整理后显示在这里。",
    "empty_state": "该分类暂未收录论文。",
    "featured": "精选",
    "paper_singular": "篇论文",
    "paper_plural": "篇论文",
    "language_href": "../index.html",
    "language_label": "English",
}

CATEGORY_DESCRIPTIONS_EN = {
    "Attention": "Transformer internals, attention variants, KV/cache behavior, and depth-wise information flow.",
    "LLMs": "Foundation model reports, inference methods, long-context language modeling, coding, and reasoning systems.",
    "Multimodal LLMs": "Vision-language, video-language, and VLA research that connects perception with language reasoning.",
    "Embeddings": "Representation learning, retrieval, semantic matching, and embedding model research.",
    "Structured Data": "Foundation models and methods for tabular and other structured data.",
    "Training": "Reusable training recipes, SFT methods, data selection, distillation, and optimization practice.",
    "SFT": "Supervised fine-tuning methods, data recipes, token weighting, and reasoning generalization studies.",
    "Reinforcement Learning": "Reward modeling, RLHF-style optimization, reasoning RL, agent RL, and VLA policy learning.",
    "Agents Application": "Agent systems, tool use, memory, AI research workflows, and reusable skill ecosystems.",
    "Vision": "Computer vision methods that are useful background for modern multimodal systems.",
    "Auto-Prompt": "Prompt optimization, evaluator prompting, prompt ensembles, and test-time prompt learning.",
}

CATEGORY_DESCRIPTIONS_ZH = {
    "注意力机制": "围绕 Transformer 内部机制、注意力变体、KV 缓存行为和跨层信息流的研究。",
    "大语言模型": "基础模型报告、推理方法、长上下文语言建模、代码与推理系统研究。",
    "多模态大模型": "连接视觉、视频、动作与语言推理的多模态理解和生成研究。",
    "嵌入模型": "面向检索、语义匹配、表示学习和嵌入模型训练的研究。",
    "结构化数据": "面向表格等结构化数据的基础模型与方法研究。",
    "训练": "可复用训练配方、监督微调、数据选择、蒸馏和优化实践。",
    "监督微调": "监督微调方法、数据配方、token 加权和推理泛化研究。",
    "强化学习": "奖励建模、RLHF 类优化、推理强化学习、智能体强化学习和 VLA 策略学习。",
    "智能体应用": "智能体系统、工具调用、记忆、AI 研究工作流和可复用技能生态。",
    "视觉": "对现代多模态系统有参考价值的计算机视觉方法。",
    "自动提示": "提示词优化、评测器提示、提示集成和测试时提示学习。",
}

LANGUAGE_CONFIGS = {
    "en": LanguageConfig(
        key = "en",
        readme_path = "README.md",
        index_path = "index.qmd",
        papers_dir = "papers/en",
        site_title = "Awesome LLM Research Collections",
        site_description = "A curated collection of LLM research papers, projects, code, and model resources.",
        description_label = "Description",
        skipped_headings = [README_TITLE_EN, "Contents", "Notes", "Blogs"],
        category_descriptions = CATEGORY_DESCRIPTIONS_EN,
        labels = LABELS_EN,
        asset_prefix = "../../"
    ),
    "zh": LanguageConfig(
        key = "zh",
        readme_path = "README.zh-CN.md",
        index_path = "zh/index.qmd",
        papers_dir = "papers/zh",
        site_title = README_TITLE_ZH,
        site_description = "LLM 论文、项目、代码与模型资源的中文精选合集。",
        description_label = "描述",
        skipped_headings = [README_TITLE_ZH, "目录", "笔记", "博客"],
        category_descriptions = CATEGORY_DESCRIPTIONS_ZH,
        labels = LABELS_ZH,
        asset_prefix = "../../"
    ),
}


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


def slugify(text):
    """Create a stable lowercase slug.

    Parameters:
        text: Source text to convert into a URL/file slug.
    """
    if text in CATEGORY_SLUGS:
        return CATEGORY_SLUGS[text]

    slug = text.lower()
    slug = re.sub(r"[^a-z0-9]+", "-", slug)
    return slug.strip("-")


def yaml_quote(text):
    """Quote text for a simple YAML scalar.

    Parameters:
        text: Text value to quote.
    """
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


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


def link_icon(link):
    """Choose the local icon for a resource link.

    Parameters:
        link: Parsed resource link.
    """
    if link.label in PAPER_LABELS and "arxiv.org" not in link.url:
        return "paper.svg"
    return LINK_ICONS.get(link.label, "project.svg")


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


def parse_simple_front_matter(path):
    """Parse simple key-value front matter from a qmd file.

    Parameters:
        path: QMD file path to inspect.
    """
    lines = path.read_text(encoding = "utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}

    metadata = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
            value = value[1:-1]
        metadata[key.strip()] = value

    return metadata


def note_summary(config):
    """Summarize notes for the homepage.

    Parameters:
        config: Language-specific rendering configuration.
    """
    notes_dir = Path("notes") / config.key
    if not notes_dir.exists():
        return CollectionSummary(
            count = 0,
            secondary_count = 0,
            latest = "N/A"
        )

    dates = []
    topics = set()
    for path in sorted(notes_dir.rglob("*.qmd")):
        if path.name == "index.qmd":
            continue
        metadata = parse_simple_front_matter(path)
        if metadata.get("date"):
            dates.append(metadata["date"])
        if metadata.get("topic"):
            topics.add(metadata["topic"])

    return CollectionSummary(
        count = len(dates),
        secondary_count = len(topics),
        latest = max(dates, default = "N/A")
    )


def blog_summary():
    """Summarize blog shares for the homepage.

    No parameters.
    """
    path = Path("data/blog_shares.json")
    if not path.exists():
        return CollectionSummary(
            count = 0,
            secondary_count = 0,
            latest = "N/A"
        )

    raw_items = json.loads(path.read_text(encoding = "utf-8"))
    if not isinstance(raw_items, list):
        return CollectionSummary(
            count = 0,
            secondary_count = 0,
            latest = "N/A"
        )

    dates = [
        item.get("date", "")
        for item in raw_items
        if isinstance(item, dict) and item.get("date")
    ]
    sources = {
        item.get("blog_url", "")
        for item in raw_items
        if isinstance(item, dict) and item.get("blog_url")
    }

    return CollectionSummary(
        count = len(raw_items),
        secondary_count = len(sources),
        latest = max(dates, default = "N/A")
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


def write_or_check(files, write):
    """Write files or report out-of-sync paths.

    Parameters:
        files: Mapping from relative path to expected content.
        write: Whether to write expected content to disk.
    """
    out_of_sync = []
    for relative_path, expected in files.items():
        path = Path(relative_path)
        if write:
            path.parent.mkdir(parents = True, exist_ok = True)
            path.write_text(expected, encoding = "utf-8")
            continue

        if not path.exists():
            out_of_sync.append(relative_path)
            continue

        actual = path.read_text(encoding = "utf-8")
        if actual != expected:
            out_of_sync.append(relative_path)

    return out_of_sync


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
