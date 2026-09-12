"""gbotar0 chase / throughput — Mac clock. Not Bot MCP."""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
LIB = HERE.parent
if str(LIB) not in sys.path:
    sys.path.insert(0, str(LIB))

from throughput.act import load_last  # noqa: E402
from throughput.chase import chase_beat  # noqa: E402
from throughput.parallel import dispatch_unlocked  # noqa: E402
from throughput.predicate import evaluate  # noqa: E402


def _print(obj: Any) -> int:
    if isinstance(obj, dict) and obj.get("schema") != "gbotar0.decision/1.0":
        try:
            from router.decision import decision, map_next, sentence_of

            nxt = map_next(str((obj.get("next") or obj.get("next_verb") or "STOP")))
            wrap = decision(
                identity=obj.get("message_id") or obj.get("identity"),
                provenance="chase",
                lifecycle=obj.get("lifecycle"),
                next_verb=nxt,
                stop_reason=obj.get("stop_reason") if nxt == "STOP" else None,
                evidence=obj,
            )
            wrap["sentence"] = sentence_of(wrap)
            wrap["ok"] = obj.get("ok", True)
            obj = wrap
        except Exception:
            pass
    print(json.dumps(obj, indent=2, default=str))
    if isinstance(obj, dict) and obj.get("ok") is False:
        return 1
    return 0


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args and args[0] in {"throughput", "chase"}:
        cmd = args[0]
        args = args[1:]
    else:
        cmd = "chase"
    if cmd == "chase" or (not args or args[0] in {"chase", "beat"}):
        look = "--look" in args or "--no-act" in args
        return _print(chase_beat(act=not look))
    sub = args[0] if args else "chase"
    if sub in {"last", "act"}:
        return _print(load_last() or {"ok": True, "note": "no LAST_ACT yet"})
    if sub == "parallel":
        return _print(dispatch_unlocked())
    if sub == "predicate":
        from router.look import receipt_gap

        key = args[1] if len(args) > 1 else ""
        return _print(evaluate(receipt_gap(key or None)))
    if sub in {"-h", "--help"}:
        print("usage: throughput chase [--look] | last | parallel | predicate [LANE]")
        print("chase is Mac launchd. Not Bot MCP.")
        return 0
    return _print(chase_beat())


if __name__ == "__main__":
    raise SystemExit(main())
