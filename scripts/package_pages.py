"""Stage a smaller Pages artifact without touching Quarto output or source assets."""

import os
import re
import sys
import shutil
import struct
import hashlib
import logging
import tempfile
import subprocess
from pathlib import Path
from urllib.parse import unquote
from concurrent.futures import ThreadPoolExecutor

sys.path.append(os.getcwd())

from check_note_attachments import collect_note_downloads

logger = logging.getLogger(__name__)
SITE = Path("_site").resolve()
CACHE = Path(".cache/webp-exact")
ATTR = re.compile(r'\b(src|href)="([^"]+\.png)"', re.I)


def convert(source):
    """Cache a lossless WebP for source, only if it saves bytes."""
    raw = source.read_bytes()
    cached = CACHE / (hashlib.sha256(raw).hexdigest() + ".webp")
    if b"acTL" in raw or b"iCCP" in raw:
        return source
    if not cached.exists():
        with tempfile.NamedTemporaryFile(dir = CACHE) as tmp:
            subprocess.run(
                ["cwebp", "-quiet", "-lossless", "-exact", "-m", "4", str(source), "-o", tmp.name],
                check = True
            )
            shutil.copyfile(tmp.name, cached)
    return cached if 0 < cached.stat().st_size < len(raw) else source


def optimize_html(page, images):
    """Rewrite local image URLs in page using images and reserve intrinsic dimensions."""
    def rewrite(match):
        """Resolve a matched src or href attribute against the original page."""
        attr, value = match.groups()
        source = (page.parent / unquote(value)).resolve()
        if source not in images:
            return match[0]
        if images[source] != source:
            value += ".webp"
        return f'{attr}="{value}"'

    def lazy(match):
        """Add lazy loading and dimensions to a matched offscreen image."""
        tag = match[0]
        src = re.search(r'\bsrc="([^"]+\.png)(?:\.webp)?"', tag)
        if not src:
            return tag
        source = (page.parent / unquote(src[1])).resolve()
        if source not in images:
            return tag
        width, height = struct.unpack(">II", source.read_bytes()[16:24])
        extra = "" if "loading=" in tag else ' loading="lazy"'
        if not re.search(r'\s(?:width|height)=', tag):
            extra += f' width="{width}" height="{height}"'
        return "<img" + extra + tag[4:]

    text = ATTR.sub(rewrite, page.read_text())
    return re.sub(r"<img\b[^>]+>", lazy, text)


def main():
    """Build an isolated upload tree, retaining authorized downloads byte for byte."""
    if not (SITE / "assets/discovery/records.json").exists():
        raise ValueError("Build the discovery assets and render the site before packaging")
    CACHE.mkdir(parents = True, exist_ok = True)
    stage = Path(tempfile.mkdtemp(dir = ".cache", prefix = "pages-"))
    downloads = {SITE / d["path"]: d["sha256"] for d in collect_note_downloads()}
    images = sorted(set((SITE / "notes/assets").rglob("*.png")) - downloads.keys())
    with ThreadPoolExecutor(max_workers = 4) as pool:
        variants = dict(zip(images, pool.map(convert, images)))
    for source in SITE.rglob("*"):
        if any(part.startswith(".") for part in source.relative_to(SITE).parts):
            continue
        if not source.is_file() or source == SITE / "search.json":
            continue
        target = stage / source.relative_to(SITE)
        target.parent.mkdir(parents = True, exist_ok = True)
        if source.suffix == ".html":
            target.write_text(optimize_html(source, variants))
        elif source in variants and variants[source] != source:
            shutil.copyfile(variants[source], str(target) + ".webp")
        else:
            shutil.copyfile(source, target)
    for source, checksum in downloads.items():
        if hashlib.sha256((stage / source.relative_to(SITE)).read_bytes()).hexdigest() != checksum:
            raise ValueError(f"Download drift: {source.name}")
    logger.info("Staged %d images in %s", len(images), stage)
    if os.getenv("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as output:
            print(f"path={stage}", file = output)


if __name__ == "__main__":
    logging.basicConfig(
        level = logging.INFO,
        format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers = [logging.StreamHandler()]
    )
    main()
