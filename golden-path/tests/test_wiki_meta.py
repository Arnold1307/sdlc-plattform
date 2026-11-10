"""Unit tests for wiki factory-spec metadata parsing."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from steps.wiki import parse_factory_spec_meta  # noqa: E402


class ParseFactorySpecMetaTests(unittest.TestCase):
    def test_reads_demo_frontmatter(self) -> None:
        md = (ROOT / "demo" / "password-reset.factory-spec.md").read_text(encoding="utf-8")
        meta = parse_factory_spec_meta(md)
        self.assertEqual(meta["ref"], "SPEC-GP-PASSWD")
        self.assertEqual(meta["version"], "1")
        self.assertTrue(meta["checksum"].startswith("sha256:"))

    def test_missing_frontmatter_raises(self) -> None:
        with self.assertRaises(RuntimeError):
            parse_factory_spec_meta("# no frontmatter\n")


if __name__ == "__main__":
    unittest.main()
