"""Generate public discovery assets without downloading any model."""

import os
import sys
import json
import logging
from pathlib import Path
from xml.etree import ElementTree as ET

sys.path.append(os.getcwd())

from catalog.output import write_or_check
from discovery.index import CONFIG, corpus
from discovery.similarity import neighbors

logger = logging.getLogger(__name__)
BASE = "https://brenchcc.github.io/Awesome-LLM-Research-Collections/"


def related(items, saved):
    """Merge validated saved neighbors with lexical fallback for new or stale items."""
    valid = {r["id"] for r in items if saved.get(r["id"], [None])[0] == r["hash"]}
    fallback = neighbors(items) if len(valid) != len(items) else {}
    if len(valid) != len(items):
        logger.warning("Using lexical fallback for %d stale or new records", len(items) - len(valid))
    result = {}
    for r in items:
        key = r["id"]
        semantic = [k for k in saved[key][1] if k in valid] if key in valid else []
        exclude = {key, *r["references"], *r["citedBy"]}
        semantic = [k for k in semantic if k not in exclude]
        others = [k for k in fallback[key] if k not in semantic] if key not in valid else []
        result[key] = [semantic, others[:6 - len(semantic)]]
    return result


def feed(items, lang):
    """Return the latest twenty items in a localized RSS feed for lang."""
    root = ET.Element("rss", version = "2.0")
    channel = ET.SubElement(root, "channel")
    ET.SubElement(channel, "title").text = "Awesome LLM Research Collections · " + lang
    ET.SubElement(channel, "link").text = BASE + ("zh/" if lang == "zh" else "")
    ET.SubElement(channel, "description").text = "论文与笔记" if lang == "zh" else "Papers and notes"
    for r in sorted(items, key = lambda row: row["date"], reverse = True)[:20]:
        item = ET.SubElement(channel, "item")
        for field in ("title", "description"):
            ET.SubElement(item, field).text = r[field][int(lang == "zh")]
        url = BASE + r["url"].replace("@", lang)
        ET.SubElement(item, "link").text = url
        ET.SubElement(item, "guid", isPermaLink = "false").text = r["id"]
    return ET.tostring(root, encoding = "unicode")


def main():
    """Emit only whitelisted discovery files and no private vector cache."""
    items = corpus()
    source = Path("data/related.json")
    saved = json.loads(source.read_text()) if source.exists() else {}
    bodies = {r["id"]: r.pop("body") for r in items if "body" in r}
    categories = {r["category"]: r["categoryLabel"] for r in items if r["type"] == "paper"}
    categories.update({
        "opd": ["OPD", "在线策略蒸馏"],
        "agents": ["Agents", "智能体"],
        "mllms": ["Multimodal LLMs", "多模态大模型"],
        "blog": ["Blog", "博客"]
    })
    for r in items:
        r.pop("categoryLabel", None)
        if r["type"] == "note":
            r["subcategory"] = categories.get(r["category"], r["subcategory"])
    popular = sorted(
        CONFIG["topics"],
        key = lambda key: sum(key in r["topics"] for r in items),
        reverse = True
    )[:5]
    files = {
        "related": related(items, saved),
        "topics": {**CONFIG, "popular": popular, "categories": categories},
        "body": bodies,
        "records": items
    }
    for r in items:
        del r["hash"]
    directory = Path("assets/discovery")
    outputs = {
        directory / f"{name}.json": json.dumps(data, ensure_ascii = False, separators = (",", ":"))
        for name, data in files.items()
    }
    for lang in ("en", "zh"):
        outputs[directory / f"{lang}.xml"] = feed(items, lang)
    write_or_check(outputs, True)
    logger.info("Built %d bilingual discovery records", len(items))


if __name__ == "__main__":
    logging.basicConfig(
        level = logging.INFO,
        format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers = [logging.StreamHandler()]
    )
    main()
