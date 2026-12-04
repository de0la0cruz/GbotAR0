#!/bin/bash
# look-only Capp0+Cursor audit, 2026-11-16 ~17:30 ET
set +e
export TZ=America/Detroit
sha16() { shasum -a 256 "$1" 2>/dev/null | awk '{print substr($1,1,16)}'; }
statf() {
  local f="$1"
  if [ -e "$f" ]; then
    stat -f 'path=%N mtime=%Sm size=%z' -t '%Y-%m-%d %H:%M:%S' "$f"
    [ -f "$f" ] && echo "sha16=$(sha16 "$f")"
  else
    echo "MISSING $f"
  fi
}

echo "===== HOST ====="
date '+%Y-%m-%dT%H:%M:%S%z %Z'
hostname
echo "LocalHostName=$(scutil --get LocalHostName 2>/dev/null)"
echo "ComputerName=$(scutil --get ComputerName 2>/dev/null)"

GB="$HOME/Desktop/GbotAR0"
WT="$HOME/Desktop/openai-codex-execution-prompt-ag-ng-2"
AS="$HOME/Library/Application Support/Agentastic.dev"
APHOR="$HOME/Desktop/Aphorism Reel"
PUB="$HOME/Desktop/grokbot_publish_20261109"
ENG="$HOME/Desktop/AGNG2/AGNG ENGAGEMENT"
SPARK="$HOME/Desktop/AGNG2/AGNG Spark/AGNG Spark MC0 RESUME 1000001 20261108T222000Z"
WORK="$APHOR/work"

echo "===== AGENTASTIC ====="
ps -p 659 -o pid,ppid,pcpu,etime,lstart,command 2>/dev/null || echo "pid 659 not running"
pgrep -lf 'Agentastic|agentastic' 2>/dev/null | head -20
PRIM="$AS/instances/primary.json"
echo "DIR $AS exists=$([ -d "$AS" ] && echo yes || echo no)"
ls -lt "$AS/instances" 2>/dev/null | head -8
statf "$PRIM"
if [ -f "$PRIM" ]; then echo "----- primary content -----"; cat "$PRIM"; echo; fi
echo "--- app-support recent writes 10 min ---"
find "$AS" -type f -mmin -10 2>/dev/null | while read -r f; do statf "$f"; done
echo "(end app-support recent)"

echo "===== RECEIPTS ====="
ls -lt "$GB/receipts" 2>/dev/null | head -12
echo "--- recursive newer than Nov 11 ---"
find "$GB/receipts" -type f -newermt "2026-11-11 00:00:00" 2>/dev/null | head -20
echo "(end receipts since Nov 11)"
echo "--- recursive mtime after 17:23:16 today ---"
find "$GB/receipts" -type f -newermt "2026-11-16 17:23:16" 2>/dev/null | head -20
echo "(end receipts since last digest)"

echo "===== CAPSULE ====="
CAP="$GB/state/ir/messages/IR.C0.20261012T152046Z.AGNG_PI_BIND.json"
statf "$CAP"
if [ -f "$CAP" ]; then cat "$CAP"; echo; fi

echo "===== IR MESSAGES NEWEST ====="
ls -lt "$GB/state/ir/messages" 2>/dev/null | head -8

echo "===== FROM_GROK / FROM_CURSOR / INBOX-OUTBOX ====="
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
echo "--- inbox-outbox newest ---"
for d in "$GB/inbox-outbox" "$GB/state/inbox-outbox" "$WT/inbox-outbox"; do
  if [ -d "$d" ]; then
    echo "DIR $d"
    ls -lt "$d" 2>/dev/null | head -8
  fi
done

echo "===== USER_BRIDGE ====="
find "$GB" "$WT" -maxdepth 4 \( -iname '*user-bridge*' -o -iname 'read_from_cursor*' -o -iname 'read_cursor_ping*' -o -iname 'ping_cursor*' \) 2>/dev/null | head -40
echo "(end bridge find)"

echo "===== WORKTREE ====="
if [ -d "$WT/.git" ]; then
  echo "branch=$(git -C "$WT" rev-parse --abbrev-ref HEAD)"
  git -C "$WT" log -1 --format='HEAD=%h %ci %s'
  git -C "$WT" status -sb | head -25
  echo "--- recent commits (5) ---"
  git -C "$WT" log -5 --format='%h %ci %s'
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
if [ -f "$GB/state/measure/LATEST.json" ]; then
  python3 - <<'PY'
import json,hashlib,os
p=os.path.expanduser("~/Desktop/GbotAR0/state/measure/LATEST.json")
raw=open(p,"rb").read()
print("measure_file_sha16", hashlib.sha256(raw).hexdigest()[:16])
try:
    d=json.loads(raw)
    for k in ("digest","digest16","semantic_digest","semantic_digest16","sha16","measured_at","at","incoming_fresh_24h_total","owner_inject_ready_total","ready_total"):
        if k in d: print(f"measure.{k}={d[k]}")
    print("measure_keys", ",".join(list(d.keys())[:30]))
except Exception as e:
    print("measure_parse_err", e)
p2=os.path.expanduser("~/Desktop/GbotAR0/state/inbox/LATEST.json")
if os.path.exists(p2):
    raw=open(p2,"rb").read()
    print("inbox_file_sha16", hashlib.sha256(raw).hexdigest()[:16])
    try:
        d=json.loads(raw)
        for k in ("digest","digest16","sha16","measured_at","at","incoming_fresh_24h_total","owner_inject_ready_total","ready_total"):
            if k in d: print(f"inbox.{k}={d[k]}")
        print("inbox_keys", ",".join(list(d.keys())[:30]))
    except Exception as e:
        print("inbox_parse_err", e)
PY
fi

echo "===== DAYCYCLE ====="
statf "$GB/daycycle/handoff/LATEST.md"
ls -lt "$GB/daycycle/archive" 2>/dev/null | head -8
for d in 2026-11-12 2026-11-13 2026-11-14 2026-11-15 2026-11-16; do
  if [ -d "$GB/daycycle/archive/$d" ]; then echo "HAS archive $d"; ls -lt "$GB/daycycle/archive/$d" | head -5; else echo "NO archive $d"; fi
done

echo "===== G0 MC0 WATCH ====="
W="$WT/.agng/state/G0/mc0-watch/WATCH_LATEST.v1.json"
statf "$W"
if [ -f "$W" ]; then python3 -c 'import json; from pathlib import Path; d=json.loads(Path.home().joinpath("Desktop/openai-codex-execution-prompt-ag-ng-2/.agng/state/G0/mc0-watch/WATCH_LATEST.v1.json").read_text());
import json as J
print(J.dumps(d, indent=2)[:4000])'; fi

echo "===== PACED ====="
pgrep -lf 'agng_vid_paced_run|post_spark_continue' 2>/dev/null || echo "no paced pid"
LOCK="$PUB/DRIVER.lock"
if [ -e "$LOCK" ]; then statf "$LOCK"; echo "----- lock content -----"; cat "$LOCK"; echo; else echo "DRIVER.lock absent"; fi
echo "--- ledgers ---"
ls -lt "$ENG/drafts"/PUBLISH_LEDGER*.jsonl 2>/dev/null | head -8
for y in 20261112 20261113 20261114 20261115 20261116; do
  f="$ENG/drafts/PUBLISH_LEDGER.$y.jsonl"
  if [ -f "$f" ]; then statf "$f"; echo "line_count=$(wc -l < "$f" | tr -d ' ')"; fi
done
if [ -f "$ENG/drafts/PUBLISH_LEDGER.20261116.jsonl" ]; then
  echo "----- last 12 ledger lines -----"
  tail -12 "$ENG/drafts/PUBLISH_LEDGER.20261116.jsonl"
  echo "----- end ledger -----"
fi
echo "--- publish recent 20 min ---"
find "$PUB" -type f -mmin -20 -print0 2>/dev/null | xargs -0 stat -f '%m %Sm %N' -t '%Y-%m-%d %H:%M:%S' 2>/dev/null | sort -nr | head -16
echo "(end publish recent)"
for f in "$PUB/agng_vid_paced_run.log" "$PUB/paced_run.log"; do
  if [ -f "$f" ]; then statf "$f"; echo "----- tail $f -----"; tail -n 20 "$f"; fi
done

echo "===== PRODUCE_V6 ====="
pgrep -lf 'produce_v6' 2>/dev/null || echo "no produce_v6 pid"
statf "$ENG/video/PRODUCTION.STATUS.v6.json"
if [ -f "$ENG/video/PRODUCTION.STATUS.v6.json" ]; then
  python3 -c 'import json,sys; from pathlib import Path; print(json.dumps(json.loads(Path.home().joinpath("Desktop/AGNG2/AGNG ENGAGEMENT/video/PRODUCTION.STATUS.v6.json").read_text()), indent=2)[:2500])'
fi
if [ -f "$ENG/video/logs/produce_v6.pid" ]; then
  statf "$ENG/video/logs/produce_v6.pid"
  pid=$(tr -d ' \n' < "$ENG/video/logs/produce_v6.pid")
  echo "produce_v6 pidfile=$pid"
  ps -p "$pid" -o pid,etime,pcpu,lstart,command 2>/dev/null
fi
echo "---- produce_v6.log tail ----"
tail -n 3 "$ENG/video/logs/produce_v6.log" 2>/dev/null
ps -p 34971 -o pid,ppid,pcpu,etime,lstart,command 2>/dev/null || echo "pid 34971 not running"

echo "===== SERIAL / PRIVACY ====="
ps -p 85800 -o pid,ppid,pcpu,etime,lstart,command 2>/dev/null || echo "pid 85800 not running"
pgrep -lf 'post_ready_serial|post_spark|ensure.post' | head -8
for f in \
  "$WORK/RUNNER.MAINTENANCE.json" \
  "$WORK/PRIVACY.ACTIVATION.json" \
  "$WORK/PRIVACY.REVIEW.json" \
  "$WORK/PRIVACY.QUARANTINE.json" \
  "$WORK/OWNER_ORDER.20261110T1642.json" \
  "$WORK/OWNER_CLEARANCE.json"
do
  statf "$f"
done
echo "--- newest work files (12) ---"
find "$WORK" -type f -print0 2>/dev/null | xargs -0 stat -f '%m %Sm %N' -t '%Y-%m-%d %H:%M:%S' 2>/dev/null | sort -nr | head -12
echo "--- logs newest ---"
ls -lt "$WORK"/*.log 2>/dev/null | head -6
if [ -f "$WORK/POST_READY.serial.log" ]; then
  statf "$WORK/POST_READY.serial.log"
  echo "----- last 12 serial -----"
  tail -12 "$WORK/POST_READY.serial.log"
  echo "----- end serial -----"
fi

echo "===== SPARK ====="
echo "--- anything newer than 2026-11-12 13:16:16 ---"
newer=$(find "$SPARK" -type f -newermt "2026-11-12 13:16:16" 2>/dev/null | wc -l | tr -d ' ')
echo "newer_count=$newer"
find "$SPARK" -type f -newermt "2026-11-12 13:16:16" 2>/dev/null | head -15
echo "(end newer than turn end)"
statf "$SPARK/TURN_END_READBACK_THROUGH_0011640.20261112T181616Z.json"
ls -lt "$SPARK" 2>/dev/null | head -8

echo "===== DONE ====="
date '+%Y-%m-%dT%H:%M:%S%z %Z'
