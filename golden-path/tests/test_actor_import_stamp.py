"""Unit tests for factory-spec ref stamping (T8)."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from steps.actor_import import (  # noqa: E402
    load_demo_markdown,
    persist_stamped_markdown,
    stamp_factory_spec_ref,
)


class StampFactorySpecRefTests(unittest.TestCase):
    def test_stamps_demo_ref(self) -> None:
        md = load_demo_markdown(ROOT)
        stamped = stamp_factory_spec_ref(md, "abc123")
        ref_line = next(line for line in stamped.splitlines() if line.startswith("ref:"))
        self.assertIn("SPEC-GP-PASSWD-gp-abc123", ref_line)

    def test_stamp_is_idempotent_on_suffix(self) -> None:
        md = load_demo_markdown(ROOT)
        once = stamp_factory_spec_ref(md, "aaa")
        twice = stamp_factory_spec_ref(once, "bbb")
        refs = [line for line in twice.splitlines() if line.startswith("ref:")]
        self.assertEqual(len(refs), 1)
        self.assertIn("-gp-bbb", refs[0])
        self.assertNotIn("-gp-aaa", refs[0])

    def test_persist_writes_utf8(self) -> None:
        md = stamp_factory_spec_ref(load_demo_markdown(ROOT), "persist1")
        with tempfile.TemporaryDirectory() as tmp:
            path = persist_stamped_markdown(Path(tmp), md)
            self.assertTrue(path.is_file())
            self.assertIn("SPEC-GP-PASSWD-gp-persist1", path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
