"""TTY inject: same card, also_inbox=false, tail confirms or stay spool."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
if str(HERE.parent) not in sys.path:
    sys.path.insert(0, str(HERE.parent))

from router.lane_wave import classify_lane  # noqa: E402
from router.delivery import tty_body_from_send_argv, write_outbox_tty  # noqa: E402
from router.tty_inject import (  # noqa: E402
    _load_tty,
    fire_spool,
    needles_for,
    source_refuses_unpark,
    tail_confirms,
    tty_inject,
)


MID = "IR.C0.20260905T221430Z.card"
TTY = "WAVE STANDING\nINSTRUCTION C0\nmessage_id=IR.C0.20260905T221430Z.card\n"


PANE = "6C4A3432-B257-4EF3-AFBC-7F3731AC5AFD"


def _vocal() -> dict:
    return {"ok": True, "lane": "C0", "pane": PANE}


def _latest() -> dict:
    return {
        "message_id": MID,
        "pane": PANE,
        "lifecycle": "INJECTED",
        "spool": True,
        "cli_confirmed": False,
        "tty_path": "/tmp/out.tty.txt",
    }


class RecoverTtyTests(unittest.TestCase):
    def test_argv_body_from_route_send(self) -> None:
        body = tty_body_from_send_argv(
            {
                "source": "gbotar0.route.send",
                "argv": ["dev", "--instance", "637", "send", "PANE", "HELLO\nWORLD"],
            }
        )
        self.assertEqual(body, "HELLO\nWORLD")

    def test_argv_ignored_from_tty_inject_stub(self) -> None:
        body = tty_body_from_send_argv(
            {
                "source": "gbotar0.tty_inject",
                "argv": ["agent.send", "PANE", "HELLO…", "also_inbox=false"],
            }
        )
        self.assertEqual(body, "")

    def test_load_tty_materializes_from_argv(self) -> None:
        dest = Path(tempfile.mkdtemp())
        mid = "IR.A0.20260908T223408Z.raw"
        text = "S13B-09 successor only.\n"

        def write(mid_: str, body: str, **_k: object):
            return write_outbox_tty(mid_, body, outbox=dest)

        with patch("router.tty_inject.write_outbox_tty", side_effect=write):
            got, path = _load_tty(
                mid,
                {
                    "source": "gbotar0.route.send",
                    "argv": ["dev", "send", "PANE", text],
                },
            )
        self.assertEqual(got, text)
        self.assertTrue(path.is_file())
        self.assertEqual(path.read_text(encoding="utf-8"), text)


class NeedleTests(unittest.TestCase):
    def test_needles_include_id_and_instruction(self) -> None:
        n = needles_for(MID, TTY)
        self.assertIn(MID, n)
        self.assertIn("INSTRUCTION C0", n)

    def test_confirm_requires_message_id(self) -> None:
        self.assertTrue(
            tail_confirms(f"x {MID} y", [MID, "INSTRUCTION C0"], message_id=MID, typed_body=TTY)
        )
        self.assertFalse(
            tail_confirms(
                "INSTRUCTION C0 only", [MID, "INSTRUCTION C0"], message_id=MID, typed_body=TTY
            )
        )

    def test_confirm_payload_when_mid_absent_from_tty(self) -> None:
        body = "C0 S13A B3.3 B3_DEST_BIND\nsha256 40ecc37d51ea726409b0aee5e39506c6fd79b66697f2d6b54d49b2f4d4759fc2\n"
        needles = needles_for(MID, body)
        self.assertNotIn(MID, body)
        self.assertTrue(
            tail_confirms(body, needles, message_id=MID, typed_body=body)
        )
        self.assertFalse(
            tail_confirms("unrelated pane", needles, message_id=MID, typed_body=body)
        )


class TtyInjectTests(unittest.TestCase):
    def test_dry_run_no_rpc(self) -> None:
        calls: list[tuple[str, dict]] = []

        def rpc(method: str, params: dict) -> dict:
            calls.append((method, params))
            return {"ok": True, "result": {"lines": []}}

        with (
            patch("router.tty_inject.resolve_vocal", return_value=_vocal()),
            patch("router.tty_inject._latest", return_value=_latest()),
            patch("router.tty_inject._load_tty", return_value=(TTY, Path("/tmp/out.tty.txt"))),
        ):
            rec = tty_inject("C0", commit=False, rpc_fn=rpc)
        self.assertEqual(calls, [])
        self.assertTrue(rec["ok"])
        self.assertTrue(rec["dry_run"])
        self.assertFalse(rec["cli_confirmed"])
        self.assertTrue(rec["spool"])
        self.assertEqual(rec["message_id"], MID)
        self.assertFalse(rec.get("also_inbox"))

    def test_already_on_tty_does_not_retype(self) -> None:
        calls: list[str] = []

        def rpc(method: str, params: dict) -> dict:
            calls.append(method)
            if method == "terminal.tail":
                return {"ok": True, "result": {"lines": ["›", MID, "INSTRUCTION C0"]}}
            return {"ok": True, "result": {}}

        with (
            patch("router.tty_inject.resolve_vocal", return_value=_vocal()),
            patch("router.tty_inject._latest", return_value=_latest()),
            patch("router.tty_inject._load_tty", return_value=(TTY, Path("/tmp/out.tty.txt"))),
            patch("router.tty_inject.record_delivery", side_effect=lambda d, **k: {"delivery_path": "/tmp/d", **d}),
        ):
            rec = tty_inject("C0", commit=True, rpc_fn=rpc, sleep=lambda _: None)
        self.assertNotIn("agent.send", calls)
        self.assertTrue(rec["cli_confirmed"])
        self.assertTrue(rec["already_typed"])
        self.assertFalse(rec["spool"])
        self.assertEqual(rec["message_id"], MID)

    def test_tail_confirm_after_type(self) -> None:
        n = {"tail": 0}

        def rpc(method: str, params: dict) -> dict:
            if method == "terminal.tail":
                n["tail"] += 1
                if n["tail"] == 1:
                    return {"ok": True, "result": {"lines": ["Ask Codex to do anything"]}}
                return {"ok": True, "result": {"lines": [MID, "INSTRUCTION C0"]}}
            if method == "agent.send":
                self.assertFalse(params.get("also_inbox"))
                self.assertIn(MID, params.get("text") or "")
                return {"ok": True, "result": {}}
            return {"ok": True, "result": {}}

        recorded: list[dict] = []

        def record(d: dict, **_k: object) -> dict:
            recorded.append(d)
            return {"delivery_path": "/tmp/d", **d}

        with (
            patch("router.tty_inject.resolve_vocal", return_value=_vocal()),
            patch("router.tty_inject._latest", return_value=_latest()),
            patch("router.tty_inject._load_tty", return_value=(TTY, Path("/tmp/out.tty.txt"))),
            patch("router.tty_inject.record_delivery", side_effect=record),
        ):
            rec = tty_inject("C0", commit=True, rpc_fn=rpc, sleep=lambda _: None)
        self.assertTrue(rec["ok"])
        self.assertTrue(rec["cli_confirmed"])
        self.assertFalse(rec["spool"])
        self.assertFalse(rec["already_typed"])
        self.assertEqual(rec["message_id"], MID)
        self.assertEqual(recorded[0]["message_id"], MID)
        self.assertTrue(recorded[0]["cli_confirmed"])

    def test_inbox_only_stays_spool(self) -> None:
        def rpc(method: str, params: dict) -> dict:
            if method == "terminal.tail":
                return {"ok": True, "result": {"lines": ["Ask Codex to do anything"]}}
            if method == "agent.send":
                return {"ok": True, "result": {"inbox_path": "/tmp/in.md", "ok": True}}
            return {"ok": True, "result": {}}

        with (
            patch("router.tty_inject.resolve_vocal", return_value=_vocal()),
            patch("router.tty_inject._latest", return_value=_latest()),
            patch("router.tty_inject._load_tty", return_value=(TTY, Path("/tmp/out.tty.txt"))),
            patch("router.tty_inject.record_delivery", side_effect=lambda d, **k: {"delivery_path": "/tmp/d", **d}),
        ):
            rec = tty_inject("C0", commit=True, rpc_fn=rpc, sleep=lambda _: None)
        self.assertFalse(rec["ok"])
        self.assertFalse(rec["cli_confirmed"])
        self.assertTrue(rec["spool"])
        self.assertEqual(rec["message_id"], MID)
        self.assertIn("stay spool", rec["reason"])

    def test_source_refuses_unpark(self) -> None:
        self.assertTrue(source_refuses_unpark())

    def test_fire_spool_types_listed_lanes(self) -> None:
        seen: list[str] = []

        def fake(lane: str, **kwargs: object) -> dict:
            seen.append(lane)
            return {
                "ok": True,
                "lane": lane,
                "cli_confirmed": True,
                "spool": False,
                "lifecycle": "INJECTED",
                "message_id": MID,
            }

        with patch("router.tty_inject.list_spool_lanes", return_value=["C0", "A0"]):
            rec = fire_spool(["C0", "A0"], commit=True, inject=fake)
        self.assertEqual(seen, ["C0", "A0"])
        self.assertTrue(rec["ok"])
        self.assertEqual(rec["typed"], ["C0", "A0"])
        self.assertEqual(rec["still_spool"], [])

    def test_fire_spool_skips_already_typed(self) -> None:
        def fake(lane: str, **kwargs: object) -> dict:
            raise AssertionError("must not type a non-spool lane")

        with patch("router.tty_inject.list_spool_lanes", return_value=[]):
            rec = fire_spool(["G0"], commit=True, inject=fake)
        self.assertTrue(rec["ok"])
        self.assertTrue(rec["empty"])
        self.assertEqual(rec["skipped"], ["G0"])
        self.assertEqual(rec["n"], 0)


class ClassifyTypedTests(unittest.TestCase):
    @patch("router.lane_wave._addressed_facet", return_value={"n_fresh": 0})
    @patch("router.lane_wave.load_execution_receipt", return_value=None)
    @patch("router.lane_wave.load_delivery")
    @patch("router.lane_wave._latest_for")
    def test_cli_confirmed_is_typed_not_spooled_or_moving(
        self, latest, load_d, _exe, _addr
    ) -> None:
        latest.return_value = {"found": True, "message_id": MID, "lifecycle": "INJECTED"}
        load_d.return_value = {
            "message_id": MID,
            "lifecycle": "INJECTED",
            "cli_confirmed": True,
            "spool": False,
        }
        rec = classify_lane("C0", {"lane": "C0", "card": "BUILD"})
        self.assertEqual(rec["state"], "write-due")
        self.assertTrue(rec["escalate"])
        self.assertFalse(rec["in_flight"])
        self.assertFalse(rec["spool"])
        self.assertNotEqual(rec["state"], "unsent")
        self.assertNotEqual(rec["state"], "moving")
        self.assertNotEqual(rec["state"], "spooled")

    @patch("router.lane_wave._addressed_facet", return_value={"n_fresh": 0})
    @patch("router.lane_wave.load_execution_receipt", return_value=None)
    @patch("router.lane_wave.load_delivery")
    @patch("router.lane_wave._latest_for")
    def test_injected_without_confirm_stays_spooled(self, latest, load_d, _exe, _addr) -> None:
        latest.return_value = {"found": True, "message_id": MID, "lifecycle": "INJECTED"}
        load_d.return_value = {
            "message_id": MID,
            "lifecycle": "INJECTED",
            "cli_confirmed": False,
            "spool": True,
            "stdout": '{"ok": true, "inbox_path": "/tmp/in.md"}',
        }
        rec = classify_lane("C0", {"lane": "C0", "card": "BUILD"})
        self.assertEqual(rec["state"], "spooled")
        self.assertNotEqual(rec["state"], "moving")


if __name__ == "__main__":
    unittest.main()
