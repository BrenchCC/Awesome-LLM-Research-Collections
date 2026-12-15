"""Compute local E5 neighbors. No model dependency in the Pages build."""

import os
import sys
import json
import logging
from pathlib import Path

import torch
import numpy as np
from tqdm import tqdm
from scipy.cluster.hierarchy import fcluster, linkage
from transformers import AutoModel, AutoTokenizer

sys.path.append(os.getcwd())

from catalog.output import write_or_check
from discovery.similarity import neighbors
from discovery.index import VERSION, REVISION, corpus, digest

logger = logging.getLogger(__name__)
CACHE = Path(".cache/vectors")
MODEL = os.getenv("E5_LOCAL", "intfloat/multilingual-e5-small")


def unit(vector):
    """Normalize a nonzero vector."""
    return vector / np.linalg.norm(vector)


def chunks(item, lang, tokenizer):
    """Split item in language lang with tokenizer along prose section boundaries."""
    summary = " ".join([
        item["title"][lang], item["subcategory"][lang],
        *item["tags"], item["description"][lang]
    ])
    yield tokenizer.encode("query: " + summary, truncation = True, max_length = 512)
    for section in item.get("body", [[], []])[lang]:
        prefix = tokenizer.encode("query: " + item["title"][lang], add_special_tokens = False)[:80]
        tokens = tokenizer.encode(section, add_special_tokens = False, verbose = False)
        for start in range(0, len(tokens), 420):
            yield tokenizer.build_inputs_with_special_tokens(prefix + tokens[start:start + 420])


def embed(items):
    """Encode missing segments of items and pool each bilingual record."""
    CACHE.mkdir(parents = True, exist_ok = True)
    tokenizer = AutoTokenizer.from_pretrained(MODEL, revision = REVISION)
    groups, pending = [], {}
    for item in items:
        groups.append([])
        for lang in (0, 1):
            paths = []
            for ids in chunks(item, lang, tokenizer):
                path = CACHE / (digest(VERSION + str(ids)) + ".npy")
                paths.append(path)
                if not path.exists():
                    pending[path] = ids
            groups[-1].append(paths)

    logger.info("%d uncached segments", len(pending))
    if pending:
        torch.set_num_threads(min(6, os.cpu_count() or 1))
        model = AutoModel.from_pretrained(MODEL, revision = REVISION, use_safetensors = True).eval()
        ordered = sorted(pending, key = lambda p: len(pending[p]))
        with torch.inference_mode():
            for start in tqdm(range(0, len(ordered), 12)):
                paths = ordered[start:start + 12]
                batch = tokenizer.pad(
                    {"input_ids": [pending[p] for p in paths]}, padding = True, return_tensors = "pt"
                )
                mask = batch["attention_mask"].unsqueeze(-1)
                encoded = model(**batch).last_hidden_state
                means = (encoded * mask).sum(1) / mask.sum(1)
                for path, vector in zip(paths, means.numpy()):
                    np.save(path, unit(vector))

    # 每种语言等权，摘要占一半 / Equal language weights, half weight for the summary.
    rows = []
    for pair in groups:
        languages = []
        for paths in pair:
            group = [np.load(path) for path in paths]
            languages.append(unit(group[0] + np.mean(group[1:], axis = 0)) if len(group) > 1 else group[0])
        rows.append(unit(np.mean(languages, axis = 0)))
    return np.stack(rows)


def main():
    """Save compact neighbors and a local topic review report."""
    items = corpus()
    vectors = embed(items)
    # 去除所有文献共享的背景方向 / Center the corpus before comparing cosine distances.
    vectors = np.stack([unit(v) for v in vectors - vectors.mean(axis = 0)])
    matrix = vectors @ vectors.T
    ranked = neighbors(items, matrix)
    output = {r["id"]: [r["hash"], ranked[r["id"]]] for r in items}
    tree = linkage(vectors, method = "average", metric = "cosine")
    labels = fcluster(tree, max(2, len(items) // 6), criterion = "maxclust")
    candidates = []
    for label in sorted(set(labels)):
        indices = np.where(labels == label)[0]
        if len(indices) >= 3:
            ordered = sorted(indices, key = lambda i: -matrix[i, indices].mean())
            candidates.append([items[i]["title"][0] for i in ordered])
    logger.info("%d review clusters", len(candidates))
    write_or_check({
        "data/related.json": json.dumps(output, sort_keys = True, indent = 2) + "\n",
        ".cache/clusters.json": json.dumps(candidates, ensure_ascii = False, indent = 2)
    }, True)


if __name__ == "__main__":
    logging.basicConfig(
        level = logging.INFO,
        format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers = [logging.StreamHandler()]
    )
    main()
