#!/bin/bash
set +e
echo '===== HOST ====='
date '+%Y-%m-%d %H:%M:%S %Z'
hostname
echo "ComputerName=$(scutil --get ComputerName 2>/dev/null)"
echo "LocalHostName=$(scutil --get LocalHostName 2>/dev/null)"
echo "HostName=$(scutil --get HostName 2>/dev/null || echo not set)"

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

echo '===== AGENTASTIC ====='
ps -p 659 -o pid=,pcpu=,etime=,lstart=,command= 2>/dev/null || echo 'pid 659 not running'
PRIMARY="$HOME/Library/Application Support/Agentastic.dev/instances/primary.json"
meta "$PRIMARY" primary.json
if [ -f "$PRIMARY" ]; then cat "$PRIMARY"; echo; fi

GB="$HOME/Desktop/GbotAR0"
WT="$HOME/Desktop/openai-codex-execution-prompt-ag-ng-2"
SINCE='2026-11-20 08:44:28'

echo '===== CAPSULE + CORE HOPS ====='
meta "$GB/state/ir/messages/IR.C0.20261012T152046Z.AGNG_PI_BIND.json" capsule
meta "$GB/inbox-outbox/FROM_GROK_BOT.txt" FROM_GROK_BOT
meta "$GB/inbox-outbox/FROM_CURSOR.txt" FROM_CURSOR

echo '===== USER-BRIDGE ====='
find "$GB" "$WT" -maxdepth 5 \( -iname '*read_from_cursor*' -o -iname '*read_cursor_ping*' -o -iname '*ping_cursor*' -o -iname '*user-bridge*' \) 2>/dev/null | head -50
echo '(end user-bridge find)'

echo '===== RECEIPTS NEWEST ====='
ls -lt "$GB/receipts" 2>/dev/null | head -8
echo '-- receipts newest 5 --'
find "$GB/receipts" -type f -print0 2>/dev/null | xargs -0 stat -f '%m %Sm %N' -t '%Y-%m-%d %H:%M:%S' 2>/dev/null | sort -nr | head -5
echo "-- receipts newer than $SINCE --"
find "$GB/receipts" -type f -newermt "$SINCE" 2>/dev/null
echo "-- GbotAR0 receipts/RECEIPT newer than $SINCE --"
find "$GB" -type f \( -path '*/receipts/*' -o -name '*RECEIPT*' \) -newermt "$SINCE" 2>/dev/null | head -40

echo '===== IR MESSAGES NEWEST ====='
IRDIR="$GB/state/ir/messages"
find "$IRDIR" -type f -print0 2>/dev/null | xargs -0 stat -f '%m %Sm %N' -t '%Y-%m-%d %H:%M:%S' 2>/dev/null | sort -nr | head -5
find "$IRDIR" -type f -newermt "$SINCE" 2>/dev/null

echo '===== INBOX-OUTBOX ====='
for d in "$GB/inbox-outbox" "$WT/inbox-outbox" "$GB/inbox" "$WT/.agentastic/inbox"; do
  if [ -d "$d" ]; then
    echo "-- $d --"
    ls -lt "$d" 2>/dev/null | head -8
    find "$d" -type f -newermt "$SINCE" 2>/dev/null
  fi
done

echo '===== STATE INBOX LATEST ====='
meta "$GB/state/inbox/LATEST.json" inbox_LATEST
python3 - <<'PY'
import json
p="/Users/edgardelacruz/Desktop/GbotAR0/state/inbox/LATEST.json"
d=json.load(open(p))
for k in ["measured_at","incoming_fresh_24h_total","owner_inject_ready_total","ready_total","sha16","file_sha16","semantic_digest16","observation_digest16"]:
    if k in d: print(k, d[k])
print("top_keys", list(d.keys())[:30])
PY

echo '===== WORKTREE ====='
if [ -d "$WT/.git" ]; then
  git -C "$WT" rev-parse --abbrev-ref HEAD
  git -C "$WT" log -3 --date=iso --pretty=format:'%h %ad %s'
  echo
  git -C "$WT" status -sb
  git -C "$WT" rev-parse HEAD
  git -C "$WT" rev-list --left-right --count origin/cursor/agng3z-c0-g0-reoffer-claim-plan-8765...HEAD 2>/dev/null
fi

echo '===== DAYCYCLE ====='
meta "$GB/daycycle/handoff/LATEST.md" handoff
meta "$GB/daycycle/archive/2026-11-19/CLOSE_RECEIPT.json" close_receipt_19
meta "$GB/daycycle/archive/2026-11-19/LATEST.md" archive19_latest
ls -ld "$GB/daycycle/archive/2026-11-19" 2>/dev/null
ls -ld "$GB/daycycle/archive/2026-11-20" 2>/dev/null
ls -lt "$GB/daycycle/archive/2026-11-19" 2>/dev/null | head -8
find "$GB/daycycle" -type f -newermt "$SINCE" 2>/dev/null

echo '===== ROUTER RECEIPTS ====='
RDIR="$GB/state/router/receipts"
if [ -d "$RDIR" ]; then
  echo "count $(find "$RDIR" -type f 2>/dev/null | wc -l) lsA $(ls -A "$RDIR" 2>/dev/null | wc -l)"
  find "$RDIR" -type f -newermt "$SINCE" 2>/dev/null | head -20
  find "$RDIR" -type f -print0 2>/dev/null | xargs -0 stat -f '%m %Sm %N' -t '%Y-%m-%d %H:%M:%S' 2>/dev/null | sort -nr | head -5
fi

echo '===== G0 MC0 WATCH ====='
meta "$WT/.agng/state/G0/mc0-watch/WATCH_LATEST.v1.json" WATCH_LATEST

echo "DONE_CORE $(date '+%Y-%m-%d %H:%M:%S %Z')"
