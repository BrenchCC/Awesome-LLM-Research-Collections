"""Build one searchable record per bilingual pair from public catalog sources."""

import os
import re
import sys
import json
import hashlib
import unicodedata
from pathlib import Path

sys.path.append(os.getcwd())

from catalog import blogs, notes, papers

CONFIG = json.loads(Path("data/topics.json").read_text())
ARXIV = re.compile(r"arxiv\.org/(?:abs|pdf|html)/(\d{4}\.\d{4,5})", re.I)
REVISION = "614241f622f53c4eeff9890bdc4f31cfecc418b3"
VERSION = f"e5-small-v1:{REVISION}"


def digest(text):
    """Hash text for private cache keys and public freshness checks."""
    return hashlib.sha256(text.encode()).hexdigest()


def normalize(text):
    """Fold case and punctuation in text for topic matching."""
    return re.sub(r"[\W_]+", " ", unicodedata.normalize("NFKC", text).casefold()).strip()


def matches(text, alias):
    """Check normalized text for alias, respecting Latin word boundaries."""
    term = normalize(alias)
    if term.isascii():
        return bool(re.search(r"(?<![a-z0-9])" + re.escape(term) + r"(?![a-z0-9])", text))
    return term in text


def sections(path):
    """Extract public prose sections from a note at path, excluding code and metadata."""
    text = path.read_text().split("\n---", 1)[1]
    text = re.sub(r"(?ms)^\s*(`{3,}|~{3,})[^\n]*\n.*?^\s*\1\s*$", "", text)
    text = re.sub(r"(?s)<!--.*?-->|\$\$.*?\$\$", "", text)
    refs = sorted(set(ARXIV.findall(text)))
    text = re.split(r"(?im)^#+\s+(?:references|参考文献|参考资料)\s*$", text)[0]
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)|<[^>\n]+>|https?://\S+|\{[^\n}]*\}", r"\1", text)
    blocks = re.split(r"(?m)(?=^#{1,4}\s)", text)
    return refs, [" ".join(b.split()) for b in blocks if b.strip()]


def records():
    """Yield aligned, language-independent records with localized text and canonical links."""
    en, zh = (papers.LANGUAGE_CONFIGS[k] for k in ("en", "zh"))
    errors = papers.validate_bilingual_catalog(en, zh)
    if errors:
        raise ValueError(errors)
    catalogs = [papers.all_papers(*papers.parse_readme(Path(c.readme_path), c)) for c in (en, zh)]
    for a, b in zip(*catalogs):
        resources = {papers.canonical_link_kind(link.label): link.url for link in a.links}
        match = ARXIV.search(resources["paper"])
        slug = papers.slugify(a.title)
        category = papers.slugify(a.category)
        yield {
            "id": "paper:" + (match[1] if match else slug),
            "type": "paper",
            "title": [a.title, b.title],
            "description": [a.description, b.description],
            "date": a.date.replace(".", "-"),
            "category": category,
            "categoryLabel": [a.category, b.category],
            "subcategory": [a.subcategory or a.category, b.subcategory or b.category],
            "tags": [],
            "resources": resources,
            "url": f"papers/@/{category}.html#{slug}"
        }

    pairs = {k: notes.scan_notes(c) for k, c in notes.LANGUAGE_CONFIGS.items()}
    notes.validate_bilingual_pairs(pairs)
    for a, b in zip(pairs["en"], pairs["zh"]):
        refs, body = zip(*(sections(n.source_path) for n in (a, b)))
        yield {
            "id": "note:" + a.relative_path.parent.name,
            "type": "note",
            "title": [a.title, b.title],
            "description": [a.description, b.description],
            "date": a.date,
            "category": a.topic,
            "subcategory": [a.topic, a.topic],
            "tags": a.tags,
            "refs": sorted(set(refs[0] + refs[1])),
            "body": list(body),
            "resources": {},
            "url": f"notes/@/{a.relative_path.with_suffix('.html')}"
        }

    for blog in blogs.load_blog_shares():
        yield {
            "id": "blog:" + blog.slug,
            "type": "blog",
            "title": [blog.title_en, blog.title_zh],
            "description": [blog.description_en, blog.description_zh],
            "date": blog.date,
            "category": "blog",
            "subcategory": ["Blog", "博客"],
            "tags": [],
            "resources": {"blog": blog.blog_url, **({"code": blog.github_url} if blog.github_url else {})},
            "url": f"blogs/@/index.html#{blog.slug}"
        }


def corpus():
    """Join topic memberships and explicit citation edges without indexing private files."""
    items = list(records())
    by_id = {r["id"]: r for r in items}
    if len(by_id) != len(items) or len({r["url"] for r in items}) != len(items):
        raise ValueError("Conflicting discovery ID or link")
    for r in items:
        fields = r["title"] + r["description"] + r["tags"] + r["subcategory"]
        text = normalize(" ".join(fields))
        r["topics"] = [
            key for key, aliases in CONFIG["topics"].items()
            if any(matches(text, a) for a in aliases)
        ]
        if r["subcategory"][0] == "Memory" and "memory" not in r["topics"]:
            r["topics"].append("memory")
        r["references"] = ["paper:" + ref for ref in r.pop("refs", []) if "paper:" + ref in by_id]
        r["citedBy"] = []
        r["hash"] = digest(VERSION + json.dumps([fields, r["topics"], r.get("body")]))[:20]
    for r in items:
        for ref in r["references"]:
            by_id[ref]["citedBy"].append(r["id"])
    return items
