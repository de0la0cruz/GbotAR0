"""Helpers for close-day archive + RESUME_ANYTIME. No live close."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from close_day_build import (  # noqa: E402
    fmt_classes,
    parse_json_blob,
    snapshot_cp,
    snapshot_holds,
    snapshot_pulse,
)


class ParseBlobTests(unittest.TestCase):
    def test_picks_json_after_log_prefix(self) -> None:
        raw = 'noise\n{"cp": "WO-S13-RLDLOMLAN", "row": {"state": "done"}}\n'
        self.assertEqual(parse_json_blob(raw)["cp"], "WO-S13-RLDLOMLAN")

    def test_empty_is_empty(self) -> None:
        self.assertEqual(parse_json_blob(""), {})
        self.assertEqual(parse_json_blob("no json here"), {})


class SnapshotTests(unittest.TestCase):
    def test_holds_effective_only(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            home = Path(td)
            (home / "state").mkdir()
            (home / "state" / "HOLDS.json").write_text(
                json.dumps(
                    {
                        "holds": [
                            {"id": "purchase", "status": "binding", "effective": True},
                            {"id": "generate_post_056", "status": "scoped", "effective": False},
                            {"id": "note_only", "status": "note", "effective": False},
                        ]
                    }
                ),
                encoding="utf-8",
            )
            self.assertEqual(snapshot_holds(home), ["purchase"])

    def test_pulse_slims_empty_classes(self) -> None:
        raw = json.dumps(
            {
                "ok": True,
                "at": "2026-09-09T00:00:00Z",
                "escalate": False,
                "classes": {"moving": ["G0"], "stall": [], "typed": ["A1"]},
            }
        )
        snap = snapshot_pulse(Path("/tmp"), raw)
        self.assertEqual(snap["classes"], {"moving": ["G0"], "typed": ["A1"]})
        self.assertIn("moving=G0", fmt_classes(snap["classes"]))

    def test_cp_from_wf_out(self) -> None:
        raw = json.dumps({"cp": "WO-NEXT", "row": {"state": "claimed", "title": "x"}})
        self.assertEqual(snapshot_cp(raw)["cp"], "WO-NEXT")
        self.assertEqual(snapshot_cp(raw)["state"], "claimed")


if __name__ == "__main__":
    unittest.main()
