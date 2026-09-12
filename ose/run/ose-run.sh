#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
# shellcheck disable=SC1091
source "$ROOT/lib/common.sh"
REPORT_DIR="$GBOTAR0_HOME/ose/reports"
STATE="$GBOTAR0_HOME/ose/state"
LOG="$GBOTAR0_HOME/var/log/ose/runner.log"
mkdir -p "$REPORT_DIR" "$STATE" "$(dirname "$LOG")"
TS_ET="$(TZ=America/Detroit date '+%Y-%m-%d %H:%M %Z')"
TS_FILE="$(TZ=America/Detroit date '+%Y%m%dT%H%MET')"
STOP_HOUR="${OSE_STOP_HOUR:-23}"
STOP_MIN="${OSE_STOP_MIN:-55}"
CUR_H="$(TZ=America/Detroit date '+%-H')"
CUR_M="$(TZ=America/Detroit date '+%-M')"
if (( CUR_H > STOP_HOUR )) || { (( CUR_H == STOP_HOUR )) && (( CUR_M > STOP_MIN )); }; then
  echo "$TS_ET past stop ${STOP_HOUR}:${STOP_MIN} ET — skip" | tee -a "$LOG"
  exit 0
fi
ROT="$STATE/ai_rotation.json"
if [[ ! -f "$ROT" ]]; then
  printf '%s\n' '{"next":"Codex","order":["Codex","Grok","Claude"]}' >"$ROT"
fi
NEXT_AI="$(python3 -c "import json;print(json.load(open('$ROT'))['next'])")"
WT="${GBOTAR0_WORKTREE}"
check_file() { [[ -f "$1" ]] && echo PRESENT || echo ABSENT; }
TRIAD="UNCHECKED"
if [[ -d "$WT" && -f "$WT/WORKFLOWS/aen-triad-mcp-workflow/src/cli.js" ]]; then
  TRIAD="$(cd "$WT" && env -u AEN_ROOT_ID node WORKFLOWS/aen-triad-mcp-workflow/src/cli.js status 2>/dev/null | head -c 800 | tr '\n' ' ' || echo STATUS_FAIL)"
fi
PUB="$(check_file "$WT/config/owner-start-authority.pub")"
PERMIT="$(check_file "$WT/config/chain-start-permit.json")"
NEXT_CU="$(grep -i 'Next to run' "$GBOTAR0_HOME/sessions/DESKTOP_CU_SESSION_REGISTRY.md" 2>/dev/null | head -1 | sed 's/.*Next to run:[[:space:]]*//;s/\*\*//g' | awk '{print $1}')"
NEXT_CU="${NEXT_CU:-unknown}"
MIRROR_SHA="n/a"
[[ -f "$GBOTAR0_HOME/.MIRROR.json" ]] && MIRROR_SHA="$(python3 -c "import json;print(json.load(open('$GBOTAR0_HOME/.MIRROR.json')).get('archive_sha256','n/a')[:16])")"
python3 - <<PY
import json
from pathlib import Path
rot_path=Path("$ROT")
rot=json.loads(rot_path.read_text())
order=rot.get("order",["Codex","Grok","Claude"])
cur=rot.get("next","Codex")
i=order.index(cur) if cur in order else 0
rot["last_used"]=cur
rot["next"]=order[(i+1)%len(order)]
rot["last_run_et"]="$TS_ET"
rot_path.write_text(json.dumps(rot,indent=2)+"\n")
print(cur, "->", rot["next"])
PY
# Measure before scoring. File-exists is not a sector status.
python3 "$GBOTAR0_HOME/lib/measure/cli.py" measure >/dev/null
export OSE_TRIAD="$TRIAD" OSE_PUB="$PUB" OSE_PERMIT="$PERMIT" OSE_NEXT_CU="$NEXT_CU" OSE_NEXT_AI="$NEXT_AI" OSE_MIRROR="$MIRROR_SHA" OSE_TS="$TS_ET" OSE_HOME="$GBOTAR0_HOME" OSE_MD="$REPORT_DIR/OSE_$TS_FILE.md" OSE_JSON="$REPORT_DIR/OSE_$TS_FILE.json"
python3 <<'PY'
import json, os, sys
from pathlib import Path
home=Path(os.environ["OSE_HOME"])
sys.path.insert(0, str(home/"lib/measure"))
from engine import load_latest, latest_age_seconds, load_bind
points=json.loads((home/"ose/points/POINTS_18.json").read_text())["points"]
triad=os.environ.get("OSE_TRIAD","")
pub=os.environ["OSE_PUB"]; permit=os.environ["OSE_PERMIT"]
next_cu=os.environ["OSE_NEXT_CU"]; next_ai=os.environ["OSE_NEXT_AI"]; mirror=os.environ["OSE_MIRROR"]; ts=os.environ["OSE_TS"]
meas=load_latest() or {}
bind=load_bind()
ttl=int(bind.get("measure_ttl_seconds", 900))
age=latest_age_seconds()
rows_m={r["id"]: r for r in meas.get("rows") or []}

def pred(sid, name):
    for p in (rows_m.get(sid) or {}).get("predicates") or []:
        if p["name"]==name:
            return p
    return {}

def status_for(p):
    k=p["key"]
    if k=="field_calibration":
        ok=(home/"topology/FIELD_HORIZON.md").exists() and (home/"planes/TRIAD_PLANES.md").exists() and meas
        return ("OK" if ok else "GAP"), "horizon+planes+LATEST" if ok else "missing"
    if k=="sectors_20":
        if not meas:
            return "GAP", "LATEST missing"
        if age is None or age>ttl:
            return "ACTION", f"LATEST stale age={age}"
        unmeas=sum(1 for r in meas.get("rows") or [] if "UNMEASURED" in (r.get("state") or ""))
        return "OK", f"20 rows digest={(meas.get('digest') or '')[:12]} unmeasured_ish={unmeas}"
    if k=="blockers":
        s13=rows_m.get("S13") or {}
        live=pred("S13","live").get("value","UNMEASURED")
        prov=pred("S13","provision_scope").get("value","UNMEASURED")
        if live!="NOT_LIVE":
            return "WATCH", f"live={live}"
        if pub=="ABSENT" or permit=="ABSENT":
            return "BLOCKED", f"pubkey={pub} permit={permit}"
        if "ABSENT" in str(prov) or "MIGRATE" in str(prov):
            return "BLOCKED", f"Gate4 provision {prov} (signer files PRESENT is not OK)"
        return "WATCH", s13.get("state","")[:160]
    if k=="critical_path":
        holds=len(meas.get("holds_owner_authored") or [])
        return "WATCH", f"HOLDs={holds} S13={(rows_m.get('S13') or {}).get('state','')[:80]}"
    if k=="triad":
        tv=pred("S02","triad_status").get("value") or triad
        u=str(tv).upper()
        if "NOT_GREEN" in u:
            return "ACTION", "triad NOT_GREEN — rouse owed"
        if "UNCHECKED_EXPIRY" in u or "EXPIRED" in u:
            return "ACTION", f"triad {tv}"
        if "GREEN" in u:
            return "WATCH", f"triad {tv} (expiry not proven)"
        return "WATCH", str(tv)[:120]
    if k=="owner_stamp":
        return "ASK", "UNMEASURED untagged zsh ids — tower does not stamp LIVE"
    if k=="inject":
        n=len(list((home/"inbox-outbox").glob("*"))) if (home/"inbox-outbox").exists() else 0
        return "WATCH", f"inbox-outbox files={n}"
    if k=="desktop_cu":
        return "OK", f"next CU={next_cu}; OSE AI={next_ai}"
    if k=="capp0_ask":
        prov=pred("S13","provision_scope").get("value","")
        if pub=="ABSENT" or permit=="ABSENT":
            return "ACTION", "Capp0 signer files owed"
        if "MIGRATE" in prov or "ABSENT" in prov:
            return "ACTION", "signer present; provision/Gate4 still open — not capp0-ok"
        return "WATCH", "signer present; confirm remaining predicates"
    if k=="fanin_fanout":
        return "WATCH", "10-lane parallel; capsules≠state"
    if k=="namespace":
        return "OK", "NAMESPACES + gbotar0 namespace-check"
    if k=="regex_rails":
        gh=pred("S12","generate_hold").get("value") or "UNMEASURED"
        return "OK" if gh!="UNMEASURED" else "WATCH", f"HOLD file: {gh}"
    if k=="hosts_bridge":
        return "OK", "HOSTS+bridge"
    if k=="search_proof":
        ok=(home/"axioms/ABSENT_REQUIRES_SCOPE.md").exists()
        return ("OK" if ok else "GAP"), "ABSENT_REQUIRES_SCOPE" if ok else "axiom missing"
    if k=="plane_constitutions":
        ok=all((home/"planes"/f).exists() for f in ["CODEX.md","CLAUDE.md","GROK.md","AGENTS.md"])
        return ("OK" if ok else "GAP"), "plane copies"
    if k=="doctor_mirror":
        if age is None or age>ttl:
            return "ACTION", f"LATEST stale age={age}"
        return "OK", f"LATEST age={int(age or 0)}s mirror={mirror}"
    if k=="receipts":
        idx=home/"receipts/INDEX.json"
        if not idx.exists():
            return "WATCH", "INDEX.json missing — run receipts-index"
        d=json.loads(idx.read_text())
        return "OK", f"indexed={d.get('count')} digest={(d.get('digest') or '')[:12]}"
    if k=="anti_perspectival":
        return "OK", "Relay!=M-G0; Capp0!=AEN; tower!=attest"
    return "WATCH", "unchecked"

rows=[]; owner_asks=[]
for p in points:
    st, detail = status_for(p)
    rows.append({"id":p["id"],"key":p["key"],"title":p["title"],"status":st,"detail":detail,"owner_ask":p.get("owner_ask")})
    if st in ("BLOCKED","ACTION","ASK","GAP") and p.get("owner_ask"):
        owner_asks.append({"id":p["id"],"title":p["title"],"ask":p["owner_ask"],"detail":detail})
orient=(home/"ose/ORIENTOR.md").read_text().strip()
md=[orient,"",f"# OSE hourly report — {ts}","",
    f"- OSE AI this hour: **{next_ai}** (Codex→Grok→Claude)",
    f"- Desktop CU next: **{next_cu}**",
    f"- Measure digest: `{(meas.get('digest') or '')[:16]}` at {meas.get('measured_at')}",
    f"- S13 worktree pubkey: **{pub}** · permit: **{permit}** (files ≠ Gate4 OK)","",
    "## Sector vector (from LATEST, not from 18-point existence checks)","",
    "| ID | State |","|---|---|"]
for r in meas.get("rows") or []:
    md.append(f"| {r['id']} | {(r.get('state') or '')[:120]} |")
md += ["","## Correspondence lens (18 points)","",
    "| # | Status | Point | Detail |","|---|---|---|---|"]
for r in rows:
    md.append(f"| {r['id']} | **{r['status']}** | {r['title']} | {r['detail']} |")
md += ["","## Owner actions not yet taken (ask now)"]
if owner_asks:
    for a in owner_asks:
        md.append(f"- **#{a['id']} {a['title']}:** {a['ask']} _(now: {a['detail']})_")
else:
    md.append("- None hard-gated this hour (still confirm triad expiry + 10-lane motion).")
md += ["","## Correspondence rule",
       "18 points ≠ 20×10 vector. Spend Owner minutes on BLOCKED/ACTION. Tower does not attest or remint."]
out=Path(os.environ["OSE_MD"]); out.write_text("\n".join(md)+"\n")
Path(os.environ["OSE_JSON"]).write_text(json.dumps({"ts_et":ts,"next_ai":next_ai,"next_cu":next_cu,"pubkey":pub,"permit":permit,"measure_digest":meas.get("digest"),"rows":rows,"sector_vector":[{"id":r["id"],"state":r.get("state")} for r in meas.get("rows") or []],"owner_asks":owner_asks,"report_md":str(out)}, indent=2)+"\n")
(home/"ose/state/LATEST.md").write_text(out.read_text())
(home/"ose/state/LATEST.json").write_text(Path(os.environ["OSE_JSON"]).read_text())
print(out)
print("owner_asks", len(owner_asks))
PY
echo "$TS_ET OSE ok" | tee -a "$LOG"

# Daycycle: best-effort hourly capsule (do not fail OSE if capsule fails)
if [[ -x "$GBOTAR0_HOME/daycycle/run/capsule-write.sh" ]]; then
  "$GBOTAR0_HOME/daycycle/run/capsule-write.sh" "OSE hour piggyback" >>"$LOG" 2>&1 \
    || echo "$TS_ET capsule-write best-effort failed (OSE still ok)" | tee -a "$LOG"
fi

echo "$REPORT_DIR/OSE_$TS_FILE.md"
