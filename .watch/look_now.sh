#!/bin/bash
set +e
sha16() { shasum -a 256 "$1" 2>/dev/null | awk '{print substr($1,1,16)}'; }
meta() {
  local p="$1" label="$2"
  if [ -e "$p" ]; then
    local sz mt sh
    sz=$(stat -f %z "$p" 2>/dev/null)
    mt=$(stat -f "%Sm" -t "%Y-%m-%d %H:%M:%S %Z" "$p" 2>/dev/null)
    sh=$(sha16 "$p")
    echo "META $label path=$p size=$sz mtime=$mt sha16=$sh"
  else
    echo "MISSING $label path=$p"
  fi
}

echo "===== TIME / HOST ====="
date "+%Y-%m-%d %H:%M:%S %Z"
hostname
scutil --get ComputerName
scutil --get LocalHostName
scutil --get HostName 2>/dev/null || echo "HostName: not set"

echo "===== AGENTASTIC PID / PRIMARY ====="
ps -p 659 -o pid,lstart,etime,pcpu,pmem,command= 2>/dev/null || echo "pid 659 not running"
PJSON="$HOME/Library/Application Support/Agentastic.dev/instances/primary.json"
meta "$PJSON" primary_json
if [ -f "$PJSON" ]; then cat "$PJSON"; echo; fi

echo "===== RECEIPTS NEWEST (GbotAR0/receipts) ====="
ls -lt "$HOME/Desktop/GbotAR0/receipts" 2>/dev/null | head -15
echo "-- CAPP0_MIRROR if present --"
ls -lt "$HOME/Desktop/GbotAR0/receipts/"*CAPP0* "$HOME/Desktop/GbotAR0/receipts/"*MIRROR* 2>/dev/null | head -10

echo "===== ROUTER RECEIPTS ====="
ls -lt "$HOME/Desktop/GbotAR0/state/router/receipts" 2>/dev/null | head -10

echo "===== CAPSULE ====="
for p in \
  "$HOME/Desktop/GbotAR0/state/ir/messages/IR.C0.20261012T152046Z.AGNG_PI_BIND.json" \
  "$HOME/Desktop/openai-codex-execution-prompt-ag-ng-2/state/ir/messages/IR.C0.20261012T152046Z.AGNG_PI_BIND.json"
 do
  meta "$p" capsule
 done

echo "===== IR MESSAGES NEWEST ====="
IR="$HOME/Desktop/GbotAR0/state/ir/messages"
if [ -d "$IR" ]; then ls -lt "$IR" | head -8; else echo "no ir messages at $IR"; fi
WTIR="$HOME/Desktop/openai-codex-execution-prompt-ag-ng-2/state/ir/messages"
if [ -d "$WTIR" ]; then echo "-- worktree ir --"; ls -lt "$WTIR" | head -8; fi

echo "===== INBOX-OUTBOX / BRIDGE ====="
for base in "$HOME/Desktop/GbotAR0" "$HOME/Desktop/openai-codex-execution-prompt-ag-ng-2"; do
  echo "-- search $base maxdepth 5 --"
  find "$base" -maxdepth 5 \( -iname '*FROM_GROK_BOT*' -o -iname '*FROM_CURSOR*' -o -iname '*read_from_cursor*' -o -iname '*read_cursor_ping*' -o -iname '*ping_cursor*' -o -iname '*user-bridge*' \) 2>/dev/null
done
for p in \
  "$HOME/Desktop/GbotAR0/inbox-outbox/FROM_GROK_BOT.txt" \
  "$HOME/Desktop/GbotAR0/inbox-outbox/FROM_CURSOR.txt" \
  "$HOME/Desktop/openai-codex-execution-prompt-ag-ng-2/inbox-outbox/FROM_GROK_BOT.txt" \
  "$HOME/Desktop/openai-codex-execution-prompt-ag-ng-2/inbox-outbox/FROM_CURSOR.txt"
 do
  meta "$p" io
 done
for d in "$HOME/Desktop/GbotAR0/inbox-outbox" "$HOME/Desktop/openai-codex-execution-prompt-ag-ng-2/inbox-outbox"; do
  if [ -d "$d" ]; then echo "DIR $d"; ls -lt "$d" | head -10; fi
done

echo "===== WORKTREE GIT ====="
WT="$HOME/Desktop/openai-codex-execution-prompt-ag-ng-2"
if [ -d "$WT/.git" ]; then
  git -C "$WT" rev-parse --abbrev-ref HEAD
  git -C "$WT" log -5 --date=format:"%Y-%m-%d %H:%M:%S" --pretty=format:"%h %ad %s"
  echo
  git -C "$WT" status -sb
  git -C "$WT" rev-list --left-right --count origin/cursor/agng3z-c0-g0-reoffer-claim-plan-8765...HEAD 2>/dev/null || true
fi

echo "===== STATE INBOX LATEST ====="
meta "$HOME/Desktop/GbotAR0/state/inbox/LATEST.json" inbox_latest

echo "===== DAYCYCLE ====="
meta "$HOME/Desktop/GbotAR0/daycycle/handoff/LATEST.md" handoff
meta "$HOME/Desktop/GbotAR0/daycycle/archive/2026-11-17/CLOSE_RECEIPT.json" close_receipt
meta "$HOME/Desktop/GbotAR0/daycycle/archive/2026-11-18/CLOSE_RECEIPT.json" close_receipt_1118
ls -lt "$HOME/Desktop/GbotAR0/daycycle/archive" 2>/dev/null | head -8

echo "===== G0 MC0 WATCH ====="
find "$HOME/Desktop/openai-codex-execution-prompt-ag-ng-2" "$HOME/Desktop/GbotAR0" -maxdepth 6 -name "WATCH_LATEST.v1.json" 2>/dev/null | while read -r p; do meta "$p" watch_latest; done

echo "===== SPARK / MAINTENANCE ====="
for p in \
  "$HOME/Desktop/Aphorism Reel/work/SPARK.POSTER.PAUSE.json" \
  "$HOME/Desktop/Aphorism Reel/work/RUNNER.MAINTENANCE.json" \
  "$HOME/Desktop/Aphorism Reel/work/PRIVACY.ACTIVATION.json" \
  "$HOME/Desktop/Aphorism Reel/work/OWNER_ORDER.20261110T1642.json" \
  "$HOME/Desktop/Aphorism Reel/work/PRIVACY.REVIEW.json" \
  "$HOME/Desktop/Aphorism Reel/work/PRIVACY.QUARANTINE.json"
 do
  meta "$p" spark
 done

echo "===== PRODUCE V6 ====="
ps -p 34971 -o pid,lstart,etime,pcpu,command= 2>/dev/null || echo "pid 34971 not running"
ps -p 85800,85802 -o pid,lstart,etime,pcpu,command= 2>/dev/null || echo "serial pids missing"
find "$HOME/Desktop" -maxdepth 6 -name "PRODUCTION.STATUS.v6.json" 2>/dev/null | while read -r p; do
  meta "$p" produce_status
  echo "--- content ---"
  cat "$p"
  echo
done

echo "===== LEDGER / LOCK / PACED ====="
LED="$HOME/Desktop/AGNG2/AGNG ENGAGEMENT/drafts/PUBLISH_LEDGER.20261118.jsonl"
meta "$LED" ledger
if [ -f "$LED" ]; then
  echo "ledger_lines=$(wc -l < "$LED" | tr -d ' ')"
  echo "----- last 16 ledger lines -----"
  tail -n 16 "$LED"
fi
LOCK="$HOME/Desktop/grokbot_publish_20261109/DRIVER.lock"
if [ -e "$LOCK" ]; then
  echo "LOCK present"
  meta "$LOCK" driver_lock
  cat "$LOCK" 2>/dev/null; echo
else
  echo "LOCK absent"
fi
if [ -x "$HOME/Desktop/grokbot_publish_20261109/lock.sh" ]; then
  echo "lock.sh status:"
  (cd "$HOME/Desktop/grokbot_publish_20261109" && ./lock.sh status 2>/dev/null || true)
fi
echo "-- paced / chrome helper pids --"
ps auxww | grep -E 'agng_vid_paced|agng-eng-video|paced_run' | grep -v grep | head -20
echo "-- paced logs --"
# discover log paths
find "$HOME/Desktop/grokbot_publish_20261109" "$HOME/Desktop/AGNG2" "$HOME/Library/Logs" -maxdepth 4 -name 'agng_vid_paced_run*' 2>/dev/null
for p in \
  "$HOME/Desktop/grokbot_publish_20261109/agng_vid_paced_run.log" \
  "$HOME/Desktop/grokbot_publish_20261109/agng_vid_paced_run.stdout.log" \
  "$HOME/Desktop/AGNG2/agng_vid_paced_run.log" \
  "$HOME/Desktop/AGNG2/logs/agng_vid_paced_run.log"
 do
  meta "$p" paced_log
 done

echo "===== SERIAL LOGS ====="
ls -lt "$HOME/Desktop/Aphorism Reel/work/"*.log 2>/dev/null | head -8
# tail newest serial-like logs
for p in "$HOME/Desktop/Aphorism Reel/work/"*.log; do
  [ -f "$p" ] || continue
  case "$p" in
    *serial*|*POST*|*post*|*runner*|*WAIT*) 
      meta "$p" serial_log
      echo "--- tail $p ---"
      tail -n 10 "$p"
      ;;
  esac
done

echo "===== LOOK DONE ====="
date "+%Y-%m-%d %H:%M:%S %Z"
