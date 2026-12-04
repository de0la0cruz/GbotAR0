#!/bin/bash
set +e
export TZ=America/Detroit
sha16() { shasum -a 256 "$1" 2>/dev/null | awk '{print substr($1,1,16)}'; }
statf() { local f="$1"; if [ -e "$f" ]; then stat -f 'path=%N mtime=%Sm size=%z' -t '%Y-%m-%d %H:%M:%S' "$f"; [ -f "$f" ] && echo "sha16=$(sha16 "$f")"; else echo "MISSING $f"; fi; }
newest() { local d="$1" n="${2:-8}"; if [ -d "$d" ]; then find "$d" -type f -print0 2>/dev/null | xargs -0 stat -f '%m %Sm %N' -t '%Y-%m-%d %H:%M:%S' 2>/dev/null | sort -nr | head -n "$n"; else echo "MISSING dir $d"; fi; }

echo "===== HOST ====="
date '+%Y-%m-%dT%H:%M:%S%z %Z'
hostname
echo "LocalHostName=$(scutil --get LocalHostName 2>/dev/null)"
echo "ComputerName=$(scutil --get ComputerName 2>/dev/null)"
echo "HostName=$(scutil --get HostName 2>/dev/null || echo not set)"

GB="$HOME/Desktop/GbotAR0"
WT="$HOME/Desktop/openai-codex-execution-prompt-ag-ng-2"
AS="$HOME/Library/Application Support/Agentastic.dev"
APHOR="$HOME/Desktop/Aphorism Reel"
PUB="$HOME/Desktop/grokbot_publish_20261109"
ENG="$HOME/Desktop/AGNG2/AGNG ENGAGEMENT"
SPARK="$HOME/Desktop/AGNG2/AGNG Spark/AGNG Spark MC0 RESUME 1000001 20261108T222000Z"

echo "===== RECEIPTS_DIR ====="
ls -lt "$GB/receipts" 2>/dev/null | head -12
echo "--- newest receipt files ---"
newest "$GB/receipts" 8
echo "===== RECEIPTS_SINCE_NOV11 ====="
find "$GB/receipts" -type f -newermt '2026-11-11 00:00:00' 2>/dev/null
echo "(end receipts since Nov 11)"

echo "===== CAPSULE ====="
CAP="$GB/state/ir/messages/IR.C0.20261012T152046Z.AGNG_PI_BIND.json"
statf "$CAP"

echo "===== IR_MESSAGES_NEWEST ====="
newest "$GB/state/ir/messages" 6

echo "===== INBOX_OUTBOX ====="
for d in "$GB/inbox-outbox" "$GB/state/inbox-outbox" "$WT/inbox-outbox" "$GB/bridge/inbox-outbox"; do
  if [ -d "$d" ]; then echo "DIR $d"; ls -lt "$d" | head -6; fi
done
echo "--- FROM files ---"
for f in \
  "$GB/inbox-outbox/FROM_GROK_BOT.txt" \
  "$GB/inbox-outbox/FROM_CURSOR.txt" \
  "$GB/state/inbox-outbox/FROM_GROK_BOT.txt" \
  "$GB/state/inbox-outbox/FROM_CURSOR.txt" \
  "$WT/inbox-outbox/FROM_GROK_BOT.txt" \
  "$WT/inbox-outbox/FROM_CURSOR.txt"
do
  if [ -f "$f" ]; then statf "$f"; fi
done

echo "===== USER_BRIDGE ====="
find "$GB" "$WT" -maxdepth 5 \( -iname '*user-bridge*' -o -iname 'read_from_cursor*' -o -iname 'read_cursor_ping*' -o -iname 'ping_cursor*' \) 2>/dev/null | head -40
echo "(end bridge find)"

echo "===== WORKTREE ====="
if [ -d "$WT/.git" ]; then
  echo "branch=$(git -C "$WT" rev-parse --abbrev-ref HEAD)"
  git -C "$WT" log -1 --format='HEAD=%h %ci %s'
  git -C "$WT" status -sb | head -20
  echo "--- recent commits (5) ---"
  git -C "$WT" log -5 --format='%h %ci %s'
  echo "dirty_count=$(git -C "$WT" status --porcelain | wc -l | tr -d ' ')"
  git -C "$WT" rev-list --left-right --count origin/$(git -C "$WT" rev-parse --abbrev-ref HEAD)...HEAD 2>/dev/null | awk '{print "ahead_behind origin left="$1" right="$2}'
fi

echo "===== STATE_INBOX_MEASURE ====="
for f in \
  "$GB/state/inbox/LATEST.json" \
  "$GB/state/measure/LATEST.json" \
  "$GB/inbox/LATEST.json" \
  "$GB/state/inbox/measure/LATEST.json" \
  "$GB/daycycle/handoff/LATEST.md"
do
  statf "$f"
done
if [ -f "$GB/state/inbox/LATEST.json" ]; then
  python3 - <<'PY'
import json
from pathlib import Path
p=Path.home()/"Desktop/GbotAR0/state/inbox/LATEST.json"
d=json.loads(p.read_text())
for k in ["at","measured_at","incoming_fresh_24h_total","owner_inject_ready_total","ready_total"]:
    if k in d: print(f"inbox.{k}={d[k]}")
def walk(obj, prefix="", depth=0):
    if depth>2: return
    if isinstance(obj, dict):
        for k,v in obj.items():
            if any(s in k.lower() for s in ("fresh","ready","inject","total","measured","digest","sha")):
                if not isinstance(v,(dict,list)):
                    print(f"{prefix}.{k}={v}" if prefix else f"inbox.{k}={v}")
            elif isinstance(v, dict):
                walk(v, f"{prefix}.{k}" if prefix else f"inbox.{k}", depth+1)
walk(d)
PY
fi

echo "===== AGENTASTIC ====="
date '+now=%Y-%m-%dT%H:%M:%S%z'
ps -p 659 -o pid,etime,pcpu,lstart,command 2>/dev/null
PRIM="$AS/instances/primary.json"
statf "$PRIM"
[ -f "$PRIM" ] && { echo "primary.json content:"; cat "$PRIM"; echo; }

echo "===== PRODUCE_V6 ====="
statf "$ENG/video/PRODUCTION.STATUS.v6.json"
if [ -f "$ENG/video/PRODUCTION.STATUS.v6.json" ]; then
  python3 - <<'PY'
import json
from pathlib import Path
d=json.loads((Path.home()/"Desktop/AGNG2/AGNG ENGAGEMENT/video/PRODUCTION.STATUS.v6.json").read_text())
print(json.dumps(d, indent=2)[:2500])
PY
fi
if [ -f "$ENG/video/logs/produce_v6.pid" ]; then
  statf "$ENG/video/logs/produce_v6.pid"
  pid=$(tr -d ' \n' < "$ENG/video/logs/produce_v6.pid")
  echo "produce_v6 pidfile=$pid"
  ps -p "$pid" -o pid,etime,pcpu,lstart,command 2>/dev/null || echo "produce pid not running"
fi

echo "===== PACED_LOCK_LEDGER ====="
date '+paced_glance=%Y-%m-%dT%H:%M:%S%z'
pgrep -lf 'agng_vid_paced_run|post_spark_continue' | head -12
statf "$PUB/DRIVER.lock"
if [ -f "$PUB/DRIVER.lock" ]; then echo "----- lock body -----"; cat "$PUB/DRIVER.lock"; echo; fi
ls -lt "$ENG/drafts"/PUBLISH_LEDGER*.jsonl 2>/dev/null | head -6
LED="$ENG/drafts/PUBLISH_LEDGER.20261117.jsonl"
if [ -f "$LED" ]; then
  statf "$LED"
  echo "line_count=$(wc -l < "$LED" | tr -d ' ')"
  echo "----- ledger last 16 lines -----"
  tail -n 16 "$LED"
  echo "----- end ledger tail -----"
fi
LOG="$PUB/agng_vid_paced_run.log"
if [ -f "$LOG" ]; then
  statf "$LOG"
  echo "----- key events after 16:32 ET (21:32Z) -----"
  grep -E '2026-11-17T2[12]' "$LOG" | grep -E 'POSTED|CANCELLED|ERROR|WARN|LOCK_|SUMMARY|HOLD|block|pause|SKIPPED|PENDING|BEGIN|PLAN|replan|Share|caption|oembed|permalink|FINISHED|released|acquire' | tail -120
  echo "----- last 60 log lines -----"
  tail -n 60 "$LOG"
fi
echo "--- publish recent 20 min ---"
find "$PUB" -type f -mmin -20 -print0 2>/dev/null | xargs -0 stat -f '%m %Sm %N' -t '%Y-%m-%d %H:%M:%S' 2>/dev/null | sort -nr | head -20
echo "(end publish recent)"

echo "===== SPARK_NEWER ====="
find "$SPARK" -type f -newermt '2026-11-12 13:16:16' -print0 2>/dev/null | xargs -0 stat -f '%m %Sm %N' -t '%Y-%m-%d %H:%M:%S' 2>/dev/null | sort -nr | head -8
echo "(end spark newer)"

echo "===== OWNER_ORDER_PRIVACY ====="
statf "$APHOR/work/OWNER_ORDER.20261110T1642.json"
statf "$APHOR/work/RUNNER.MAINTENANCE.json"
statf "$APHOR/work/PRIVACY.ACTIVATION.json"

echo "===== DAYCYCLE ====="
statf "$GB/daycycle/handoff/LATEST.md"
ls -lt "$GB/daycycle/archive" 2>/dev/null | head -5

echo "===== DONE ====="
date '+%Y-%m-%dT%H:%M:%S%z %Z'
