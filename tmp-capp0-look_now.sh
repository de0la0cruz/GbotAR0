#!/bin/bash
set +e
export TZ=America/Detroit
sha16() { shasum -a 256 "$1" 2>/dev/null | awk '{print substr($1,1,16)}'; }
statf() { # path
  local f="$1"
  if [ -f "$f" ] || [ -d "$f" ]; then
    stat -f 'path=%N mtime=%Sm size=%z' -t '%Y-%m-%d %H:%M:%S' "$f"
    if [ -f "$f" ]; then echo "sha16=$(sha16 "$f")"; fi
  else
    echo "MISSING $f"
  fi
}
newest() { # dir n
  local d="$1" n="${2:-8}"
  if [ -d "$d" ]; then
    find "$d" -type f -print0 2>/dev/null | xargs -0 stat -f '%m %Sm %N' -t '%Y-%m-%d %H:%M:%S' 2>/dev/null | sort -nr | head -n "$n"
  else
    echo "MISSING dir $d"
  fi
}

echo "===== CLOCK ====="
date '+%Y-%m-%dT%H:%M:%S%z %Z'
hostname

GB="$HOME/Desktop/GbotAR0"
WT="$HOME/Desktop/openai-codex-execution-prompt-ag-ng-2"
AS="$HOME/Library/Application Support/Agentastic.dev"
AGNG="$HOME/Desktop/AGNG2"
APHOR="$HOME/Desktop/Aphorism Reel"
PUB="$HOME/Desktop/grokbot_publish_20261109"
ENG="$HOME/Desktop/AGNG2/AGNG ENGAGEMENT"

echo "===== RECEIPTS_DIR ====="
ls -lt "$GB/receipts" 2>/dev/null | head -12
echo "--- newest receipt files ---"
newest "$GB/receipts" 10

echo "===== FACE_RECEIPTS_IF_ANY ====="
# common face receipts dirs
for d in "$GB/face/receipts" "$GB/state/face/receipts" "$GB/receipts/face"; do
  [ -d "$d" ] && { echo "DIR $d"; newest "$d" 5; }
done

echo "===== CAPSULE ====="
CAP="$GB/state/ir/messages/IR.C0.20261012T152046Z.AGNG_PI_BIND.json"
statf "$CAP"

echo "===== IR_MESSAGES_NEWEST ====="
newest "$GB/state/ir/messages" 8

echo "===== INBOX_OUTBOX ====="
for d in "$GB/inbox-outbox" "$GB/state/inbox-outbox" "$WT/inbox-outbox" "$GB/bridge/inbox-outbox"; do
  if [ -d "$d" ]; then echo "DIR $d"; ls -lt "$d" | head -8; fi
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
find "$GB" "$WT" -maxdepth 4 \( -iname '*user-bridge*' -o -iname 'read_from_cursor*' -o -iname 'read_cursor_ping*' -o -iname 'ping_cursor*' \) 2>/dev/null | head -40
echo "(end bridge find)"

echo "===== WORKTREE ====="
if [ -d "$WT/.git" ]; then
  echo "branch=$(git -C "$WT" rev-parse --abbrev-ref HEAD)"
  git -C "$WT" log -1 --format='HEAD=%h %ci %s'
  git -C "$WT" status -sb | head -20
  echo "--- recent commits (5) ---"
  git -C "$WT" log -5 --format='%h %ci %s'
  echo "--- ahead/behind ---"
  git -C "$WT" status -sb | head -1
  echo "dirty_count=$(git -C "$WT" status --porcelain | wc -l | tr -d ' ')"
fi

echo "===== STATE_INBOX_MEASURE ====="
for f in \
  "$GB/state/inbox/LATEST.json" \
  "$GB/state/measure/LATEST.json" \
  "$GB/inbox/LATEST.json" \
  "$GB/daycycle/handoff/LATEST.md"
do
  statf "$f"
done
# semantic digest if present in measure
if [ -f "$GB/state/measure/LATEST.json" ]; then
  python3 - <<'PY'
import json
from pathlib import Path
p=Path.home()/"Desktop/GbotAR0/state/measure/LATEST.json"
try:
    d=json.loads(p.read_text())
    # print compact key fields
    for k in ["at","measured_at","digest","digest16","semantic_digest","semantic_digest16","sha16","incoming_fresh_24h_total","owner_inject_ready_total","ready_total"]:
        if k in d: print(f"measure.{k}={d[k]}")
    # nested
    def walk(obj, prefix="", depth=0):
        if depth>2: return
        if isinstance(obj, dict):
            for k,v in obj.items():
                if k.lower() in ("semantic_digest","semantic_digest16","digest16","incoming_fresh_24h_total","owner_inject_ready_total","ready_total","measured_at","digest"):
                    print(f"{prefix}.{k}={v}" if prefix else f"{k}={v}")
                elif isinstance(v, dict):
                    walk(v, f"{prefix}.{k}" if prefix else k, depth+1)
    walk(d)
except Exception as e:
    print("measure parse err", e)
PY
fi
if [ -f "$GB/state/inbox/LATEST.json" ]; then
  python3 - <<'PY'
import json
from pathlib import Path
p=Path.home()/"Desktop/GbotAR0/state/inbox/LATEST.json"
try:
    d=json.loads(p.read_text())
    for k in ["at","measured_at","incoming_fresh_24h_total","owner_inject_ready_total","ready_total","count","fresh"]:
        if k in d: print(f"inbox.{k}={d[k]}")
    def walk(obj, prefix="", depth=0):
        if depth>2: return
        if isinstance(obj, dict):
            for k,v in obj.items():
                if any(s in k.lower() for s in ("fresh","ready","inject","total","count","measured")):
                    if not isinstance(v,(dict,list)):
                        print(f"{prefix}.{k}={v}" if prefix else f"inbox.{k}={v}")
                elif isinstance(v, dict):
                    walk(v, f"{prefix}.{k}" if prefix else f"inbox.{k}", depth+1)
    walk(d)
except Exception as e:
    print("inbox parse err", e)
PY
fi

echo "===== AGENTASTIC ====="
date '+now=%Y-%m-%dT%H:%M:%S%z'
ps -p 659 -o pid,etime,pcpu,lstart,command 2>/dev/null
echo "--- pgrep agentastic ---"
pgrep -lf -i agentastic | head -15
PRIM="$AS/instances/primary.json"
statf "$PRIM"
if [ -f "$PRIM" ]; then
  echo "primary.json content:"
  cat "$PRIM"
  echo
fi
echo "--- recent app-support writes (8 min) ---"
# list recently modified under Agentastic.dev (maxdepth 3), skip huge walks of conversations if possible
find "$AS" -type f -mmin -8 \( -name '*.json' -o -name '*.jsonl' -o -name '*.sqlite' -o -name '*.sqlite-wal' -o -name 'workspace-state*' -o -name 'settings.json' \) -print0 2>/dev/null \
  | xargs -0 stat -f '%m %Sm %N' -t '%Y-%m-%d %H:%M:%S' 2>/dev/null | sort -nr | head -25

echo "===== SPARK_LOCATE ====="
# Fast locate of current spark turn files
mdfind -onlyin "$HOME/Desktop" 'kMDItemFSName == "TURN_RESUME_AFTER_*"c' 2>/dev/null | head -20
echo "--- mdfind BATCH ---"
mdfind -onlyin "$HOME/Desktop" 'kMDItemFSName == "BATCH_AVAILABILITY_THROUGH_*"c' 2>/dev/null | head -10
echo "--- mdfind HOLD_0011292 ---"
mdfind -onlyin "$HOME/Desktop" 'kMDItemFSName == "HOLD_0011292*"c' 2>/dev/null | head -10
echo "--- find likely dirs ---"
for d in \
  "$AGNG" \
  "$GB" \
  "$WT/.agng" \
  "$HOME/Desktop/AGNG2/spark" \
  "$HOME/Desktop/AGNG2/Spark" \
  "$HOME/Library/Mobile Documents"
do
  [ -d "$d" ] || continue
  found=$(find "$d" -maxdepth 6 \( -name 'TURN_RESUME_AFTER_*' -o -name 'BATCH_AVAILABILITY_THROUGH_*' -o -name 'HOLD_0011292*' \) 2>/dev/null | head -20)
  if [ -n "$found" ]; then
    echo "FOUND under $d"
    echo "$found"
  fi
done

echo "===== G0_MC0_WATCH ====="
W="$WT/.agng/state/G0/mc0-watch/WATCH_LATEST.v1.json"
statf "$W"
if [ -f "$W" ]; then
  python3 - <<'PY'
import json
from pathlib import Path
p=Path.home()/"Desktop/openai-codex-execution-prompt-ag-ng-2/.agng/state/G0/mc0-watch/WATCH_LATEST.v1.json"
d=json.loads(p.read_text())
# print compact
for k,v in d.items():
    s=str(v)
    if len(s)>200: s=s[:200]+"..."
    print(f"  {k}: {s}")
PY
fi
ls -lt "$WT/.agng/state/G0/mc0-watch" 2>/dev/null | head -8

echo "===== PRODUCE_V6 ====="
statf "$ENG/video/PRODUCTION.STATUS.v6.json"
if [ -f "$ENG/video/PRODUCTION.STATUS.v6.json" ]; then
  python3 - <<'PY'
import json
from pathlib import Path
p=Path.home()/"Desktop/AGNG2/AGNG ENGAGEMENT/video/PRODUCTION.STATUS.v6.json"
d=json.loads(p.read_text())
for k in ["status","collage_ready","known_texts","remaining","posting","updated_at","at","mtime","pid"]:
    if k in d: print(f"  {k}={d[k]}")
# dump short
def pick(obj, keys, prefix=""):
    if isinstance(obj, dict):
        for k,v in obj.items():
            if k in keys or any(x in k.lower() for x in ("collage","known","remain","post","status","count","ready")):
                if not isinstance(v,(dict,list)):
                    print(f"{prefix}{k}={v}")
            if isinstance(v, dict):
                pick(v, keys, prefix+k+".")
pick(d, set())
PY
fi
statf "$ENG/video/logs/produce_v6.pid"
statf "$ENG/video/logs/produce_v6.log"
if [ -f "$ENG/video/logs/produce_v6.pid" ]; then
  pid=$(tr -d ' \n' < "$ENG/video/logs/produce_v6.pid")
  echo "produce_v6 pidfile=$pid"
  ps -p "$pid" -o pid,etime,pcpu,lstart,command 2>/dev/null
fi
echo "---- produce_v6.log tail ----"
tail -n 5 "$ENG/video/logs/produce_v6.log" 2>/dev/null

echo "===== SERIAL_POSTER ====="
ps -p 85800 -o pid,etime,pcpu,lstart,command 2>/dev/null
statf "$APHOR/work/RUNNER.MAINTENANCE.json"
if [ -f "$APHOR/work/RUNNER.MAINTENANCE.json" ]; then
  echo "maintenance sha16=$(sha16 "$APHOR/work/RUNNER.MAINTENANCE.json")"
  python3 - <<'PY'
import json
from pathlib import Path
p=Path.home()/"Desktop/Aphorism Reel/work/RUNNER.MAINTENANCE.json"
try:
    d=json.loads(p.read_text())
    print(json.dumps(d, indent=2)[:800])
except Exception as e:
    print("parse err", e)
PY
fi
# serial log
echo "--- serial / ensure logs newest ---"
newest "$APHOR/work" 8
# tail any WAIT log
for f in "$APHOR/work/ENSURE.POSTING.log" "$APHOR/work/SPARK.ATTEMPTS.tsv" "$APHOR/work/runner.log" "$APHOR/work/SERIAL.log"; do
  [ -f "$f" ] && { echo "TAIL $f"; statf "$f"; tail -n 4 "$f"; }
done
# find latest log mentioning WAIT maintenance
ls -lt "$APHOR/work"/*.log 2>/dev/null | head -8

echo "===== PACED_RUN ====="
pgrep -lf 'agng_vid_paced_run' | head -10
# prior pid 91927
ps -p 91927 -o pid,etime,pcpu,lstart,command 2>/dev/null
statf "$PUB/DRIVER.lock"
if [ -f "$PUB/DRIVER.lock" ]; then
  echo "lock sha16=$(sha16 "$PUB/DRIVER.lock")"
  cat "$PUB/DRIVER.lock"
  echo
fi

echo "===== DAY_LEDGER ====="
LED="$ENG/drafts/PUBLISH_LEDGER.20261112.jsonl"
statf "$LED"
if [ -f "$LED" ]; then
  echo "line_count=$(wc -l < "$LED" | tr -d ' ')"
  echo "---- last 8 lines ----"
  tail -n 8 "$LED"
fi
# also current run log if paced writes one
echo "--- paced recent logs ---"
ls -lt "$PUB"/*.log "$PUB"/*.json "$ENG"/video/logs/*paced* 2>/dev/null | head -15
# find current run transcript
mdfind -onlyin "$PUB" 'kMDItemFSName == "*paced*"c' 2>/dev/null | head
# recent files in publish dir last 20 min
echo "--- publish dir recent 20 min ---"
find "$PUB" -type f -mmin -20 -print0 2>/dev/null | xargs -0 stat -f '%m %Sm %N' -t '%Y-%m-%d %H:%M:%S' 2>/dev/null | sort -nr | head -20

echo "===== OWNER_ORDER_PRIVACY ====="
statf "$APHOR/work/OWNER_ORDER.20261110T1642.json"
statf "$APHOR/work/PRIVACY.ACTIVATION.json"
statf "$APHOR/work/PRIVACY.QUARANTINE.json"

echo "===== DAYCYCLE ====="
statf "$GB/daycycle/handoff/LATEST.md"
ls -lt "$GB/daycycle/archive/2026-11-12" 2>/dev/null | head
ls -lt "$GB/daycycle/archive" 2>/dev/null | head -5

echo "===== DONE ====="
date '+%Y-%m-%dT%H:%M:%S%z %Z'
