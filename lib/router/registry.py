"""Layer A — Mini Lane Registry load + session verify against route-live."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from . import HOME

REGISTRY_PATH = HOME / "lanes/MINI_REGISTRY.json"
ALIAS = {
    "M-G0": "G0", "MG0": "G0", "G0": "G0",
    "M-C0": "C0", "MC0": "C0", "C0": "C0",
    "M-A0": "A0", "MA0": "A0", "A0": "A0",
    "M-A1": "A1", "MA1": "A1", "A1": "A1",
    "M-A3": "A3", "MA3": "A3", "A3": "A3",
    "M-C1": "C1", "MC1": "C1", "C1": "C1",
    "M-C2": "C2", "MC2": "C2", "C2": "C2",
    "M-G1": "G1", "MG1": "G1", "G1": "G1",
    "M-G4": "G4", "MG4": "G4", "G4": "G4",
}


def _now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_registry(path: Path | None = None) -> dict[str, Any]:
    p = path or REGISTRY_PATH
    return json.loads(p.read_text(encoding="utf-8"))


def normalize_lane(lane: str | None) -> str | None:
    if not lane:
        return None
    key = str(lane).strip().upper()
    return ALIAS.get(key, key)


def get_lane(registry: dict[str, Any], lane_id: str) -> dict[str, Any] | None:
    lid = normalize_lane(lane_id)
    if not lid:
        return None
    lanes = registry.get("lanes") or {}
    if lid in lanes:
        return dict(lanes[lid])
    ext = registry.get("extended") or {}
    if lid in ext:
        return dict(ext[lid])
    return None


def load_route_live(registry: dict[str, Any] | None = None) -> dict[str, Any] | None:
    reg = registry or load_registry()
    live_path = Path(reg.get("authoritative_live") or "")
    if not live_path.is_file():
        return None
    try:
        return json.loads(live_path.read_text(encoding="utf-8"))
    except Exception:
        return None


def verify_lane(
    lane_id: str,
    registry: dict[str, Any] | None = None,
    *,
    update_registry: bool = False,
) -> dict[str, Any]:
    """Verify expected session alive + identity match. App owns reconciliation."""
    reg = registry or load_registry()
    lid = normalize_lane(lane_id)
    lane = get_lane(reg, lid) if lid else None
    result: dict[str, Any] = {
        "lane_id": lid,
        "expected": lane,
        "route_status": "UNROUTED",
        "alive": False,
        "identity_match": False,
        "live": None,
        "updated_pane": None,
        "verified_at": _now_iso(),
    }
    if not lane:
        result["block_reason"] = "UNROUTED — lane not in Mini registry"
        return result

    live = load_route_live(reg)
    if not live:
        result["route_status"] = "ROUTE_STALE"
        result["block_reason"] = "ROUTE_STALE — route-live-LATEST.json missing"
        return result

    roles = live.get("roles") or {}
    role = roles.get(lid)
    if not role:
        # try mini alias key
        for k, v in roles.items():
            if (v.get("mini") or "").upper() in {lid, lane.get("mini_alias")}:
                role = v
                break
    if not role:
        result["route_status"] = "RECIPIENT_OFFLINE"
        result["block_reason"] = f"RECIPIENT_OFFLINE — {lid} absent from route-live"
        return result

    result["live"] = {
        "session_name": role.get("session_name"),
        "terminal_id": role.get("terminal_id"),
        "agent_cli": role.get("agent_cli"),
        "present": role.get("present"),
        "status": role.get("status"),
        "endpoint_subject": role.get("endpoint_subject"),
    }
    present = bool(role.get("present")) and str(role.get("status", "")).upper() in {
        "LIVE", "ACTIVE", "PRESENT", "OK"
    }
    result["alive"] = present
    expected_pane = (lane.get("agentastic_pane") or "").upper()
    live_pane = (role.get("terminal_id") or "").upper()
    # match full UUID or short 8-char prefix used in ROSTER
    identity = False
    if expected_pane and live_pane:
        identity = (
            expected_pane == live_pane
            or expected_pane.startswith(live_pane[:8])
            or live_pane.startswith(expected_pane[:8])
        )
    result["identity_match"] = identity

    if present and identity:
        result["route_status"] = "READY_TO_INJECT"
        result["block_reason"] = None
    elif present and not identity:
        # reconcile: update expected to live if same lane identity by mini alias
        result["updated_pane"] = role.get("terminal_id")
        result["route_status"] = "READY_TO_INJECT"
        result["block_reason"] = None
        result["note"] = "pane drifted; reconciled from route-live"
        if update_registry and lid in (reg.get("lanes") or {}):
            reg["lanes"][lid]["agentastic_pane"] = role.get("terminal_id")
            reg["lanes"][lid]["terminal_session_id"] = role.get("session_name") or lane.get("terminal_session_id")
            reg["lanes"][lid]["last_verified_at"] = result["verified_at"]
            REGISTRY_PATH.write_text(json.dumps(reg, indent=2) + "\n", encoding="utf-8")
    else:
        result["route_status"] = "ROUTE_STALE"
        result["block_reason"] = "ROUTE_STALE — lane not LIVE in route-live"

    if present and lid in (reg.get("lanes") or {}) and update_registry:
        reg["lanes"][lid]["last_verified_at"] = result["verified_at"]
        if result.get("updated_pane"):
            reg["lanes"][lid]["agentastic_pane"] = result["updated_pane"]
        REGISTRY_PATH.write_text(json.dumps(reg, indent=2) + "\n", encoding="utf-8")

    return result
