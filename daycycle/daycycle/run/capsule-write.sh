#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
# shellcheck disable=SC1091
source "$ROOT/lib/common.sh"
NOTE="${*:-}"
export DAYCYCLE_NOTE="$NOTE"
export DAYCYCLE_HOME="$GBOTAR0_HOME"
python3 - <<'PY'
import json, os, re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

home = Path(os.environ["DAYCYCLE_HOME"])
et = ZoneInfo("America/Detroit")
now = datetime.now(et)
date = now.strftime("%Y-%m-%d")
hhmm = now.strftime("%H%M")
ts_et = now.strftime("%Y-%m-%d %H:%M %Z")
note = os.environ.get("DAYCYCLE_NOTE", "").strip()

cap_dir = home / "daycycle" / "capsules" / date
cap_dir.mkdir(parents=True, exist_ok=True)
stem = f"CAPSULE_{hhmm}ET"
md_path = cap_dir / f"{stem}.md"
json_path = cap_dir / f"{stem}.json"
# avoid clobber if same-minute re-run
if md_path.exists():
    n = 2
    while True:
        stem = f"CAPSULE_{hhmm}ET_{n}"
        md_path = cap_dir / f"{stem}.md"
        json_path = cap_dir / f"{stem}.json"
        if not md_path.exists():
            break
        n += 1

def read_snip(p: Path, n=40):
    if not p.exists():
        return f"(missing: {p})"
    lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
    return "\n".join(lines[:n])

def exists_rel(rel):
    return (home / rel).exists()

sources = {}
src_map = {
    "ose_latest": "ose/state/LATEST.md",
    "measure_latest": "state/measure/LATEST.md",
    "now": "state/NOW.md",
    "blockers_s13": "state/blockers/S13_CHAIN_START.md",
    "blockers_s13b": "state/blockers/S13B_PARENT.md",
    "sessions": "sessions/DESKTOP_CU_SESSION_REGISTRY.md",
    "log_index": "memory/LOG_INDEX.md",
    "holds": "state/HOLDS.md",
    "critical_path": "state/CRITICAL_PATH.md",
}
for k, rel in src_map.items():
    p = home / rel
    sources[k] = {"path": rel, "present": p.exists(), "bytes": p.stat().st_size if p.exists() else 0}

# actions_summary from NOW + recent receipts
now_txt = read_snip(home / "state" / "NOW.md", 60)
receipts_dir = home / "receipts"
recent_receipts = []
if receipts_dir.exists():
    files = sorted(receipts_dir.glob("*"), key=lambda p: p.stat().st_mtime, reverse=True)
    for f in files[:8]:
        if f.is_file():
            recent_receipts.append(f.name)

# open_asks from OSE LATEST.json
open_asks = []
latest_json = home / "ose" / "state" / "LATEST.json"
if latest_json.exists():
    try:
        d = json.loads(latest_json.read_text(encoding="utf-8"))
        open_asks = d.get("owner_asks") or []
    except Exception as e:
        open_asks = [{"error": str(e)}]

# triad_hint
triad_hint = None
if latest_json.exists():
    try:
        d = json.loads(latest_json.read_text(encoding="utf-8"))
        for r in d.get("rows") or []:
            if r.get("key") == "triad":
                triad_hint = f"{r.get('status')}: {r.get('detail')}"
                break
    except Exception:
        pass

# files_touched — look for var/log or recent daycycle notes; keep empty list if unknown
files_touched = []
touch_log = home / "var" / "log" / "files_touched.latest"
if touch_log.exists():
    files_touched = [ln.strip() for ln in touch_log.read_text(encoding="utf-8", errors="replace").splitlines() if ln.strip()][:50]

payload = {
    "schema": "gbotar0.capsule.v1",
    "ts_et": ts_et,
    "date": date,
    "hhmm_et": hhmm,
    "stem": stem,
    "note": note or None,
    "organized": False,
    "filing_note": "UNORGANIZED awareness filing — do not restructure app/topology/OSE POINTS from this capsule",
    "sources": sources,
    "actions_summary": {
        "now_header": (home / "state" / "NOW.md").read_text(encoding="utf-8", errors="replace")[:500] if (home / "state" / "NOW.md").exists() else "",
        "recent_receipts": recent_receipts,
    },
    "open_asks": open_asks,
    "triad_hint": triad_hint,
    "files_touched": files_touched,
    "log_index_tail": read_snip(home / "memory" / "LOG_INDEX.md", 12),
}

# markdown
md_lines = [
    f"# Capsule {stem} — {ts_et}",
    "",
    "> **UNORGANIZED filing.** Awareness only. Do not rewrite topology / sectors / OSE POINTS from this capsule. Organization + mutation = EOD fan-in (or Owner-requested ad-hoc fanin).",
    "",
    f"- Date: `{date}` · HHMM ET: `{hhmm}`",
    f"- Note: {note or '(none)'}",
    f"- Triad hint: {triad_hint or '(none)'}",
    "- Capsule does not remeasure. Quote LATEST or say UNMEASURED. Do not copy a prior ABSENT as live.",
    "",
    "## Sources present",
]
for k, v in sources.items():
    mark = "yes" if v["present"] else "NO"
    md_lines.append(f"- `{v['path']}` — {mark} ({v['bytes']} B)")

md_lines += ["", "## NOW (snip)", "```", now_txt[:1500], "```", "", "## Actions summary",
             f"- Recent receipts: {', '.join(recent_receipts) if recent_receipts else '(none)'}",
             "", "## Open OSE asks"]
if open_asks:
    for a in open_asks:
        if isinstance(a, dict) and "id" in a:
            md_lines.append(f"- #{a.get('id')} {a.get('title')}: {a.get('ask')} [{a.get('detail')}]")
        else:
            md_lines.append(f"- {a}")
else:
    md_lines.append("- (none hard-gated in LATEST.json)")

md_lines += ["", "## LOG_INDEX tail", "```", payload["log_index_tail"][:800], "```", ""]
if files_touched:
    md_lines += ["## Files touched", *[f"- `{x}`" for x in files_touched], ""]

md_path.write_text("\n".join(md_lines) + "\n", encoding="utf-8")
json_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

# INDEX append
idx = cap_dir / "INDEX.md"
if not idx.exists():
    idx.write_text(f"# Capsules index — {date}\n\n", encoding="utf-8")
with idx.open("a", encoding="utf-8") as f:
    f.write(f"- {ts_et} · `{stem}.md` · asks={len(open_asks)} · note={note or '-'}\n")

# bump daycycle state
st_path = home / "daycycle" / "state" / "daycycle.json"
st = {}
if st_path.exists():
    try:
        st = json.loads(st_path.read_text(encoding="utf-8"))
    except Exception:
        st = {}
st.setdefault("schema_version", "1.0.0")
st["last_capsule"] = {"ts_et": ts_et, "path": str(md_path.relative_to(home)), "date": date, "stem": stem}
st_path.write_text(json.dumps(st, indent=2) + "\n", encoding="utf-8")

print(str(md_path))
print(str(json_path))
PY
