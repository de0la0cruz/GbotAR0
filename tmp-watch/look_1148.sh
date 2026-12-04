#!/bin/bash
# look-only Capp0+Cursor audit, 2026-11-18 ~11:48 ET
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
echo "HostName=$(scutil --get HostName 2>/dev/null)"

GB="$HOME/Desktop/GbotAR0"
WT="$HOME/Desktop/openai-codex-execution-prompt-ag-ng-2"
AS="$HOME/Library/Application Support/Agentastic.dev"
APHOR="$HOME/Desktop/Aphorism Reel"
PUB="$HOME/Desktop/grokbot_publish_20261109"
ENG="$HOME/Desktop/AGNG2/AGNG ENGAGEMENT"
SPARK="$HOME/Desktop/AGNG2/AGNG Spark/AGNG Spark MC0 RESUME 1000001 20261108T222000Z"
WORK="$APHOR/work"
LAST_DIGEST="2026-11-18 11:45:09"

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
echo "--- recursive mtime after last digest $LAST_DIGEST ---"
find "$GB/receipts" -type f -newermt "$LAST_DIGEST" 2>/dev/null | head -20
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
find "$GB" "$WT" -maxdepth 5 \( -iname '*user-bridge*' -o -iname 'read_from_cursor*' -o -iname 'read_cursor_ping*' -o -iname 'ping_cursor*' \) 2>/dev/null | head -40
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
python3 - <<'PY'
import json,hashlib,os
def dump(label,p):
    if not os.path.exists(p):
        print(label, 'MISSING')
        return
    raw=open(p,'rb').read()
    print(f'{label}_file_sha16', hashlib.sha256(raw).hexdigest()[:16], 'size', len(raw))
    try:
        d=json.loads(raw)
        for k in ('digest','digest16','semantic_digest','semantic_digest16','observation_digest16','sha16','file_sha16','measured_at','at','incoming_fresh_24h_total','owner_inject_ready_total','ready_total'):
            if k in d: print(f'{label}.{k}={d[k]}')
        print(f'{label}_keys', ','.join(list(d.keys())[:40]))
    except Exception as e:
        print(label+'_parse_err', e)
dump('measure', os.path.expanduser('~/Desktop/GbotAR0/state/measure/LATEST.json'))
dump('inbox', os.path.expanduser('~/Desktop/GbotAR0/state/inbox/LATEST.json'))
PY

echo "===== DAYCYCLE ====="
statf "$GB/daycycle/handoff/LATEST.md"
ls -lt "$GB/daycycle/archive" 2>/dev/null | head -8
for d in 2026-11-16 2026-11-17 2026-11-18; do
  if [ -d "$GB/daycycle/archive/$d" ]; then echo "HAS archive $d"; ls -lt "$GB/daycycle/archive/$d" | head -5; else echo "NO archive $d"; fi
done

echo "===== G0 MC0 WATCH ====="
W="$WT/.agng/state/G0/mc0-watch/WATCH_LATEST.v1.json"
statf "$W"
if [ -f "$W" ]; then python3 -c 'import json; from pathlib import Path; d=json.loads(Path.home().joinpath("Desktop/openai-codex-execution-prompt-ag-ng-2/.agng/state/G0/mc0-watch/WATCH_LATEST.v1.json").read_text()); print(json.dumps(d, indent=2)[:4000])'; fi

echo "===== ROUTER RECEIPTS ====="
RR="$GB/state/router/receipts"
if [ -d "$RR" ]; then
  echo "DIR $RR"
  ls -lt "$RR" 2>/dev/null | head -10
  echo "--- router receipts newer than last digest $LAST_DIGEST ---"
  find "$RR" -type f -newermt "$LAST_DIGEST" 2>/dev/null | head -15
  echo "(end new router receipts)"
else
  echo "MISSING $RR"
fi

echo "===== PACED ====="
pgrep -lf 'agng_vid_paced_run|post_spark_continue|agng-eng-video' 2>/dev/null || echo "no paced pid"
LOCK="$PUB/DRIVER.lock"
if [ -e "$LOCK" ]; then statf "$LOCK"; echo "----- lock content -----"; cat "$LOCK"; echo; else echo "DRIVER.lock absent"; fi
echo "--- lock.sh status ---"
for s in "$PUB/lock.sh" "$ENG/lock.sh" "$ENG/scripts/lock.sh" "$GB/bin/lock.sh" "$HOME/Desktop/AGNG2/scripts/lock.sh"; do
  if [ -x "$s" ] || [ -f "$s" ]; then echo "FOUND $s"; bash "$s" status agng-eng-video 2>/dev/null; fi
done
find "$PUB" "$ENG" "$GB/bin" -maxdepth 3 -name 'lock.sh' 2>/dev/null | head -8
echo "--- mid-run pid 23900 ---"
ps -p 23900 -o pid,ppid,pcpu,etime,lstart,command 2>/dev/null || echo "pid 23900 not running"
echo "--- stdout / run summary ---"
for f in   "$PUB/agng_vid_paced_run.stdout.log"   "$PUB/agng_vid_paced_run.stdout"   "$PUB/paced_run.stdout.log"   "$PUB/agng_vid_paced_run.out"   "$PUB"/agng_vid_paced_run*.stdout*   "$PUB"/RUN_SUMMARY*   "$ENG"/drafts/RUN_SUMMARY*   "$PUB"/logs/agng_vid_paced_run.stdout.log
do
  for g in $f; do
    if [ -f "$g" ]; then statf "$g"; fi
  done
done
find "$PUB" "$ENG" -maxdepth 3 \( -iname '*RUN_SUMMARY*' -o -iname '*paced*stdout*' \) -mmin -40 2>/dev/null | head -20
echo "(end stdout / run summary find)"
echo "--- ledgers ---"

ls -lt "$ENG/drafts"/PUBLISH_LEDGER*.jsonl 2>/dev/null | head -8
LED="$ENG/drafts/PUBLISH_LEDGER.20261118.jsonl"
LED17="$ENG/drafts/PUBLISH_LEDGER.20261117.jsonl"
if [ ! -f "$LED" ] && [ -f "$LED17" ]; then LED="$LED17"; fi
if [ -f "$LED" ]; then
  statf "$LED"
  echo "line_count=$(wc -l < "$LED" | tr -d ' ')"
  echo "----- last 20 ledger lines -----"
  tail -20 "$LED"
  echo "----- end ledger -----"
fi
echo "--- publish recent 20 min ---"
find "$PUB" -type f -mmin -20 -print0 2>/dev/null | xargs -0 stat -f '%m %Sm %N' -t '%Y-%m-%d %H:%M:%S' 2>/dev/null | sort -nr | head -25
echo "(end publish recent)"
for f in "$PUB/agng_vid_paced_run.log" "$PUB/paced_run.log"; do
  if [ -f "$f" ]; then statf "$f"; echo "----- tail $f -----"; tail -n 120 "$f"; fi
done

echo "===== PRODUCE_V6 ====="
pgrep -lf 'produce_v6' 2>/dev/null || echo "no produce_v6 pid"
statf "$ENG/video/PRODUCTION.STATUS.v6.json"
if [ -f "$ENG/video/PRODUCTION.STATUS.v6.json" ]; then
  python3 -c 'import json; from pathlib import Path; print(json.dumps(json.loads(Path.home().joinpath("Desktop/AGNG2/AGNG ENGAGEMENT/video/PRODUCTION.STATUS.v6.json").read_text()), indent=2)[:2500])'
fi
if [ -f "$ENG/video/logs/produce_v6.pid" ]; then
  statf "$ENG/video/logs/produce_v6.pid"
  pid=$(tr -d ' \n' < "$ENG/video/logs/produce_v6.pid")
  echo "produce_v6 pidfile=$pid"
  ps -p "$pid" -o pid,etime,pcpu,lstart,command 2>/dev/null
fi
echo "---- produce_v6.log tail ----"
if [ -f "$ENG/video/logs/produce_v6.log" ]; then
  statf "$ENG/video/logs/produce_v6.log"
  tail -n 8 "$ENG/video/logs/produce_v6.log"
fi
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
  "$WORK/OWNER_CLEARANCE.json" \
  "$WORK/SPARK.POSTER.PAUSE.json" \
  "$APHOR/SPARK.POSTER.PAUSE.json" \
  "$SPARK/SPARK.POSTER.PAUSE.json"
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
find "$HOME/Desktop" -maxdepth 4 -name 'SPARK.POSTER.PAUSE.json' 2>/dev/null | head -8
ls -lt "$SPARK" 2>/dev/null | head -8

echo "===== FACE / CLI GLANCE ====="
# light CLI presence only; look-only, no poll --act
if [ -x "$HOME/Desktop/GbotAR0/bin/gbotar0" ]; then
  echo "gbotar0 present"
  ls -lt "$HOME/Desktop/GbotAR0/bin/gbotar0" | head -1
else
  echo "gbotar0 missing"
fi


echo "===== ROUTER CARD DELIVERY ====="
find "$HOME/Desktop" "$GB" "$HOME/Library/Application Support/Agentastic.dev" -maxdepth 6 -name 'card.delivery.json' 2>/dev/null | head -30 | while read -r f; do
  stat -f 'path=%N mtime=%Sm size=%z' -t '%Y-%m-%d %H:%M:%S' "$f"
  shasum -a 256 "$f" 2>/dev/null | awk '{print "sha16=" substr($1,1,16)}'
done
echo "(end card.delivery)"
echo "===== CLOSE RECEIPT ====="
CR="$HOME/Desktop/GbotAR0/daycycle/archive/2026-11-17/CLOSE_RECEIPT.json"
if [ -f "$CR" ]; then
  stat -f 'path=%N mtime=%Sm size=%z' -t '%Y-%m-%d %H:%M:%S' "$CR"
  shasum -a 256 "$CR" | awk '{print "sha16=" substr($1,1,16)}'
fi

echo "===== CIRQUE / FACE RECEIPTS / AGNG2 TOP ====="
ls -lt "$HOME/Desktop/AGNG2" 2>/dev/null | head -15
echo "--- cirque name search ---"
ls -d "$HOME/Desktop/AGNG2"/agng-cirque-mistral-20261106 "$HOME/Desktop/AGNG2"/*cirque* 2>/dev/null || echo "no cirque dir at AGNG2 top"
echo "--- face receipts (newest 8) ---"
ls -lt "$GB/receipts"/*FACE* "$GB/receipts"/*face* "$GB/receipts"/AGNG2_ICLOUD_HANDOFF* 2>/dev/null | head -8
echo "--- receipts_any newest 8 recursive ---"
find "$GB/receipts" -type f -print0 2>/dev/null | xargs -0 stat -f '%m %Sm %N' -t '%Y-%m-%d %H:%M:%S' 2>/dev/null | sort -nr | head -8
echo "===== DONE2 ====="
date '+%Y-%m-%dT%H:%M:%S%z %Z'

echo "===== DONE ====="
date '+%Y-%m-%dT%H:%M:%S%z %Z'

echo "===== NIGHTS1001 ====="
ps -p 57461 -o pid,ppid,pcpu,etime,lstart,command 2>/dev/null || echo "pid 57461 not running"
pgrep -lf 'post_night|nights1001|Nights1001|1001' 2>/dev/null | head -20
echo "--- nights dirs ---"
ls -d "$HOME/Desktop/"*Nights* "$HOME/Desktop/"*nights* "$HOME/Desktop/AGNG2/"*Nights* "$HOME/Desktop/AGNG2/"*nights* "$HOME/Desktop/Aphorism Reel/"*Nights* 2>/dev/null
find "$HOME/Desktop" -maxdepth 3 -iname '*nights1001*' -o -iname '*Nights1001*' 2>/dev/null | head -20
# common locations from prior looks
for d in   "$HOME/Desktop/Nights1001"   "$HOME/Desktop/AGNG2/Nights1001"   "$HOME/Desktop/1001 Nights Before Christmas"   "$HOME/Desktop/AGNG2/1001 Nights Before Christmas"
do
  if [ -d "$d" ]; then
    echo "DIR $d"
    ls -lt "$d" 2>/dev/null | head -12
    if [ -f "$d/STATE.json" ]; then
      echo "--- STATE.json ---"
      statf "$d/STATE.json"
      python3 -c "import json; from pathlib import Path; p=Path('$d/STATE.json'); print(p.read_text()[:2000])" 2>/dev/null
    fi
    if [ -d "$d/nights/0005" ]; then
      echo "--- nights/0005 ---"
      ls -lt "$d/nights/0005" 2>/dev/null | head -8
    fi
    if [ -d "$d/nights/0006" ]; then
      echo "--- nights/0006 ---"
      ls -lt "$d/nights/0006" 2>/dev/null | head -15
    fi
  fi
done
# recent 20 min anywhere named n1001
find "$HOME/Desktop" -maxdepth 5 -name 'n1001*' -mmin -40 2>/dev/null | head -20
echo "===== DONE_NIGHTS ====="
date '+%Y-%m-%dT%H:%M:%S%z %Z'
