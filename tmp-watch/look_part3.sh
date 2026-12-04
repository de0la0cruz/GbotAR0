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
echo "===== TIME3 ====="
date "+%Y-%m-%d %H:%M:%S %Z"
hostname
scutil --get ComputerName; scutil --get LocalHostName; scutil --get HostName || true
SESS="$HOME/Desktop/grokbot_publish_20261109"
echo "===== LOCK ====="
if [ -e "$SESS/DRIVER.lock" ]; then echo PRESENT; statl "$SESS/DRIVER.lock"; cat "$SESS/DRIVER.lock"; else echo ABSENT; fi
if [ -x "$SESS/lock.sh" ]; then echo "----- lock.sh -----"; (cd "$SESS" && ./lock.sh status); fi
ps -p 53665 -o pid,etime,pcpu,lstart,command 2>/dev/null || echo "gone 53665"
LED="$HOME/Desktop/AGNG2/AGNG ENGAGEMENT/drafts/PUBLISH_LEDGER.20261119.jsonl"
echo "===== LEDGER ====="
statl "$LED"
wc -l "$LED"
python3 - <<'PY'
import json
from pathlib import Path
p=Path.home()/"Desktop/AGNG2/AGNG ENGAGEMENT/drafts/PUBLISH_LEDGER.20261119.jsonl"
for i,line in enumerate(p.read_text().splitlines(),1):
    if not line.strip():
        continue
    d=json.loads(line)
    t=d.get("time") or ""
    if t >= "2026-11-19 12:11:15":
        print(json.dumps({"line":i,"video_id":d.get("video_id"),"post_id":d.get("post_id"),"platform":d.get("platform"),"time":d.get("time"),"status":d.get("status"),"url_or_error":d.get("url_or_error"),"submit_clicked":d.get("submit_clicked"),"evidence":(d.get("evidence") or "")[:180]}, default=str))
PY
echo "===== LOG SINCE 12:28 ====="
LOG="$SESS/agng_vid_paced_run.log"
STOUT="$SESS/agng_vid_paced_run.stdout.log"
echo LOG; statl "$LOG"
echo STDOUT; statl "$STOUT"
# print lines from 12:31 onward plus a bit of context from 12:28 PLAN
python3 - <<'PY'
from pathlib import Path
p=Path.home()/"Desktop/grokbot_publish_20261109/agng_vid_paced_run.log"
lines=p.read_text(errors="replace").splitlines()
# from last PLAN/LOCK_ACQUIRE of this slot
idx=0
for i,ln in enumerate(lines):
    if "12:28:13 ET LOCK_ACQUIRE" in ln or "12:28:13 ET PLAN" in ln or "12:28:13 ET REPLAN" in ln:
        idx=i
print(f"from_line {idx} of {len(lines)}")
for ln in lines[idx:]:
    print(ln[:400])
PY
echo "===== SERIAL LAST ====="
tail -n 4 "$HOME/Desktop/Aphorism Reel/work/POST_READY.serial.log"
echo "===== SESSION COUNT ====="
find "$SESS" -type f 2>/dev/null | wc -l
# cirque re-glob
echo "===== CIRQUE ====="
ls -ld "$HOME/Desktop/AGNG2/"*cirque* "$HOME/Desktop/AGNG2/"*Cirque* 2>&1 | head
echo "===== TIME3 END ====="
date "+%Y-%m-%d %H:%M:%S %Z"
