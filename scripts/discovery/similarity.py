"""Lightweight overlap scoring shared by the local and CI builders."""

import re


def features(item):
    """Return controlled labels and technical terms for item."""
    labels = set(item["topics"] + item["tags"])
    labels.add(item["subcategory"][0])
    words = set(re.findall(r"[a-z0-9]{3,}", item["title"][0].lower()))
    return labels, words - set("the and with for from through using via how large language models model".split())


def overlap(a, b):
    """Return Jaccard similarity for sets a and b."""
    return len(a & b) / max(1, len(a | b))


def neighbors(items, matrix = None):
    """Rank items with optional cosine matrix, excluding explicit citation edges."""
    vectors = [features(r) for r in items]
    result = {}
    for i, r in enumerate(items):
        blocked = {r["id"], *r["references"], *r["citedBy"]}
        scores = []
        for j, other in enumerate(items):
            if other["id"] in blocked:
                continue
            labels = overlap(vectors[i][0], vectors[j][0])
            words = overlap(vectors[i][1], vectors[j][1])
            score = .25 * labels + .10 * words
            if matrix is not None:
                score += .65 * float(matrix[i, j])
                if matrix[i, j] < .12 or score < .18:
                    continue
            elif score < .02:
                continue
            scores.append((-round(score, 6), other["id"]))
        result[r["id"]] = [key for _, key in sorted(scores)[:6]]
    return result
