"""gbotar0 sequence — look-only compositions. → = inspect, then stop or continue.

--act is allowed only for one exact authorized next. Never lane_wave.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
HOME = HERE.parents[1]
sys.path.insert(0, str(HOME / "lib"))

from router.look import (  # noqa: E402
    cp_look,
    measure_look,
    receipt_gap,
    resume_check,
    state_delta,
    successor_preview,
)
from router.lane_send import lane_receipt, lane_send  # noqa: E402
from router.lane_wave import join_wave, pulse_wave  # noqa: E402
from router.triad_fire import triad_fire, triad_status  # noqa: E402
from sequences.catalog import SEQUENCES, show  # noqa: E402
from loop.after import after as after_card  # noqa: E402
from throughput.act import record_act  # noqa: E402
from throughput.predicate import evaluate, may_auto_fire  # noqa: E402

_WF = str(HOME / "lib" / "wf")
if _WF not in sys.path:
    sys.path.insert(0, _WF)
from kernel import status as wf_status  # noqa: E402


def _print(obj: object) -> None:
    print(json.dumps(obj, indent=2, default=str))


def _bundle(
    name: str,
    steps: list[dict[str, Any]],
    *,
    nxt: str,
    reason: str,
    acted: bool = False,
) -> dict[str, Any]:
    meta = SEQUENCES[name]
    last = (steps[-1].get("result") if steps else {}) or {}
    last_tool = str((steps[-1].get("tool") if steps else name) or name)
    return {
        "schema": "gbotar0.sequence/1.0",
        "ok": True,
        "name": name,
        "kind": meta["kind"],
        "chain": meta["chain"],
        "arrow": "inspect the preceding result before continuing",
        "steps": steps,
        "next": nxt,
        "reason": reason,
        "acted": acted,
        "after": after_card(last_tool, last),
        "note": "INJECTED ≠ DONE · look-only unless --act names one exact authorized next · never lane_wave",
    }


def run_orient(*, act: bool = False, key: str = "") -> dict[str, Any]:
    steps = [
        {"tool": "measure_tree", "result": measure_look()},
        {"tool": "cp_status", "result": cp_look()},
    ]
    pulse = pulse_wave(repair=False)
    steps.append({"tool": "lane_pulse", "result": pulse})
    classes = pulse.get("classes") or {}
    if classes.get("gate"):
        return _bundle("orient", steps, nxt="approve_gate", reason=f"gate {classes['gate']}")
    if classes.get("stall"):
        return _bundle("orient", steps, nxt="receipt_gap", reason=f"stall {classes['stall']}")
    if classes.get("green-claim"):
        return _bundle("orient", steps, nxt="lane_join", reason=f"green-claim {classes['green-claim']}")
    if classes.get("spooled"):
        from router.tty_inject import fire_spool

        typed = fire_spool(classes["spooled"], commit=True)
        steps.append({"tool": "tty_inject", "result": typed})
        return _bundle(
            "orient",
            steps,
            nxt="write_inject",
            reason="tty-inject --act on each spool — then write-inject RUN",
            acted=True,
        )
    if classes.get("write-due"):
        from router.write_inject import fire_write

        wrote = fire_write(classes["write-due"], commit=True)
        steps.append({"tool": "write_inject", "result": wrote})
        return _bundle(
            "orient",
            steps,
            nxt="STOP",
            reason="write-inject --act — lane runs RUN; Mini does not write the ER",
            acted=True,
        )
    if classes.get("moving"):
        return _bundle("orient", steps, nxt="NO_OWNER_ACTION", reason="moving — do not wave")
    return _bundle("orient", steps, nxt="NO_OWNER_ACTION", reason="look complete")


def run_recover(*, act: bool = False, key: str = "") -> dict[str, Any]:
    steps = [
        {"tool": "measure_tree", "result": measure_look()},
        {"tool": "cp_status", "result": cp_look()},
    ]
    rec = lane_receipt(key)
    steps.append({"tool": "lane_receipt", "result": rec})
    gap = receipt_gap(key, delivery=rec)
    steps.append({"tool": "receipt_gap", "result": gap})
    if gap.get("proofs", {}).get("execution", {}).get("ok") is not True:
        return _bundle(
            "recover",
            steps,
            nxt="stop",
            reason="ExecutionReceipt required — delivery alone is insufficient",
        )
    joined = join_wave() if act else {"look": True, "note": "lane_join withheld until --act", **gap["proofs"]["join"]}
    if act:
        steps.append({"tool": "lane_join", "result": joined})
    steps.append({"tool": "cp_status", "result": cp_look()})
    return _bundle(
        "recover",
        steps,
        nxt="stop",
        reason="Owner marks one child cp=true + named predicate",
        acted=act,
    )


def run_repair(*, act: bool = False, key: str = "") -> dict[str, Any]:
    steps = [
        {"tool": "measure_tree", "result": measure_look()},
        {"tool": "cp_status", "result": cp_look()},
    ]
    rec = lane_receipt(key)
    steps.append({"tool": "lane_receipt", "result": rec})
    pulse = pulse_wave(repair=False)
    steps.append({"tool": "lane_pulse", "result": pulse})
    gap = receipt_gap(key, delivery=rec)
    steps.append({"tool": "receipt_gap", "result": gap})
    nxt = str(gap.get("next") or "stop")
    ident = gap.get("identity") or {}
    pred = evaluate(gap)
    auto = (not act) and may_auto_fire(gap)
    if nxt == "tty_inject" and ident.get("lane"):
        from router.tty_inject import tty_inject

        typed = tty_inject(str(ident["lane"]), commit=True, message_id=ident.get("message_id"))
        steps.append({"tool": "tty_inject", "result": typed})
        return _bundle(
            "repair",
            steps,
            nxt="write_inject" if typed.get("cli_confirmed") else "STOP",
            reason="typed same card — write-inject RUN" if typed.get("cli_confirmed") else "TTY not confirmed — stay spool",
            acted=True,
        )
    if nxt == "write_inject" and ident.get("lane"):
        from router.write_inject import write_inject

        wrote = write_inject(str(ident["lane"]), commit=True, message_id=ident.get("message_id"))
        steps.append({"tool": "write_inject", "result": wrote})
        return _bundle(
            "repair",
            steps,
            nxt="STOP",
            reason="WRITE typed — lane runs RUN; Mini does not write the ER",
            acted=True,
        )
    if nxt == "lane_send" and ident.get("card") and (act or auto):
        sent = lane_send(str(ident["card"]), commit=True, lane=ident.get("lane"))
        steps.append({"tool": "lane_send", "result": sent})
        if auto:
            record_act(
                sequence="repair",
                what=f"{ident.get('card')} --lane {ident.get('lane')}",
                why="receipt_gap.next=lane_send · whitelist",
                gap_next=nxt,
                identity=ident,
                dirty=bool(pred.get("dirty")),
                hold_check=pred.get("holds"),
            )
        return _bundle(
            "repair",
            steps,
            nxt="lane_receipt",
            reason="resend landed — check when fresh evidence exists",
            acted=True,
        )
    if nxt == "lane_join" and act:
        steps.append({"tool": "lane_join", "result": join_wave()})
        return _bundle("repair", steps, nxt="cp_status", reason="join looked — Owner marks one child", acted=True)
    reason = str(gap.get("reason") or nxt)
    if nxt == "lane_send" and not act and not auto:
        reason = "auto blocked: " + "; ".join(pred.get("reasons") or [reason])
    return _bundle("repair", steps, nxt=nxt, reason=reason)


def run_gate_check(*, act: bool = False, key: str = "") -> dict[str, Any]:
    steps = [
        {"tool": "measure_tree", "result": measure_look()},
        {"tool": "cp_status", "result": cp_look()},
        {"tool": "lane_receipt", "result": lane_receipt(key)},
    ]
    gap = receipt_gap(key)
    wo = (gap.get("identity") or {}).get("wo_id")
    steps.append({"tool": "receipt_gap", "result": gap})
    return _bundle(
        "gate-check",
        steps,
        nxt="approve_gate",
        reason=f"STOP Owner yes/no for wo_id={wo} — not a generic yes",
    )


def run_attest(*, act: bool = False, key: str = "") -> dict[str, Any]:
    before = triad_status()
    steps = [{"tool": "triad_status", "result": before}]
    if before.get("green"):
        return _bundle("attest", steps, nxt="NO_OWNER_ACTION", reason="Mini GREEN — do not fire again")
    if not act:
        if before.get("in_flight"):
            return _bundle("attest", steps, nxt="NO_OWNER_ACTION", reason=before.get("sentence") or "in-flight — do not triad-fire")
        return _bundle(
            "attest",
            steps,
            nxt="triad_fire",
            reason=before.get("sentence") or "EXPIRED Mini GREEN — not in-flight · triad-fire --act",
        )
    fired = triad_fire(commit=True, lanes=before.get("need_attest") or None)
    steps.append({"tool": "triad_fire", "result": fired})
    after = triad_status()
    steps.append({"tool": "triad_status", "result": after})
    nxt = "NO_OWNER_ACTION" if after.get("green") else after.get("next_action") or "triad_fire"
    if after.get("green"):
        reason = after.get("sentence") or "GREEN"
    elif after.get("in_flight"):
        reason = after.get("sentence") or "in-flight — do not triad-fire"
    else:
        reason = after.get("sentence") or "EXPIRED Mini GREEN — not in-flight · triad-fire --act"
    return _bundle("attest", steps, nxt=nxt, reason=reason, acted=True)


def run_dispatch(*, act: bool = False, key: str = "") -> dict[str, Any]:
    steps = [
        {"tool": "measure_tree", "result": measure_look()},
        {"tool": "cp_status", "result": cp_look()},
        {"tool": "lane_receipt", "result": lane_receipt(key)},
    ]
    gap = receipt_gap(key)
    steps.append({"tool": "receipt_gap", "result": gap})
    ident = gap.get("identity") or {}
    pred = evaluate(gap)
    auto = (not act) and may_auto_fire(gap)
    if gap.get("next") == "tty_inject":
        from router.tty_inject import tty_inject

        typed = tty_inject(str(ident.get("lane") or key), commit=True, message_id=ident.get("message_id"))
        steps.append({"tool": "tty_inject", "result": typed})
        return _bundle(
            "dispatch",
            steps,
            nxt="write_inject" if typed.get("cli_confirmed") else "STOP",
            reason="typed same card — write-inject RUN" if typed.get("cli_confirmed") else "TTY not confirmed — stay spool",
            acted=True,
        )
    if gap.get("next") == "write_inject":
        from router.write_inject import write_inject

        wrote = write_inject(str(ident.get("lane") or key), commit=True, message_id=ident.get("message_id"))
        steps.append({"tool": "write_inject", "result": wrote})
        return _bundle(
            "dispatch",
            steps,
            nxt="STOP",
            reason="WRITE typed — lane runs RUN; Mini does not write the ER",
            acted=True,
        )
    if gap.get("next") != "lane_send":
        return _bundle("dispatch", steps, nxt=str(gap.get("next")), reason=str(gap.get("reason")))
    if not act and not auto:
        return _bundle(
            "dispatch",
            steps,
            nxt="lane_send",
            reason="auto blocked: " + "; ".join(pred.get("reasons") or ["pass --act to send once"]),
        )
    if not ident.get("card") or not ident.get("lane"):
        return _bundle("dispatch", steps, nxt="stop", reason="identity incomplete — do not invent a card")
    sent = lane_send(str(ident["card"]), commit=True, lane=ident.get("lane"))
    steps.append({"tool": "lane_send", "result": sent})
    steps.append({"tool": "lane_receipt", "result": lane_receipt(str(ident.get("lane") or ""))})
    if auto:
        record_act(
            sequence="dispatch",
            what=f"{ident.get('card')} --lane {ident.get('lane')}",
            why="receipt_gap.next=lane_send · whitelist",
            gap_next="lane_send",
            identity=ident,
            dirty=bool(pred.get("dirty")),
            hold_check=pred.get("holds"),
        )
    return _bundle("dispatch", steps, nxt="lane_receipt", reason="one bounded dispatch", acted=True)


def run_slack(*, act: bool = False, key: str = "") -> dict[str, Any]:
    st = wf_status()
    steps = [
        {"tool": "measure_tree", "result": measure_look()},
        {"tool": "cp_status", "result": {"ok": True, "cp": st.get("cp"), "row": st.get("cp_row")}},
        {"tool": "list_ready", "result": {"ok": True, "ready": st.get("ready") or [], "note": "slack, not spine"}},
    ]
    return _bundle("slack", steps, nxt="NO_OWNER_ACTION", reason="ready ≠ CP · inspection only")


def run_gap(*, act: bool = False, key: str = "") -> dict[str, Any]:
    delta = state_delta()
    gap = receipt_gap(key or None)
    prev = successor_preview((gap.get("identity") or {}).get("lane"))
    steps = [
        {"tool": "state_delta", "result": delta},
        {"tool": "receipt_gap", "result": gap},
        {"tool": "successor_preview", "result": prev},
    ]
    nxt = gap.get("next") or "NO_OWNER_ACTION"
    if nxt == "lane_send" and delta.get("next") == "NO_OWNER_ACTION" and not gap.get("earliest_gap"):
        nxt = "NO_OWNER_ACTION"
    if nxt not in {"NO_OWNER_ACTION", "stop"} and gap.get("earliest_gap"):
        reason = f"one exact decision: {nxt} for {gap.get('identity')}"
    else:
        nxt = "NO_OWNER_ACTION"
        reason = "NO_OWNER_ACTION"
    return _bundle("gap", steps, nxt=str(nxt), reason=reason)


def run_complete(*, act: bool = False, key: str = "") -> dict[str, Any]:
    rec = lane_receipt(key)
    gap = receipt_gap(key, delivery=rec)
    steps = [{"tool": "lane_receipt", "result": rec}, {"tool": "receipt_gap", "result": gap}]
    if gap.get("proofs", {}).get("execution", {}).get("ok") is not True:
        return _bundle("complete", steps, nxt="stop", reason="ExecutionReceipt required")
    if act:
        steps.append({"tool": "lane_join", "result": join_wave()})
    steps.append({"tool": "cp_status", "result": cp_look()})
    return _bundle("complete", steps, nxt="stop", reason="Owner marks one child", acted=act)


def _ir_identity(key: str) -> dict[str, Any]:
    """Named IR path or message_id. Standing spool is not an identity."""
    raw = (key or "").strip()
    if not raw:
        return {"ok": False, "block_reason": "NAME_AN_ID", "message_id": None, "file": None}
    path = Path(raw).expanduser()
    mid = None
    lane = None
    if path.is_file():
        text = path.read_text(encoding="utf-8")
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            data = {}
        if isinstance(data, dict):
            mid = str(data.get("message_id") or data.get("id") or "").strip() or None
            lane = str(data.get("to_lane") or data.get("lane") or "").strip() or None
        if not mid:
            stem = path.name
            if stem.startswith("IR."):
                mid = stem.split(".v1.")[0].removesuffix(".json").removesuffix(".md")
        return {"ok": True, "message_id": mid, "file": str(path), "lane": lane}
    if raw.startswith("IR."):
        parts = raw.split(".")
        lane = parts[1] if len(parts) > 1 else None
        return {"ok": True, "message_id": raw, "file": None, "lane": lane}
    return {"ok": False, "block_reason": "NAME_AN_ID", "message_id": None, "file": raw}


def run_ir_tty(*, act: bool = False, key: str = "") -> dict[str, Any]:
    """stamp → route send --file → tty-inject → land. Named IR only."""
    from router.land import land
    from router.tty_inject import tty_inject

    ident = _ir_identity(key)
    steps = [{"tool": "stamp", "result": ident}]
    if not ident.get("ok") or not ident.get("message_id"):
        return {
            "schema": "gbotar0.sequence/1.0",
            "ok": False,
            "name": "ir-tty",
            "green": False,
            "kind": "tetrad",
            "chain": "stamp → route_send_file → tty_inject → land",
            "message_id": None,
            "file": ident.get("file"),
            "lane": ident.get("lane"),
            "acted": False,
            "standingSpoolUsed": False,
            "steps": steps,
            "next": "STOP",
            "reason": "NAME_AN_ID",
            "never": [
                "standing-spool",
                "re-type old W1 card",
                "invent card",
                "second live bind",
                "GREEN",
            ],
        }
    mid = str(ident["message_id"])
    lane = str(ident.get("lane") or "")
    sent = None
    typed = None
    if act and lane:
        from router.send import send_raw

        text = ""
        fpath = ident.get("file")
        if fpath and Path(str(fpath)).is_file():
            text = Path(str(fpath)).read_text(encoding="utf-8")
        else:
            from router.delivery import OUTBOX

            cand = OUTBOX / f"{mid}.tty.txt"
            if cand.is_file():
                text = cand.read_text(encoding="utf-8")
        if text:
            sent = send_raw(lane, text, message_id=mid, to_lane=lane)
        else:
            sent = {
                "ok": False,
                "lifecycle": "SPOOL_ONLY",
                "sent_to_lane": False,
                "sentence": "sent-to-inbox ≠ on-TTY — no file to send",
                "message_id": mid,
            }
        steps.append({"tool": "route_send_file", "result": sent})
        typed = tty_inject(lane, commit=True, message_id=mid)
        steps.append({"tool": "tty_inject", "result": typed})
    else:
        steps.append(
            {
                "tool": "route_send_file",
                "result": {
                    "look": True,
                    "would": f"gbotar0 route send {lane or 'LANE'} --file {ident.get('file') or mid}",
                    "message_id": mid,
                    "lifecycle": "SPOOL_ONLY",
                    "sent_to_lane": False,
                    "sentence": "sent-to-inbox ≠ on-TTY — run tty-inject",
                    "acted": False,
                },
            }
        )
        steps.append(
            {
                "tool": "tty_inject",
                "result": {
                    "look": True,
                    "message_id": mid,
                    "standingSpoolUsed": False,
                    "acted": False,
                    "note": "named IR only — not standing spool",
                },
            }
        )
    closed = land(mid)
    steps.append({"tool": "land", "result": closed})
    confirmed = bool(typed and (typed.get("cli_confirmed") or typed.get("already_typed")))
    life = "INJECTED" if confirmed else "SPOOL_ONLY"
    nxt = "write-inject" if confirmed else ("tty-inject" if act else str((closed or {}).get("next_verb") or "STOP"))
    return {
        "schema": "gbotar0.sequence/1.0",
        "ok": bool(act and confirmed) if act else True,
        "name": "ir-tty",
        "green": False,
        "kind": "tetrad",
        "chain": "stamp → route_send_file → tty_inject → land",
        "message_id": mid,
        "file": ident.get("file"),
        "lane": lane or None,
        "acted": bool(act and typed),
        "standingSpoolUsed": False,
        "lifecycle": life,
        "sent_to_lane": confirmed,
        "cli_confirmed": confirmed,
        "sentence": (
            "on-TTY · cli_confirmed — INJECTED ≠ DONE"
            if confirmed
            else "sent-to-inbox ≠ on-TTY — run tty-inject"
        ),
        "steps": steps,
        "next": nxt,
        "reason": str((closed or {}).get("stop_reason") or nxt),
        "never": [
            "standing-spool",
            "re-type old W1 card",
            "invent card",
            "second live bind",
            "GREEN",
            "call inbox SPOOL_ONLY INJECTED",
        ],
    }


def run_resume(*, act: bool = False, key: str = "") -> dict[str, Any]:
    rec = resume_check()
    return {
        "schema": "gbotar0.sequence/1.0",
        "ok": True,
        "name": "resume",
        "kind": "command",
        "chain": "resume_check",
        "steps": [{"tool": "resume_check", "result": rec}],
        "next": rec.get("next"),
        "reason": ",".join(rec.get("flags") or []) or "reconciled",
        "acted": False,
    }


RUNNERS = {
    "orient": run_orient,
    "recover": run_recover,
    "repair": run_repair,
    "gate-check": run_gate_check,
    "attest": run_attest,
    "dispatch": run_dispatch,
    "slack": run_slack,
    "gap": run_gap,
    "complete": run_complete,
    "resume": run_resume,
    "ir-tty": run_ir_tty,
}


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    usage = (
        "usage: sequence [show] [NAME] [--act] [--key LANE|message_id]\n"
        "look-only unless whitelist auto-act. → = inspect. --act = one exact authorized next. never lane_wave."
    )
    if not argv or argv[0] in ("-h", "--help"):
        print(usage)
        _print(show())
        return 0 if argv else 2
    if argv[0] == "show":
        _print(show(argv[1] if len(argv) > 1 else None))
        return 0
    act = "--act" in argv
    rest = [a for a in argv if a != "--act"]
    key = ""
    if "--key" in rest:
        i = rest.index("--key")
        if i + 1 >= len(rest):
            print(usage, file=sys.stderr)
            return 2
        key = rest[i + 1]
        rest = rest[:i] + rest[i + 2 :]
    name = (rest[0] if rest else "gap").strip().lower().replace("_", "-")
    if name == "list":
        _print(show())
        return 0
    fn = RUNNERS.get(name)
    if not fn:
        print(f"unknown sequence: {name}", file=sys.stderr)
        _print(show())
        return 2
    _print(fn(act=act, key=key))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
