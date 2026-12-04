#!/usr/bin/env python3
import os, hashlib, subprocess, time
from pathlib import Path
from datetime import datetime

home = Path.home()
now = datetime.now().astimezone()
print("===NOW===", now.isoformat(), now.strftime("%Y-%m-%d %H:%M:%S %Z"))

def sh16(p):
    b = Path(p).read_bytes()
    return hashlib.sha256(b).hexdigest()[:16], len(b)

def run(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return r.stdout.strip(), r.stderr.strip(), r.returncode

print("===PID45035===")
out, err, rc = run("ps -p 45035 -o pid=,etime=,lstart=,pcpu=,ppid=,command=")
print("rc", rc)
print(out)
if not out:
    print("GONE")
# also pgrep paced
out, _, _ = run("ps aux | grep -E 'agng_vid_paced_run|DRIVER.lock|45035' | grep -v grep")
print("GREP")
print(out[:3000])

lock = home / "Desktop/grokbot_publish_20261109/DRIVER.lock"
print("===LOCK===", "PRESENT" if lock.exists() else "absent")
if lock.exists():
    st = lock.stat()
    print("mtime", datetime.fromtimestamp(st.st_mtime).astimezone().isoformat())
    print(lock.read_text())

ledger = home / "Desktop/AGNG2/AGNG ENGAGEMENT/drafts/PUBLISH_LEDGER.20261116.jsonl"
h, n = sh16(ledger)
st = ledger.stat()
lines = ledger.read_text().splitlines()
print("===LEDGER===", datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(), "sha16", h, "size", n, "lines", len(lines))
print("--- last 8 lines ---")
for line in lines[-8:]:
    print(line)

# produce heartbeat
prod = home / "Desktop/AGNG2/AGNG ENGAGEMENT/video/PRODUCTION.STATUS.v6.json"
h, n = sh16(prod)
st = prod.stat()
print("===PRODUCE===", datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(), "sha16", h, "size", n)
print(prod.read_text())

# serial log tail
slog = home / "Desktop/Aphorism Reel/work/POST_READY.serial.log"
if slog.exists():
    st = slog.stat()
    print("===SERIAL_LOG===", datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(), "size", st.st_size)
    out, _, _ = run("tail -n 25 " + repr(str(slog)))
    print(out[-4000:])

# work dir newest
work = home / "Desktop/Aphorism Reel/work"
files = sorted((p for p in work.iterdir() if p.is_file()), key=lambda p: p.stat().st_mtime, reverse=True)
print("===WORK_NEWEST===")
for p in files[:12]:
    st = p.stat()
    print(datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(), p.name, st.st_size)

# paced run artifacts / summaries
print("===PACED_ARTIFACTS===")
roots = [
    home / "Desktop/AGNG2/AGNG ENGAGEMENT",
    home / "Desktop/grokbot_publish_20261109",
    home / "Desktop/Aphorism Reel",
]
# recent files after 19:20
cutoff = datetime(2026, 11, 16, 19, 20).timestamp()
hits = []
search_dirs = [
    home / "Desktop/AGNG2/AGNG ENGAGEMENT",
    home / "Desktop/grokbot_publish_20261109",
]
for base in search_dirs:
    if not base.exists():
        continue
    for p in base.rglob("*"):
        if not p.is_file():
            continue
        try:
            st = p.stat()
        except Exception:
            continue
        if st.st_mtime < cutoff:
            continue
        name = p.name.lower()
        if any(s in name for s in ["summary", "paced", "run_summary", "lock", "ledger"]):
            hits.append((st.st_mtime, p, st.st_size))
hits.sort(reverse=True)
for mt, p, n in hits[:20]:
    h16 = sh16(p)[0] if n < 2_000_000 else "skip"
    print(datetime.fromtimestamp(mt).astimezone().isoformat(), "sha16", h16, "size", n, p)

# WATCH mtime note
watch = home / "Desktop/openai-codex-execution-prompt-ag-ng-2/.agng/state/G0/mc0-watch/WATCH_LATEST.v1.json"
if watch.exists():
    h, n = sh16(watch)
    st = watch.stat()
    print("===WATCH===", datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(), "sha16", h, "size", n)

print("DONE")
