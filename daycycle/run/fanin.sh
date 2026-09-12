#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
# shellcheck disable=SC1091
source "$ROOT/lib/common.sh"
MODE="default"
DATE_ARG=""
while [[ $# -gt 0 ]]; do
  case "$1" in
    --adhoc) MODE="adhoc"; shift ;;
    --date) DATE_ARG="${2:-}"; shift 2 ;;
    *) DATE_ARG="${1}"; shift ;;
  esac
done
export DAYCYCLE_MODE="$MODE"
export DAYCYCLE_DATE_ARG="$DATE_ARG"
export DAYCYCLE_HOME="$GBOTAR0_HOME"
# Measure first. Fan-in must not reprint ABSENT.
python3 "$GBOTAR0_HOME/lib/measure/cli.py" measure --force
python3 - <<'PY'
import json, os, sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

home = Path(os.environ["DAYCYCLE_HOME"])
sys.path.insert(0, str(home / "lib/measure"))
from engine import load_latest, measure, write_measure
from render import render_all

et = ZoneInfo("America/Detroit")
now = datetime.now(et)
ts_et = now.strftime("%Y-%m-%d %H:%M %Z")
mode = os.environ.get("DAYCYCLE_MODE", "default")
date_arg = os.environ.get("DAYCYCLE_DATE_ARG", "").strip()
date = date_arg or now.strftime("%Y-%m-%d")

cap_dir = home / "daycycle" / "capsules" / date
staging = home / "daycycle" / "archive" / "_staging"
staging.mkdir(parents=True, exist_ok=True)
draft = staging / f"FANIN_DRAFT_{date}_{now.strftime('%H%M%S')}.md"

capsules = sorted(cap_dir.glob("CAPSULE_*ET*.json")) if cap_dir.exists() else []
md_caps = sorted(cap_dir.glob("CAPSULE_*ET*.md")) if cap_dir.exists() else []

asks_all = []
summaries = []
for jp in capsules:
    try:
        d = json.loads(jp.read_text(encoding="utf-8"))
    except Exception as e:
        summaries.append(f"- {jp.name}: parse error {e}")
        continue
    summaries.append(f"- {jp.name}: ts={d.get('ts_et')} asks={len(d.get('open_asks') or [])} triad={d.get('triad_hint')}")
    for a in d.get("open_asks") or []:
        asks_all.append(a)

payload = load_latest() or measure()
if payload and "digest" not in payload:
    write_measure(payload)

lines = [
    f"# FANIN — {date} ({mode})",
    f"_Generated: {ts_et}_",
    f"_Measure digest: `{payload.get('digest')}` at {payload.get('measured_at')}_",
    "",
    f"Capsules JSON: **{len(capsules)}** · MD: **{len(md_caps)}**",
    "",
    "Capsules do not set sector state. NOW is a render of measure.",
    "",
    "## Capsule rollup",
]
lines += summaries or ["- (no capsules for this date)"]
lines += ["", "## Open asks union (from capsules / OSE)"]
seen = set()
if asks_all:
    for a in asks_all:
        if not isinstance(a, dict):
            lines.append(f"- {a}")
            continue
        key = (a.get("id"), a.get("title"), a.get("ask"))
        if key in seen:
            continue
        seen.add(key)
        lines.append(f"- #{a.get('id')} {a.get('title')}: {a.get('ask')} [{a.get('detail')}]")
else:
    lj = home / "ose" / "state" / "LATEST.json"
    if lj.exists():
        d = json.loads(lj.read_text(encoding="utf-8"))
        for a in d.get("owner_asks") or []:
            lines.append(f"- #{a.get('id')} {a.get('title')}: {a.get('ask')} [{a.get('detail')}]")
    else:
        lines.append("- (none)")

lines += [
    "",
    "## Mutations applied by this fan-in",
    "- `gbotar0 measure --force` (worktree + sealed probes)",
    "- Render NOW / MAP / blockers / sector cards from LATEST",
    "- Capsules retained (not deleted)",
    "- No 'Owner verify live disk' stamp as a substitute for probes",
    "",
    "Ad-hoc fan-in does not substitute for EOD close.",
    "",
]
draft.write_text("\n".join(lines) + "\n", encoding="utf-8")

fanin_meta = {
    "mode": mode,
    "date": date,
    "capsules": len(capsules),
    "report": str(draft.relative_to(home)),
}
render_all(payload, fanin=fanin_meta)

log_idx = home / "memory" / "LOG_INDEX.md"
with log_idx.open("a", encoding="utf-8") as f:
    f.write(f"\n- {ts_et}: daycycle fan-in ({mode}) date={date} capsules={len(capsules)} measure={payload.get('digest','')[:16]} report={draft.relative_to(home)}\n")

cal = home / "ose" / "state" / "CALIBRATION_NOTE.md"
cal.write_text(
    f"""# OSE calibration note

_Last fan-in: {ts_et} ({mode}) for capsules date {date}_

## What changed
- Measure digest `{payload.get('digest')}` at {payload.get('measured_at')}
- `state/NOW.md` rendered from LATEST (no hardcoded ABSENT)
- Capsules remain under `daycycle/capsules/{date}/`
- EOD close still required nightly

## S13
Cite `state/blockers/S13.json` predicates. Do not reprint ABSENT from a prior template.

See also: `daycycle/` SOPs · `state/measure/LATEST.json`
""",
    encoding="utf-8",
)

cap_dir.mkdir(parents=True, exist_ok=True)
(cap_dir / f"FANIN_{date}.md").write_text(draft.read_text(encoding="utf-8"), encoding="utf-8")

st_path = home / "daycycle" / "state" / "daycycle.json"
st = {}
if st_path.exists():
    try:
        st = json.loads(st_path.read_text(encoding="utf-8"))
    except Exception:
        st = {}
st["last_fanin"] = {
    "ts_et": ts_et,
    "mode": mode,
    "date": date,
    "capsules": len(capsules),
    "report": str(draft.relative_to(home)),
    "measure_digest": payload.get("digest"),
}
st_path.write_text(json.dumps(st, indent=2) + "\n", encoding="utf-8")

print(str(draft))
print(str(cap_dir / f"FANIN_{date}.md"))
PY
