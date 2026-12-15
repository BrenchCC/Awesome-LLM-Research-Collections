"""Shared deterministic output for catalog generators."""

from pathlib import Path


def write_or_check(files, write):
    """Compare files (path to text mapping) and update changed paths only if write is true."""
    drift = []
    for name, content in files.items():
        path = Path(name)
        # 保留未变文件时间戳 / Preserve unchanged timestamps for incremental rendering.
        if path.is_file() and path.read_bytes() == content.encode():
            continue
        if write:
            path.parent.mkdir(parents = True, exist_ok = True)
            path.write_text(content, encoding = "utf-8")
        else:
            drift.append(path.as_posix())
    return drift
