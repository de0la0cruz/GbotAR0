#!/usr/bin/env python3
import os, hashlib, json, subprocess, glob
from pathlib import Path
from datetime import datetime

home = Path.home()
now = datetime.now().astimezone()
print("===NOW===")
print(now.isoformat())
print(now.strftime("%Y-%m-%d %H:%M:%S %Z"))

def sh16(p):
    b = Path(p).read_bytes()
    return hashlib.sha256(b).hexdigest()[:16], len(b)

def run(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return r.stdout.strip(), r.stderr.strip(), r.returncode

print("===HOSTNAME===")
print(run("hostname")[0])
print(run("date '+%H:%M:%S %Z'")[0])
print("LocalHostName", run("scutil --get LocalHostName")[0])
print("ComputerName", run("scutil --get ComputerName")[0])

print("===AGENTASTIC_PID===")
out, err, rc = run("ps -p 659 -o pid=,etime=,lstart=,pcpu=,command=")
print("ps659 rc", rc)
print(out)
out2, _, _ = run("ps aux | grep -i agentastic | grep -v grep")
print("grep_agentastic")
print(out2[:2500])

for p in [
    home / "Library/Application Support/Agentastic/instances/primary.json",
    home / "Library/Application Support/Agentastic.dev/instances/primary.json",
]:
    if p.exists():
        h, n = sh16(p)
        st = p.stat()
        print("PRIMARY", str(p))
        print("mtime", datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(), "sha16", h, "size", n)
        try:
            print("PRIMARY_BODY", p.read_text()[:800])
        except Exception as e:
            print("PRIMARY_BODY_ERR", e)

for d in [
    home / "Library/Application Support/Agentastic",
    home / "Library/Application Support/Agentastic.dev",
]:
    if not d.exists():
        continue
    print("AS_DIR", d)
    for f in ["settings.json", "scheduler.sqlite"]:
        fp = d / f
        if fp.exists():
            st = fp.stat()
            print(" ", f, datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(), "size", st.st_size)

print("===CAPSULE===")
cap = home / "Desktop/GbotAR0/state/ir/messages/IR.C0.20261012T152046Z.AGNG_PI_BIND.json"
if cap.exists():
    h, n = sh16(cap)
    st = cap.stat()
    print("path", cap)
    print("mtime", datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(), "sha16", h, "size", n)
else:
    print("MISSING")

print("===FROM_GROK_CURSOR===")
for name in ["FROM_GROK_BOT.txt", "FROM_CURSOR.txt"]:
    p = home / "Desktop/GbotAR0/inbox-outbox" / name
    if p.exists():
        h, n = sh16(p)
        st = p.stat()
        print(name, "mtime", datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(), "sha16", h, "size", n)
    else:
        print(name, "MISSING")

print("===INBOX_OUTBOX_NEWEST===")
io = home / "Desktop/GbotAR0/inbox-outbox"
if io.exists():
    files = sorted((p for p in io.iterdir() if p.is_file()), key=lambda p: p.stat().st_mtime, reverse=True)
    for p in files[:12]:
        st = p.stat()
        print(datetime.fromtimestamp(st.st_mtime).astimezone().strftime("%Y-%m-%d %H:%M"), p.name, st.st_size)

print("===LATEST_JSON===")
cands = []
root = home / "Desktop/GbotAR0"
for p in root.rglob("LATEST.json"):
    try:
        st = p.stat()
        cands.append((st.st_mtime, p, st.st_size))
    except Exception:
        pass
cands.sort(reverse=True)
for mt, p, n in cands[:20]:
    h, n2 = sh16(p)
    print(datetime.fromtimestamp(mt).astimezone().isoformat(), "sha16", h, "size", n2, p)

print("===USER_BRIDGE===")
found = []
for rootp in [home / "Desktop/GbotAR0", home / "Desktop/openai-codex-execution-prompt-ag-ng-2"]:
    if not rootp.exists():
        continue
    for dirpath, dirnames, filenames in os.walk(rootp):
        rel = Path(dirpath).relative_to(rootp)
        if len(rel.parts) > 4:
            dirnames[:] = []
            continue
        for fn in list(filenames) + list(dirnames):
            low = fn.lower()
            if any(s in low for s in ["read_from_cursor", "read_cursor_ping", "ping_cursor", "user-bridge", "user_bridge"]):
                found.append(str(Path(dirpath)/fn))
print("found", found[:40] if found else "NONE")

print("===WORKTREE===")
wt = home / "Desktop/openai-codex-execution-prompt-ag-ng-2"
os.chdir(wt)
print("branch", run("git rev-parse --abbrev-ref HEAD")[0])
print("head", run("git log -1 --format='%h %ci %s'")[0])
print("status")
print(run("git status -sb")[0])
print("ahead/behind")
print(run("git rev-list --left-right --count origin/$(git rev-parse --abbrev-ref HEAD)...HEAD")[0])
print("RECENT")
print(run("git log -8 --oneline")[0])

print("===G0_MC0_WATCH===")
# typical path from prior digest
cands = []
for base in [home / "Desktop/GbotAR0", home / "Desktop/openai-codex-execution-prompt-ag-ng-2"]:
    for p in base.rglob("WATCH_LATEST.v1.json"):
        try:
            st = p.stat()
            cands.append((st.st_mtime, p, st.st_size))
        except Exception:
            pass
cands.sort(reverse=True)
for mt, p, n in cands[:6]:
    h, n2 = sh16(p)
    print("WATCH", datetime.fromtimestamp(mt).astimezone().isoformat(), "sha16", h, "size", n2, p)
    try:
        print(p.read_text()[:1500])
    except Exception as e:
        print("readerr", e)

print("===PRODUCE===")
# PRODUCTION.STATUS.v6.json
cands = []
for base in [home / "Desktop", home / "Desktop/GbotAR0", home / "Desktop/Aphorism Reel"]:
    if not base.exists():
        continue
    for p in base.rglob("PRODUCTION.STATUS.v6.json"):
        try:
            st = p.stat()
            cands.append((st.st_mtime, p, st.st_size))
        except Exception:
            pass
cands.sort(reverse=True)
for mt, p, n in cands[:4]:
    h, n2 = sh16(p)
    print("PRODUCE", datetime.fromtimestamp(mt).astimezone().isoformat(), "sha16", h, "size", n2, p)
    try:
        print(p.read_text()[:1200])
    except Exception as e:
        print("readerr", e)

out, _, _ = run("ps aux | grep -E 'produce_v6|agng_vid_paced_run|serial' | grep -v grep")
print("PRODUCE_PIDS")
print(out[:3000])

print("===LEDGER_AND_PACED===")
# typical ledger from prior
paths = list((home / "Desktop").rglob("*VID*LEDGER*")) + list((home / "Desktop").rglob("*paced*ledger*"))
# also known publish dirs
for pat in [
    str(home / "Desktop/grokbot_publish_*/AGNG*LEDGER*"),
    str(home / "Desktop/grokbot_publish_*/*ledger*"),
    str(home / "Desktop/**/agng*ledger*.jsonl"),
    str(home / "Desktop/**/AGNG.VIDEO.LEDGER*"),
    str(home / "Desktop/**/POST.LEDGER*"),
]:
    pass
# search more specifically
ledgers = []
for base in [home / "Desktop/grokbot_publish_20261109", home / "Desktop/Aphorism Reel", home / "Desktop/AGNG2", home / "Desktop/GbotAR0"]:
    if not base.exists():
        continue
    for p in base.rglob("*"):
        if not p.is_file():
            continue
        n = p.name.lower()
        if "ledger" in n and p.suffix in {".jsonl", ".tsv", ".csv", ".json", ".md"}:
            try:
                st = p.stat()
                if st.st_mtime >= datetime(2026, 11, 9).timestamp():
                    ledgers.append((st.st_mtime, p, st.st_size))
            except Exception:
                pass
ledgers.sort(reverse=True)
for mt, p, n in ledgers[:12]:
    h, n2 = sh16(p)
    print("LEDGER", datetime.fromtimestamp(mt).astimezone().isoformat(), "sha16", h, "size", n2, "lines?", sum(1 for _ in open(p, "rb")) if n2 < 2_000_000 else "big", p)

print("===DRIVER_LOCK===")
for p in [
    home / "Desktop/grokbot_publish_20261109/DRIVER.lock",
    home / "Desktop/Aphorism Reel/work/DRIVER.lock",
]:
    print(p, "PRESENT" if p.exists() else "absent")
    if p.exists():
        print(p.read_text()[:400])

print("===SERIAL_MAINTENANCE===")
work = home / "Desktop/Aphorism Reel/work"
if work.exists():
    for name in [
        "RUNNER.MAINTENANCE.json",
        "PRIVACY.ACTIVATION.json",
        "PRIVACY.REVIEW.json",
        "PRIVACY.QUARANTINE.json",
        "OWNER_CLEARANCE.json",
        "OWNER_ORDER.20261110T1642.json",
    ]:
        p = work / name
        if p.exists():
            h, n = sh16(p)
            st = p.stat()
            print(name, datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(), "sha16", h, "size", n)
        else:
            print(name, "ABSENT")
    # newest work files
    files = sorted((p for p in work.iterdir() if p.is_file()), key=lambda p: p.stat().st_mtime, reverse=True)
    print("WORK_NEWEST")
    for p in files[:15]:
        st = p.stat()
        print(datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(), p.name, st.st_size)

print("===SERIAL_PID===")
# pid 85800 historically
out, _, rc = run("ps -p 85800 -o pid=,etime=,lstart=,pcpu=,command=")
print("ps85800 rc", rc)
print(out)
out, _, _ = run("ps aux | grep -i -E 'serial|aphorism|poster' | grep -v grep")
print("grep_serial")
print(out[:2500])

print("===DAYCYCLE===")
dc = home / "Desktop/GbotAR0/daycycle"
if dc.exists():
    handoff = dc / "handoff/LATEST.md"
    if handoff.exists():
        h, n = sh16(handoff)
        st = handoff.stat()
        print("HANDOFF", datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(), "sha16", h, "size", n)
    arch = dc / "archive"
    if arch.exists():
        dirs = sorted([p for p in arch.iterdir() if p.is_dir()], key=lambda p: p.name, reverse=True)
        print("ARCHIVE_DIRS", [p.name for p in dirs[:8]])

print("===MEASURE_INBOX===")
for p in [
    home / "Desktop/GbotAR0/state/inbox/LATEST.json",
    home / "Desktop/GbotAR0/measure/LATEST.json",
    home / "Desktop/GbotAR0/state/measure/LATEST.json",
]:
    if p.exists():
        h, n = sh16(p)
        st = p.stat()
        print(p, datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(), "sha16", h, "size", n)

print("DONE")
