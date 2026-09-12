"""Named sequences. → means inspect the preceding result, then continue or stop.

Not routines. Not a shell pipe. Not an unconditional batch.
"""
from __future__ import annotations

from typing import Any

# arity: couple=2 triad=3 tetrad=4 pentad=5
SEQUENCES: dict[str, dict[str, Any]] = {
    "orient": {
        "kind": "triad",
        "arity": 3,
        "chain": "measure_tree → cp_status → lane_pulse",
        "when": "Returning to the system. Everyday look.",
        "stop": "moving — do not add lane_wave because you checked",
        "never": ["lane_wave", "approve_gate", "lane_send"],
        "act": False,
    },
    "recover": {
        "kind": "pentad",
        "arity": 5,
        "chain": "measure_tree → cp_status → lane_receipt → lane_join → cp_status",
        "when": "Work looks finished; critical path has not advanced.",
        "stop": "one-child cp=true + named predicate is Owner",
        "continue_join_only_if": "ExecutionReceipt TERMINAL_PASS",
        "never": ["lane_wave", "delivery-alone-as-done"],
        "act": False,
    },
    "repair": {
        "kind": "tetrad",
        "arity": 4,
        "chain": "measure_tree → cp_status → lane_receipt → lane_pulse",
        "when": "One broken handoff. Not nine renewed assignments.",
        "branch": {
            "delivery_failed": "lane_send for the existing verified card and intended lane",
            "spooled": "tty_inject the same message_id — do not lane_send again",
            "typed_er_absent": "write_inject the same message_id — Mini does not write the file",
            "delivered_running": "Stop",
            "execution_passed_join_pending": "lane_join",
            "gate": "approve_gate — wait for Owner",
            "unknown": "Stop and reconcile; do not resend",
        },
        "after_resend": "lane_send → lane_receipt (when fresh evidence exists; no tight poll)",
        "never": ["lane_wave", "tight-poll", "invent TTY"],
        "act": "exact authorized next; auto when whitelist predicate holds",
    },
    "gate-check": {
        "kind": "tetrad",
        "arity": 4,
        "chain": "measure_tree → cp_status → lane_receipt → approve_gate",
        "when": "A gate blocks the exact work order.",
        "stop": "Owner yes/no for that wo_id and gate — not a later gate, not other bytes",
        "after_applied": "wf_status → lane_pulse → lane_receipt",
        "never": ["generic-yes", "lane_wave"],
        "act": False,
    },
    "attest": {
        "kind": "triad",
        "arity": 3,
        "chain": "triad_status → triad_fire → triad_status",
        "when": "Attestation due. Independent of implementation.",
        "stop": "GREEN | in-flight (pulse) | expired (fire due) | land-fail",
        "never": [
            "lane_wave",
            "report holdout as in-flight",
            "treat Mini GREEN as product GREEN",
            "re-attest current without --force",
        ],
        "act": "triad_fire remaining holdout when --act and Mini GREEN is expired and pulse is idle",
    },
    "dispatch": {
        "kind": "pentad",
        "arity": 5,
        "chain": "measure_tree → cp_status → lane_receipt → lane_send → lane_receipt",
        "when": "One existing card, lane, or predicate needs attention.",
        "prove_before_send": [
            "exact target",
            "current card and work identity",
            "satisfied dependencies and required permission",
            "no already-running, completed, or ambiguous duplicate",
        ],
        "never": ["lane_wave", "invent TTY", "invent message"],
        "act": "lane_send when --act or whitelist auto-act; receipt_gap.next must be lane_send",
    },
    "slack": {
        "kind": "triad",
        "arity": 3,
        "chain": "measure_tree → cp_status → list_ready",
        "when": "Retired from the face catalog. list_ready is the side look. ready ≠ spine.",
        "stop": "inspection only — ready ≠ CP",
        "never": ["lane_send", "lane_wave", "ready-as-queue"],
        "act": False,
        "retired": True,
        "face": False,
    },
    "gap": {
        "kind": "triad",
        "arity": 3,
        "chain": "state_delta → receipt_gap → successor_preview",
        "when": "Strongest new look. Read-only. After absence or before any act.",
        "stop": "NO_OWNER_ACTION or one exact decision",
        "never": ["approve_gate", "lane_send", "lane_wave", "automatic dispatch"],
        "act": False,
    },
    "complete": {
        "kind": "triad",
        "arity": 3,
        "chain": "lane_receipt → lane_join → cp_status",
        "when": "Verified completion compact vocabulary.",
        "stop": "Owner marks one child",
        "never": ["lane_wave", "delivery-alone"],
        "act": False,
    },
    "ir-tty": {
        "kind": "tetrad",
        "arity": 4,
        "chain": "stamp → route_send_file → tty_inject → land",
        "when": "New IR file exists. Type that id. Do not follow standing spool.",
        "stop": "land.next_verb or NAME_AN_ID",
        "never": [
            "standing-spool",
            "re-type old W1 card",
            "invent card",
            "second live bind",
            "GREEN",
            "ninth routine",
        ],
        "act": "tty-inject the named IR only, then land. Other sequences still never treat --act as tty-inject.",
    },
}

COMPACT = ("gap", "complete", "attest")
KINDS = ("command", "sequence", "routine", "coupling")


def _face() -> dict[str, dict[str, Any]]:
    return {
        k: v
        for k, v in SEQUENCES.items()
        if not v.get("retired") and v.get("face", True) is not False
    }


def show(name: str | None = None) -> dict[str, Any]:
    if not name:
        face = _face()
        return {
            "ok": True,
            "kind": "catalog",
            "schema": "gbotar0.sequences/1.1",
            "arrow": "inspect the preceding result before continuing",
            "sequences": {k: {"kind": v["kind"], "chain": v["chain"], "when": v["when"]} for k, v in face.items()},
            "retired": sorted(k for k, v in SEQUENCES.items() if v.get("retired")),
            "compact": list(COMPACT),
            "default": "gap",
            "distinguish": {
                "command": "one atomic tool",
                "sequence": "conditional composition (→ = inspect)",
                "routine": "named day-cycle fire (eight). Do not collapse sequences into routines.",
                "coupling": "ad hoc pair / triad / tetrad / pentad / …",
            },
        }
    key = name.strip().lower().replace("_", "-")
    aliases = {
        "orientation": "orient",
        "resume": "gap",
        "preview": "gap",
        "ir_tty": "ir-tty",
        "stamp-send": "ir-tty",
    }
    key = aliases.get(key, key)
    if key not in SEQUENCES:
        return {"ok": False, "block_reason": f"unknown sequence: {name}", "known": sorted(SEQUENCES)}
    rec = dict(SEQUENCES[key])
    rec["ok"] = True
    rec["name"] = key
    rec["arrow"] = "inspect the preceding result before continuing"
    return rec


__all__ = ["COMPACT", "KINDS", "SEQUENCES", "show"]
