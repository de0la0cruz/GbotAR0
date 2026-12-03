#!/bin/bash
set +e
sha16() { shasum -a 256 "$1" 2>/dev/null | awk '{print substr($1,1,16)}'; }
statl() {
  local p="$1"
  if [ -e "$p" ]; then
    /usr/bin/stat -f "%Sm %z" -t "%Y-%m-%d %H:%M:%S %Z" "$p" 2>/dev/null
    echo "sha16=$(sha16 "$p")"
  else
    echo "MISSING $p"
  fi
}

echo "===== TIME2 ====="
date "+%Y-%m-%d %H:%M:%S %Z"
hostname
scutil --get ComputerName; scutil --get LocalHostName; scutil --get HostName || true

echo "===== LOCK RECHECK ====="
SESS="$HOME/Desktop/grokbot_publish_20261109"
if [ -e "$SESS/DRIVER.lock" ]; then
  echo "PRESENT"
  statl "$SESS/DRIVER.lock"
  cat "$SESS/DRIVER.lock"
else
  echo "ABSENT"
fi
if [ -x "$SESS/lock.sh" ]; then
  echo "----- lock.sh status -----"
  (cd "$SESS" && ./lock.sh status)
fi
ps -p 53665 -o pid,etime,pcpu,lstart,command 2>/dev/null || echo "gone 53665"

echo "===== LEDGER RECHECK ====="
LED="$HOME/Desktop/AGNG2/AGNG ENGAGEMENT/drafts/PUBLISH_LEDGER.20261119.jsonl"
statl "$LED"
wc -l "$LED"
echo "----- rows after 12:11:14 -----"
python3 - <<'PY'
import json
from pathlib import Path
p=Path.home()/"Desktop/AGNG2/AGNG ENGAGEMENT/drafts/PUBLISH_LEDGER.20261119.jsonl"
rows=[]
for i,line in enumerate(p.read_text().splitlines(),1):
    if not line.strip():
        continue
    try:
        d=json.loads(line)
    except Exception:
        continue
    t=d.get("time") or ""
    if t >= "2026-11-19 12:11:15":
        rows.append((i,d))
print("new_or_after_121115", len(rows), "total_lines", sum(1 for _ in p.open()))
for i,d in rows:
    print(json.dumps({"line":i,"video_id":d.get("video_id"),"post_id":d.get("post_id"),"platform":d.get("platform"),"time":d.get("time"),"status":d.get("status"),"url_or_error":d.get("url_or_error"),"submit_clicked":d.get("submit_clicked"),"evidence":d.get("evidence"),"note":d.get("note")}, default=str))
PY

echo "===== PACED LOG TAIL / SHA ====="
LOG="$SESS/agng_vid_paced_run.log"
STOUT="$SESS/agng_vid_paced_run.stdout.log"
echo "LOG"; statl "$LOG"
echo "STDOUT"; statl "$STOUT"
echo "----- log last 120 lines -----"
tail -n 120 "$LOG"
echo "----- stdout last 80 lines -----"
tail -n 80 "$STOUT"

echo "===== PRODUCE STATUS ====="
# common locations
for p in \
  "$HOME/Desktop/AGNG2/AGNG ENGAGEMENT/video/PRODUCTION.STATUS.v6.json" \
  "$HOME/Desktop/AGNG2/AGNG ENGAGEMENT/video/out3/PRODUCTION.STATUS.v6.json" \
  "$HOME/Desktop/AGNG2/AGNG ENGAGEMENT/video/work/PRODUCTION.STATUS.v6.json" \
  "$HOME/Desktop/AGNG2/AGNG ENGAGEMENT/PRODUCTION.STATUS.v6.json"
 do
  [ -f "$p" ] && echo "FOUND $p" && statl "$p" && python3 -c "import json,sys; d=json.load(open(sys.argv[1])); print(json.dumps(d,indent=2)[:2000])" "$p"
done
find "$HOME/Desktop/AGNG2" -maxdepth 5 -name "PRODUCTION.STATUS.v6.json" 2>/dev/null
ps -p 34971 -o pid,etime,pcpu,lstart,command 2>/dev/null

echo "===== SPARK / SERIAL ====="
SW="$HOME/Desktop/Aphorism Reel/work"
for f in SPARK.POSTER.PAUSE.json RUNNER.MAINTENANCE.json PRIVACY.ACTIVATION.json OWNER_ORDER.20261110T1642.json; do
  echo "FILE $f"
  statl "$SW/$f"
done
# serial log WAIT tail
find "$SW" "$HOME/Desktop/Aphorism Reel" -maxdepth 3 -name "*serial*" -o -name "*post_ready*" 2>/dev/null | head
ls -lt "$SW" | head -20
# recent serial log lines
for p in "$SW"/post_ready_serial.log "$SW"/logs/post_ready_serial.log "$SW"/post_ready_serial.out; do
  if [ -f "$p" ]; then
    echo "SERIALLOG $p"
    statl "$p"
    tail -n 15 "$p"
  fi
done
# grep wait in newest logs
python3 - <<'PY'
from pathlib import Path
import os
sw=Path.home()/"Desktop/Aphorism Reel/work"
cands=list(sw.glob("*serial*"))+list(sw.glob("*.log"))+list((sw/"logs").glob("*") if (sw/"logs").exists() else [])
cands=sorted([p for p in cands if p.is_file()], key=lambda p: p.stat().st_mtime, reverse=True)[:12]
print("spark work recent files:")
for p in cands:
    print(p.name, p.stat().st_size)
# find WAIT maintenance in likely logs
for p in cands:
    try:
        txt=p.read_text(errors="replace")
    except Exception:
        continue
    if "WAIT" in txt or "maintenance" in txt.lower() or "browser lock" in txt.lower():
        lines=[ln for ln in txt.splitlines() if "WAIT" in ln or "maintenance" in ln.lower() or "lock" in ln.lower()]
        print("HITS", p, "n", len(lines))
        for ln in lines[-8:]:
            print(ln[:300])
PY
ps -p 85800,85802 -o pid,etime,pcpu,lstart,command 2>/dev/null

echo "===== AGENTASTIC PRIMARY ====="
for p in \
  "$HOME/Desktop/GbotAR0/instances/primary.json" \
  "$HOME/Library/Application Support/Agentastic.dev/instances/primary.json" \
  "$HOME/Desktop/GbotAR0/state/instances/primary.json"
 do
  [ -f "$p" ] && echo "FOUND $p" && statl "$p" && cat "$p"
done
find "$HOME/Desktop/GbotAR0" "$HOME/Library/Application Support/Agentastic.dev" -maxdepth 4 -name "primary.json" 2>/dev/null | head
ps -p 659 -o pid,etime,pcpu,lstart,command 2>/dev/null

echo "===== ROUTER RECEIPTS ====="
RD="$HOME/Desktop/GbotAR0/state/router/receipts"
if [ -d "$RD" ]; then
  ls -lt "$RD" | head -15
  /usr/bin/stat -f "%Sm %z %N" -t "%Y-%m-%d %H:%M:%S %Z" "$RD"/* 2>/dev/null | sort -r | head -10
fi

echo "===== DAYCYCLE ====="
for p in \
  "$HOME/Desktop/GbotAR0/daycycle/handoff/LATEST.md" \
  "$HOME/Desktop/GbotAR0/daycycle/archive/2026-11-18/HANDOFF.md" \
  "$HOME/Desktop/GbotAR0/daycycle/archive/2026-11-18/CLOSE_RECEIPT.json"
 do
  echo "FILE $p"
  statl "$p"
done

echo "===== G0 MC0 WATCH (worktree) ====="
WT="$HOME/Desktop/openai-codex-execution-prompt-ag-ng-2"
ls -lt "$WT/.agng/state/G0/mc0-watch" 2>/dev/null | head -10
ls -l "$WT/.agng/state/relay/front-run/LAST_CHASE_DIGEST" "$WT/.agng/state/relay/front-run/LAST_CHASE_DIGEST.tick" 2>/dev/null
statl "$WT/.agng/state/relay/front-run/LAST_CHASE_DIGEST" 2>/dev/null

echo "===== SESSION COUNT ====="
find "$SESS" -type f 2>/dev/null | wc -l

echo "===== PLATFORMS STOPPED / PAUSE FILES IN SESSION ====="
ls -l "$SESS"/*STOP* "$SESS"/*stop* "$SESS"/*PAUSE* 2>/dev/null
python3 - <<'PY'
import json
from pathlib import Path
sess=Path.home()/"Desktop/grokbot_publish_20261109"
for name in ["platforms_stopped.json","PLATFORMS_STOPPED.json","paused.json","PAUSED.json"]:
    p=sess/name
    if p.exists():
        print(p, p.stat().st_size, p.read_text()[:500])
PY

echo "===== TIME2 END ====="
date "+%Y-%m-%d %H:%M:%S %Z"
