#!/usr/bin/env python3
import os, hashlib, json, subprocess
from datetime import datetime
from pathlib import Path

home = Path.home()

def sh(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return (r.stdout or "").rstrip(), (r.stderr or "").rstrip(), r.returncode

def sha16(p):
    p = Path(p)
    try:
        h = hashlib.sha256(p.read_bytes()).hexdigest()[:16]
        st = p.stat()
        return h, st.st_size, datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M:%S")
    except Exception as e:
        return None, None, str(e)

print("=== DATE ===")
out,_,_ = sh("date '+%Y-%m-%d %H:%M:%S %Z'")
print(out)

print("\n=== DRIVER.lock ===")
lock = home / "Desktop/grokbot_publish_20261109/DRIVER.lock"
if lock.exists():
    h,s,t = sha16(lock)
    print(f"present mtime={t} size={s} sha16={h}")
    print(lock.read_text()[:800])
    # parse pid if present
    txt = lock.read_text()
    print("---ps lock owner---")
    out,_,_ = sh("pgrep -lf 'agng_vid_paced|paced_run|agng-eng-video' | head -20; ps -p 66726 -o pid,ppid,pcpu,etime,lstart,command= 2>/dev/null || echo 'pid 66726 not found'")
    print(out)
else:
    print("absent")
    out,_,_ = sh("pgrep -lf 'agng_vid_paced|paced_run|agng-eng-video' | head -20 || true")
    print("pgrep:", out or "(none)")

print("\n=== LEDGER tail ===")
ledger = home / "Desktop/AGNG2/AGNG ENGAGEMENT/drafts/PUBLISH_LEDGER.20261117.jsonl"
h,s,t = sha16(ledger)
print(f"mtime={t} size={s} sha16={h}")
if ledger.exists():
    lines = ledger.read_text(errors="replace").splitlines()
    print("lines", len(lines))
    for line in lines[-8:]:
        print(line[:500])

print("\n=== paced log tail ===")
log = home / "Desktop/grokbot_publish_20261109/agng_vid_paced_run.log"
h,s,t = sha16(log)
print(f"mtime={t} size={s} sha16={h}")
if log.exists():
    out,_,_ = sh("tail -n 80 " + str(log))
    print(out[-8000:])

print("\n=== session newest shots ===")
sess = home / "Desktop/grokbot_publish_20261109"
if sess.exists():
    out,_,_ = sh("ls -lt " + str(sess) + " | head -25; echo COUNT; ls -1 " + str(sess) + " | wc -l")
    print(out)

print("\n=== produce status known paths ===")
cands = [
    home / "Desktop/AGNG2/PRODUCTION.STATUS.v6.json",
    home / "Desktop/GbotAR0/PRODUCTION.STATUS.v6.json",
    home / "Desktop/openai-codex-execution-prompt-ag-ng-2/PRODUCTION.STATUS.v6.json",
]
# also common work folders
for p in home.glob("Desktop/**/PRODUCTION.STATUS.v6.json"):
    cands.append(p)
seen=set()
for p in cands:
    sp=str(p)
    if sp in seen or not p.exists():
        continue
    seen.add(sp)
    h,s,t = sha16(p)
    print(f"{t} sha16={h} size={s} {p}")
    print(p.read_text()[:600])

print("\n=== produce pid ===")
out,_,_ = sh("ps -p 34971 -o pid,pcpu,etime,lstart,command= 2>/dev/null || echo 'pid 34971 not found'; pgrep -lf produce_v6 | head")
print(out)

print("\n=== inbox LATEST ===")
for p in [
    home/"Desktop/GbotAR0/state/inbox/LATEST.json",
    home/"Desktop/GbotAR0/inbox/LATEST.json",
    home/"Desktop/GbotAR0/state/inbox/measure/LATEST.json",
    home/"Desktop/openai-codex-execution-prompt-ag-ng-2/state/inbox/LATEST.json",
]:
    h,s,t = sha16(p)
    print(f"{p} mtime={t} size={s} sha16={h}")

print("\n=== daycycle handoff ===")
for p in [
    home/"Desktop/GbotAR0/daycycle/handoff/LATEST.md",
    home/"Desktop/GbotAR0/daycycle/archive/2026-11-16/HANDOFF.md",
]:
    h,s,t = sha16(p)
    print(f"{p} mtime={t} size={s} sha16={h}")

print("\n=== router receipts newest ===")
for d in [
    home/"Desktop/GbotAR0/state/router/receipts",
    home/"Desktop/openai-codex-execution-prompt-ag-ng-2/state/router/receipts",
]:
    if d.exists():
        out,_,_ = sh("ls -lt " + str(d) + " | head -12")
        print("--", d)
        print(out)

print("\n=== G0 WATCH known ===")
for p in [
    home/"Desktop/openai-codex-execution-prompt-ag-ng-2/.agng/state/G0/mc0-watch/WATCH_LATEST.v1.json",
    home/"Desktop/GbotAR0/.agng/state/G0/mc0-watch/WATCH_LATEST.v1.json",
]:
    h,s,t = sha16(p)
    print(f"{p} mtime={t} size={s} sha16={h}")
    if p.exists():
        print(p.read_text()[:800])

print("\n=== DONE FOLLOWUP ===")
print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
