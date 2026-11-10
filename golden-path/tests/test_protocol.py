"""Unit tests for Laufprotokoll validation and release simulation."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from steps.protocol import (  # noqa: E402
    load_schema_doc,
    simulate_release_deployed,
    validate_lauf,
)


class ValidateLaufTests(unittest.TestCase):
    def test_valid_minimal_payload(self) -> None:
        payload = {
            "run_id": "2026-11-10T000000Z-abcd1234",
            "trace_id": "a" * 32,
            "finished_at": "2026-11-10T00:00:00Z",
            "steps": [
                {
                    "step": "health.actor",
                    "status": "accepted",
                    "http_status": 200,
                    "duration_ms": 1,
                    "detail": "ok",
                    "event_id": None,
                    "receipt": None,
                    "at": "2026-11-10T00:00:00Z",
                }
            ],
        }
        self.assertEqual(validate_lauf(payload), [])

    def test_rejects_missing_fields_and_bad_status(self) -> None:
        errors = validate_lauf(
            {
                "run_id": "short",
                "steps": [{"step": "x", "status": "weird", "at": "no"}],
            }
        )
        joined = " ".join(errors)
        self.assertIn("missing trace_id", joined)
        self.assertIn("missing finished_at", joined)
        self.assertIn("run_id must be non-empty string", joined)
        self.assertIn("status invalid", joined)

    def test_schema_doc_matches_required_keys(self) -> None:
        schema = load_schema_doc()
        self.assertEqual(
            set(schema["required"]),
            {"run_id", "trace_id", "finished_at", "steps"},
        )

    def test_simulate_release_has_receipt(self) -> None:
        step = simulate_release_deployed(trace_id="b" * 32, merge_sha="abc1234")
        self.assertEqual(step["step"], "release.deployed")
        self.assertEqual(step["status"], "accepted")
        self.assertEqual(step["receipt"]["status"], "ACCEPTED")
        self.assertEqual(step["detail"]["mergeSha"], "abc1234")


if __name__ == "__main__":
    unittest.main()
