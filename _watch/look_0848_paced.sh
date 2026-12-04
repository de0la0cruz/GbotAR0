#!/bin/bash
set +e
echo '===== PACED NOW ====='
date '+%Y-%m-%d %H:%M:%S %Z'

SESS="$HOME/Desktop/grokbot_publish_20261109"
LOCK="$SESS/DRIVER.lock"
LEDGER="$HOME/Desktop/AGNG2/AGNG ENGAGEMENT/drafts/PUBLISH_LEDGER.20261120.jsonl"
APH="$HOME/Desktop/Aphorism Reel/work"
SINCE='2026-11-20 08:44:28'

sha16() { shasum -a 256 "$1" 2>/dev/null | awk '{print substr($1,1,16)}'; }
meta() {
  local p="$1"
  local label="$2"
  if [ -z "$label" ]; then label="$p"; fi
  if [ -e "$p" ]; then
    echo "META $label path=$p size=$(stat -f %z "$p") mtime=$(stat -f '%Sm' -t '%Y-%m-%d %H:%M:%S %Z' "$p") sha16=$(sha16 "$p")"
  else
    echo "ABSENT $label path=$p"
  fi
}

echo '===== DRIVER.LOCK ====='
if [ -e "$LOCK" ]; then
  ls -lT "$LOCK"
  echo '-- lock text --'
  cat "$LOCK"
else
  echo "NO DRIVER.lock"
fi
if [ -f "$SESS/lock.sh" ]; then
  echo '-- lock.sh status --'
  (cd "$SESS" && bash ./lock.sh status) 2>&1 | head -40
fi
echo '-- agng-eng-video / DRIVER pids --'
ps auxww | grep -E 'agng-eng-video|agng_vid_paced_run|produce_v6|post_ready_serial' | grep -v grep | head -30

echo '===== LEDGER TODAY ====='
if [ -f "$LEDGER" ]; then
  meta "$LEDGER" ledger
  echo "ledger_lines=$(wc -l < "$LEDGER")"
  echo '-- last 30 compact --'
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
keys=["ts","time","local","et","status","platform","post_id","id","url","event","kind","slot","submit_clicked","error","reason","caption","permalink"]
for i,d in rows[-30:]:
    compact={k:d[k] for k in d if k in keys or k in ("utc","at","mtime","video","item","result","note","message")}
    for k,v in d.items():
        if k in compact: continue
        if isinstance(v,(str,int,float,bool)) or v is None:
            if k.lower() in ("posted_url","ledger_url","status_detail","outcome","thread","attempt","plan","x","facebook","instagram","video_id","account","url_or_error"):
                compact[k]=v
    print("ROW", i, json.dumps(compact, default=str)[:800])
PY
else
  echo "NO today ledger"
  ls -ltT "$HOME/Desktop/AGNG2/AGNG ENGAGEMENT/drafts"/PUBLISH_LEDGER*.jsonl 2>/dev/null | head -8
fi

echo '===== PACED LOGS ====='
date '+%Y-%m-%d %H:%M:%S %Z'
for f in "$SESS/agng_vid_paced_run.log" "$SESS/agng_vid_paced_run.stdout" "$SESS/agng_vid_paced_run.stderr" "$SESS/agng_vid_paced_run.stdout.log"; do
  meta "$f" "$(basename "$f")"
done
echo '-- session newest 15 --'
ls -ltT "$SESS" 2>/dev/null | head -16
echo '-- log greps last 80 --'
if [ -f "$SESS/agng_vid_paced_run.log" ]; then
  grep -E 'LOCK_|PLAN |BEGIN |SUBMIT|CAP_SEEN|CANCELLED|PENDING|SKIPPED|POSTED|SUMMARY|REPLAN|platforms_stopped|eligible|RUN_SUMMARY|LOCK_RELEASE|LOCK_ACQUIRE' "$SESS/agng_vid_paced_run.log" | tail -n 80
fi
for f in "$SESS/agng_vid_paced_run.stdout" "$SESS/agng_vid_paced_run.stdout.log"; do
  if [ -f "$f" ]; then
    echo "STDOUT_FILE $f"
    grep -E 'LOCK_|PLAN |BEGIN |SUBMIT|CAP_SEEN|CANCELLED|PENDING|SKIPPED|POSTED|SUMMARY|REPLAN|platforms_stopped|eligible|RUN_SUMMARY|LOCK_RELEASE|LOCK_ACQUIRE' "$f" | tail -n 40
  fi
done

echo '===== PRODUCE ====='
ps -p 34971 -o pid=,lstart=,etime=,pcpu=,command= 2>/dev/null || echo 'pid 34971 not running'
PROD="$HOME/Desktop/AGNG2/AGNG ENGAGEMENT/video/PRODUCTION.STATUS.v6.json"
meta "$PROD" PRODUCTION.STATUS.v6
if [ -f "$PROD" ]; then cat "$PROD"; echo; fi

echo '===== SERIAL / SPARK ====='
ps -p 85800 -o pid=,lstart=,etime=,pcpu=,command= 2>/dev/null || echo 'pid 85800 not running'
ps -p 85802 -o pid=,lstart=,etime=,pcpu=,command= 2>/dev/null || echo 'pid 85802 not running'
for f in "$APH/SPARK.POSTER.PAUSE.json" "$APH/RUNNER.MAINTENANCE.json" "$APH/PRIVACY.ACTIVATION.json" "$APH/OWNER_ORDER.20261110T1642.json"; do
  meta "$f" "$(basename "$f")"
done
echo '-- newest APH files --'
ls -ltT "$APH" 2>/dev/null | head -12
echo '-- serial log tail --'
for f in "$APH"/post_ready_serial*.log "$SESS"/post_ready_serial*.log; do
  [ -e "$f" ] && meta "$f" "$(basename "$f")"
done
ls -ltT "$HOME/Desktop/Aphorism Reel/work"/*serial* "$HOME/Desktop/grokbot_publish_20261109"/*serial* 2>/dev/null | head -10
# last WAIT / maintenance line from known serial logs
for f in "$SESS"/post_ready_serial*.log "$APH"/post_ready_serial*.log "$SESS"/serial*.log; do
  if [ -f "$f" ]; then
    echo "SERIAL_TAIL $f"
    tail -n 8 "$f"
  fi
done

echo '===== SESSION FILE COUNT ====='
echo "walk_files=$(find "$SESS" -type f 2>/dev/null | wc -l | tr -d ' ')"
echo "top_level=$(find "$SESS" -maxdepth 1 -type f 2>/dev/null | wc -l | tr -d ' ')"

echo "DONE_PACED $(date '+%Y-%m-%d %H:%M:%S %Z')"
