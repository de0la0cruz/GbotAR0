#!/bin/bash
set +e
echo '===== FOLLOW HOST ====='
date '+%Y-%m-%d %H:%M:%S %Z'
hostname
SESS="$HOME/Desktop/grokbot_publish_20261109"
LOCK="$SESS/DRIVER.lock"
LEDGER="$HOME/Desktop/AGNG2/AGNG ENGAGEMENT/drafts/PUBLISH_LEDGER.20261120.jsonl"
sha16() { shasum -a 256 "$1" 2>/dev/null | awk '{print substr($1,1,16)}'; }
meta() {
  local p="$1"; local label="$2"
  if [ -e "$p" ]; then
    echo "META $label path=$p size=$(stat -f %z "$p") mtime=$(stat -f '%Sm' -t '%Y-%m-%d %H:%M:%S %Z' "$p") sha16=$(sha16 "$p")"
  else
    echo "ABSENT $label path=$p"
  fi
}
echo '===== DRIVER.LOCK ====='
if [ -e "$LOCK" ]; then
  ls -lT "$LOCK"
  cat "$LOCK"
else
  echo "NO DRIVER.lock"
fi
if [ -f "$SESS/lock.sh" ]; then
  (cd "$SESS" && bash ./lock.sh status) 2>&1 | head -20
fi
echo '-- pids --'
ps -p 3096 -o pid=,lstart=,etime=,pcpu=,command= 2>/dev/null || echo 'pid 3096 not running'
ps auxww | grep -E 'agng_vid_paced_run|agng-eng-video' | grep -v grep | head -10
ps -p 659 -o pid=,pcpu=,etime= 2>/dev/null || echo 'pid 659 not running'
echo '===== LEDGER ====='
meta "$LEDGER" ledger
echo "ledger_lines=$(wc -l < "$LEDGER")"
python3 - <<'PY'
import json
p="/Users/edgardelacruz/Desktop/AGNG2/AGNG ENGAGEMENT/drafts/PUBLISH_LEDGER.20261120.jsonl"
rows=[]
with open(p) as f:
    for i,line in enumerate(f,1):
        line=line.strip()
        if not line: continue
        try:
            d=json.loads(line)
        except Exception:
            print("BAD_LINE", i, line[:200])
            continue
        rows.append((i,d))
print("total_rows=%d" % len(rows))
keys=("ts","time","local","et","utc","status","platform","post_id","url","kind","submit_clicked","video_id","url_or_error","account","note")
for i,d in rows[-12:]:
    compact={k:d[k] for k in keys if k in d}
    print("ROW", i, json.dumps(compact, default=str)[:900])
PY
echo '===== LOG TAIL AFTER 08:50 ====='
meta "$SESS/agng_vid_paced_run.log" paced_log
meta "$SESS/agng_vid_paced_run.stdout.log" stdout_log
if [ -f "$SESS/agng_vid_paced_run.log" ]; then
  grep -E 'LOCK_|PLAN |BEGIN |SUBMIT|CAP_SEEN|CANCELLED|PENDING|SKIPPED|POSTED|SUMMARY|REPLAN|platforms_stopped|eligible|RUN_SUMMARY|LOCK_RELEASE|LOCK_ACQUIRE' "$SESS/agng_vid_paced_run.log" | tail -n 40
fi
echo '===== PRODUCE + SERIAL ====='
ps -p 34971 -o pid=,etime=,pcpu= 2>/dev/null || echo 'pid 34971 not running'
PROD="$HOME/Desktop/AGNG2/AGNG ENGAGEMENT/video/PRODUCTION.STATUS.v6.json"
meta "$PROD" PRODUCTION.STATUS.v6
[ -f "$PROD" ] && cat "$PROD"
echo
SERIAL="$HOME/Desktop/Aphorism Reel/work/POST_READY.serial.log"
meta "$SERIAL" serial_log
if [ -f "$SERIAL" ]; then
  grep -E 'WAIT maintenance|browser lock' "$SERIAL" | tail -n 3
  tail -n 3 "$SERIAL"
fi
echo '===== SESSION COUNTS ====='
echo "walk_files=$(find "$SESS" -type f 2>/dev/null | wc -l | tr -d ' ')"
echo "top_level=$(find "$SESS" -maxdepth 1 -type f 2>/dev/null | wc -l | tr -d ' ')"
echo "DONE_FOLLOW $(date '+%Y-%m-%d %H:%M:%S %Z')"
