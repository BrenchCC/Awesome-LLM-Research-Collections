"""Offline tests shared by the local and Pages workflows."""

import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.append(os.getcwd())
sys.path.append(str(Path.cwd() / "scripts"))

from build_search import related
from catalog.output import write_or_check
from discovery.index import corpus, sections


class DiscoveryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        """Load the public corpus once into cls."""
        cls.rows = corpus()

    def test_identity(self):
        """Ensure self has a unique pair for each stable link."""
        self.assertEqual(len(self.rows), len({r["id"] for r in self.rows}))
        for row in self.rows:
            self.assertTrue(all(row["title"]))
            for lang in ("en", "zh"):
                source, _, anchor = row["url"].replace("@", lang).partition("#")
                path = Path(source).with_suffix(".qmd")
                self.assertTrue(path.is_file(), path)
                if anchor:
                    self.assertIn(f'id="{anchor}"', path.read_text())

    def test_explicit_edges(self):
        """Check mirrored reference edges for self."""
        by_id = {r["id"]: r for r in self.rows}
        for r in self.rows:
            for ref in r["references"]:
                self.assertIn(r["id"], by_id[ref]["citedBy"])
        self.assertIn("paper:2606.19348", by_id["note:deepseek-v4-hybrid-attention"]["references"])

    def test_missing_and_stale(self):
        """Test fallback and invalidation for the current fixture on self."""
        a, b = self.rows[:2]
        cache = {a["id"]: [a["hash"], [b["id"], "gone"]], b["id"]: ["old", []]}
        output = related([a, b], cache)
        self.assertFalse(output[a["id"]][0])
        self.assertNotIn("gone", str(output))
        self.assertNotIn(b["id"], output[b["id"]][1])

    def test_prose(self):
        """Check that self only indexes visible prose."""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.qmd"
            path.write_text("---\ntitle: test\n---\n## Prose\nVisible\n```py\nhidden\n```\n<!-- hidden -->")
            _, data = sections(path)
            self.assertIn("Visible", str(data))
            self.assertNotIn("hidden", str(data))

    def test_no_rewrite(self):
        """Ensure self observes no timestamp change on repeated writes."""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "a"
            write_or_check({path: "text"}, True)
            os.utime(path, (1, 1))
            write_or_check({path: "text"}, True)
            self.assertEqual(path.stat().st_mtime, 1)
            self.assertEqual(write_or_check({path: "other"}, False), [path.as_posix()])
