#!/usr/bin/env python3
import hashlib, time, json
from pathlib import Path
from datetime import datetime
import subprocess

HOME = Path.home()
LOCK = HOME / "Desktop/grokbot_publish_20261109/DRIVER.lock"
LOG = HOME / "Desktop/grokbot_publish_20261109/agng_vid_paced_run.log"
LEDGER = HOME / "Desktop/AGNG2/AGNG ENGAGEMENT/drafts/PUBLISH_LEDGER.20261116.jsonl"
PROD = HOME / "Desktop/AGNG2/AGNG ENGAGEMENT/video/PRODUCTION.STATUS.v6.json"
AS = HOME / "Library/Application Support/Agentastic.dev"
WATCH = HOME / "Desktop/openai-codex-execution-prompt-ag-ng-2/.agng/state/G0/mc0-watch/WATCH_LATEST.v1.json"
WORK = HOME / "Desktop/Aphorism Reel/work"
MARKER = "2026-11-16 21:07:51 EST"  # lock epoch time; also search log LOCK_ACQUIRE around this

def sh16(p):
    b = Path(p).read_bytes()
    return hashlib.sha256(b).hexdigest()[:16], len(b)

def iso(p):
    return datetime.fromtimestamp(Path(p).stat().st_mtime).astimezone().isoformat()

def run(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return (r.stdout or "").rstrip(), (r.stderr or "").rstrip(), r.returncode

print("FOLLOW_START", datetime.now().astimezone().isoformat(), flush=True)
out, err, rc = run("date '+%Y-%m-%d %H:%M:%S %Z'; hostname; scutil --get LocalHostName")
print("HOST")
print(out)

deadline = time.time() + 300  # 5 min
released = False
while time.time() < deadline:
    lock_present = LOCK.exists()
    log_txt = LOG.read_text(errors="replace") if LOG.exists() else ""
    # find LOCK_ACQUIRE after 21:07
    acquired_idx = log_txt.rfind("LOCK_ACQUIRE")
    after = log_txt[acquired_idx:] if acquired_idx != -1 else log_txt[-8000:]
    if (not lock_present) and "LOCK_RELEASE" in after and "SUMMARY" in after:
        print("COMPLETE", datetime.now().astimezone().isoformat(), flush=True)
        released = True
        break
    time.sleep(10)

print("released", released, "lock_present", LOCK.exists(), "at", datetime.now().astimezone().isoformat(), flush=True)
if LOCK.exists():
    print("LOCK")
    print(LOCK.read_text())
    print("LOCK_META", iso(LOCK), "sha16", *sh16(LOCK))
else:
    print("LOCK_ABSENT")

print("===AGENASTIC_DEV===")
out, _, _ = run("ps -p 659 -o pid=,etime=,lstart=,pcpu=,command=")
print("ps659", out)
for p in [AS/"instances/primary.json", AS/"settings.json", AS/"scheduler.sqlite"]:
    if p.exists():
        h,n = sh16(p)
        print("AS", iso(p), "sha16", h, "size", n, p)
        if p.suffix == ".json":
            try:
                print(p.read_text()[:800])
            except Exception as e:
                print("readerr", e)
    else:
        print("AS_ABSENT", p)

print("===LEDGER===")
if LEDGER.exists():
    h,n = sh16(LEDGER)
    lines = LEDGER.read_text(errors="replace").splitlines()
    print("LEDGER", iso(LEDGER), "sha16", h, "size", n, "lines", len(lines))
    print("LEDGER_TAIL")
    for line in lines[-10:]:
        print(line)

print("===PACEDLOG===")
if LOG.exists():
    h,n = sh16(LOG)
    print("PACEDLOG", iso(LOG), "sha16", h, "size", n)
    txt = LOG.read_text(errors="replace").splitlines()
    print("PACEDLOG_TAIL")
    for line in txt[-40:]:
        print(line)

print("===PRODUCE===")
if PROD.exists():
    h,n = sh16(PROD)
    print("PRODUCE", iso(PROD), "sha16", h, "size", n)
    print(PROD.read_text())

print("===PIDS===")
out,_,_=run("ps aux | grep -E 'agng_vid_paced_run|produce_v6' | grep -v grep")
print(out if out else "none")
out,_,_=run("ps -p 34971,60850,85800 -o pid=,etime=,lstart=,pcpu=,command=")
print("ps_known")
print(out)

print("===WATCH===")
if WATCH.exists():
    h,n=sh16(WATCH)
    print("WATCH", iso(WATCH), "sha16", h, "size", n)
    print(WATCH.read_text())

print("===SERIAL===")
out,_,rc=run("ps -p 85800 -o pid=,etime=,lstart=,pcpu=,command=")
print("ps85800 rc", rc)
print(out)
maint = WORK/"RUNNER.MAINTENANCE.json"
if maint.exists():
    h,n=sh16(maint)
    print("MAINT", iso(maint), "sha16", h, "size", n)
slog = WORK/"POST_READY.serial.log"
if slog.exists():
    h,n=sh16(slog)
    print("SERIALLOG", iso(slog), "sha16", h, "size", n)
    lines=slog.read_text(errors="replace").splitlines()
    for line in lines[-4:]:
        print(line)

print("===WORK_NEWEST===")
if WORK.exists():
    files=sorted((p for p in WORK.iterdir() if p.is_file()), key=lambda p: p.stat().st_mtime, reverse=True)
    for p in files[:12]:
        print(iso(p), p.name, p.stat().st_size)

print("DONE", datetime.now().astimezone().isoformat(), flush=True)
