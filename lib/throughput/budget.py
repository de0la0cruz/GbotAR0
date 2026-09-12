"""Error-budget → throughput dial. Freeze MOVE; ATTEST still allowed."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

HOME = Path(__file__).resolve().parents[2]
SLI = HOME / "state/sli/LATEST.json"
ER_ABSENT_P95_FREEZE_S = 15 * 60


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_sli(home: Path | None = None) -> dict[str, Any]:
    p = (home or HOME) / "state/sli/LATEST.json"
    if not p.is_file():
        return {
            "schema": "gbotar0.sli/1.0",
            "measure_lie_rate": 0,
            "wrong_sector_inject": 0,
            "er_absent_p95": 0,
            "owner_override_rate": 0,
            "at": None,
        }
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    return data if isinstance(data, dict) else {}


def write_sli(home: Path, **fields: Any) -> dict[str, Any]:
    dest = home / "state/sli/LATEST.json"
    dest.parent.mkdir(parents=True, exist_ok=True)
    cur = load_sli(home)
    cur.update(fields)
    cur["schema"] = "gbotar0.sli/1.0"
    cur["at"] = _now()
    dest.write_text(json.dumps(cur, indent=2) + "\n", encoding="utf-8")
    return cur


def freeze_move(home: Path | None = None) -> dict[str, Any] | None:
    """Freeze auto MOVE when any daycycle SLI trips. ATTEST ok."""
    sli = load_sli(home)
    reasons: list[str] = []
    if int(sli.get("measure_lie_rate") or 0) > 0:
        reasons.append("measure_lie_rate")
    if int(sli.get("wrong_sector_inject") or 0) > 0:
        reasons.append("wrong_sector_inject")
    if float(sli.get("er_absent_p95") or 0) > ER_ABSENT_P95_FREEZE_S:
        reasons.append("er_absent_p95")
    if int(sli.get("owner_override_rate") or 0) > 0:
        reasons.append("owner_override_rate")
    if not reasons:
        return None
    return {
        "frozen": True,
        "reasons": reasons,
        "do": "do not auto MOVE; ATTEST / triad-fire ok",
        "note": "G1 never-auto stays",
    }
