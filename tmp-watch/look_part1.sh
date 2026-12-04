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

echo "===== TIME ====="
date "+%Y-%m-%d %H:%M:%S %Z"

echo "===== RECEIPTS NEWEST (GbotAR0/receipts) ====="
ls -lt ~/Desktop/GbotAR0/receipts 2>/dev/null | head -20
echo "----- receipts files newest -----"
find ~/Desktop/GbotAR0/receipts -type f -print0 2>/dev/null | xargs -0 ls -lt 2>/dev/null | head -15

echo "===== CAPSULE ====="
CAP=~/Desktop/GbotAR0/state/ir/messages/IR.C0.20261012T152046Z.AGNG_PI_BIND.json
ls -l "$CAP" 2>/dev/null
statl "$CAP"

echo "===== IR MESSAGES NEWEST ====="
ls -lt ~/Desktop/GbotAR0/state/ir/messages 2>/dev/null | head -15

echo "===== INBOX LATEST ====="
INB=~/Desktop/GbotAR0/state/inbox/LATEST.json
statl "$INB"
python3 - <<'PY'
import json
from pathlib import Path
p=Path.home()/"Desktop/GbotAR0/state/inbox/LATEST.json"
try:
    d=json.loads(p.read_text())
    for k in d:
        if any(s in k.lower() for s in ("ready","fresh","measured","total","sha")):
            print(k, d[k])
    if "measured_at" not in d:
        print("top_keys", list(d.keys())[:30])
except Exception as e:
    print("inbox parse", e)
PY

echo "===== FROM_GROK_BOT / FROM_CURSOR / INBOX-OUTBOX ====="
for p in \
  ~/Desktop/GbotAR0/inbox-outbox/FROM_GROK_BOT.txt \
  ~/Desktop/GbotAR0/inbox-outbox/FROM_CURSOR.txt \
  ~/Desktop/openai-codex-execution-prompt-ag-ng-2/inbox-outbox/FROM_GROK_BOT.txt \
  ~/Desktop/openai-codex-execution-prompt-ag-ng-2/inbox-outbox/FROM_CURSOR.txt
 do
  echo "-- $p --"
  statl "$p"
done
for d in ~/Desktop/GbotAR0/inbox-outbox ~/Desktop/openai-codex-execution-prompt-ag-ng-2/inbox-outbox; do
  if [ -d "$d" ]; then
    echo "DIR $d"
    ls -lt "$d" | head -12
  fi
done
find ~/Desktop/GbotAR0 ~/Desktop/openai-codex-execution-prompt-ag-ng-2 -maxdepth 4 \( -name "FROM_GROK_BOT.txt" -o -name "FROM_CURSOR.txt" \) 2>/dev/null

echo "===== USER-BRIDGE (maxdepth 5) ====="
find ~/Desktop/GbotAR0 ~/Desktop/openai-codex-execution-prompt-ag-ng-2 -maxdepth 5 \( -iname "*user-bridge*" -o -iname "read_from_cursor*" -o -iname "read_cursor_ping*" -o -iname "ping_cursor*" \) 2>/dev/null
echo "(end user-bridge find)"

echo "===== WORKTREE ====="
WT=~/Desktop/openai-codex-execution-prompt-ag-ng-2
cd "$WT" 2>/dev/null && {
  git rev-parse --abbrev-ref HEAD
  git log -1 --format="%h %ci %s"
  git status -sb
  git status --porcelain | head -40
}

echo "===== DRIVER LOCK / PACED ====="
SESS=~/Desktop/grokbot_publish_20261109
echo "DRIVER.lock:"
if [ -e "$SESS/DRIVER.lock" ]; then
  ls -l "$SESS/DRIVER.lock"
  statl "$SESS/DRIVER.lock"
  echo "----- lock contents -----"
  cat "$SESS/DRIVER.lock"
else
  echo "ABSENT"
fi
echo "----- lock.sh status -----"
if [ -x "$SESS/lock.sh" ]; then
  (cd "$SESS" && ./lock.sh status)
else
  find "$SESS" -maxdepth 3 -name "lock.sh" 2>/dev/null
fi

echo "===== PACED PIDS ====="
ps -ax -o pid,ppid,lstart,etime,pcpu,command | grep -E "[p]aced|[p]ublish_slot|[a]gng-eng-video|[p]ost_ready_serial|[p]roduce_v6|[c]affeinate" | head -40
echo "----- named pids -----"
for pid in 34971 85800 85802 659 50530; do
  ps -p $pid -o pid,etime,pcpu,lstart,command 2>/dev/null || echo "gone $pid"
done
echo "----- agentastic-ish -----"
ps -ax -o pid,etime,pcpu,command | grep -iE "[a]gentastic|[g]botar0 " | head -20

echo "===== LEDGER ====="
LED="$HOME/Desktop/AGNG2/AGNG ENGAGEMENT/drafts/PUBLISH_LEDGER.20261119.jsonl"
statl "$LED"
wc -l "$LED"
echo "----- last 16 rows -----"
tail -n 16 "$LED"

echo "===== PACED LOGS NEWEST ====="
find "$SESS" -maxdepth 3 -type f \( -name "*.log" -o -name "*stdout*" -o -name "*paced*" \) -print0 2>/dev/null | xargs -0 ls -lt 2>/dev/null | head -25

echo "===== SESSION FILE COUNT ====="
find "$SESS" -type f 2>/dev/null | wc -l
