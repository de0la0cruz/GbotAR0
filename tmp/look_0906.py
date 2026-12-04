#!/usr/bin/env python3
import os, json, hashlib, re, subprocess
from datetime import datetime
from pathlib import Path
HOME = str(Path.home())
GBOT = os.path.join(HOME, "Desktop/GbotAR0")
WT = os.path.join(HOME, "Desktop/openai-codex-execution-prompt-ag-ng-2")
PUB = os.path.join(HOME, "Desktop/grokbot_publish_20261109")
RCP = os.path.join(GBOT, "receipts")

def sha16(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1<<16), b""):
            h.update(chunk)
    return h.hexdigest()[:16]

def st(path):
    if not os.path.exists(path):
        return {"path": path.replace(HOME, "~"), "missing": True}
    s = os.stat(path)
    return {
        "path": path.replace(HOME, "~"),
        "mtime": datetime.fromtimestamp(s.st_mtime).strftime("%Y-%m-%d %H:%M:%S"),
        "size": s.st_size,
        "sha16": sha16(path),
    }

def sh(cmd, cwd=None):
    r = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
    return r.returncode, (r.stdout or "").strip(), (r.stderr or "").strip()

print("LOOK_NOW", datetime.now().strftime("%Y-%m-%d %H:%M:%S %Z"))
_, out, err = sh("scutil --get ComputerName; scutil --get LocalHostName; (scutil --get HostName || echo 'HostName not set'); hostname; date '+%Y-%m-%d %H:%M:%S %Z'")
print("HOST")
print(out)
print("HOST_ERR", err)

print("=== AGENTASTIC ===")
_, out, _ = sh("ps -p 659 -o pid=,etime=,pcpu=,lstart=,command= 2>/dev/null || echo 'pid 659 not running'")
print("PID659", out)
primary = os.path.join(HOME, "Library/Application Support/Agentastic.dev/instances/primary.json")
print("PRIMARY", json.dumps(st(primary)))
if os.path.exists(primary):
    print("PRIMARY_BODY", open(primary).read()[:500])

support = os.path.join(HOME, "Library/Application Support/Agentastic.dev")
print("=== APP_SUPPORT_RECENT ===")
recent = []
if os.path.isdir(support):
    for root, dirs, files in os.walk(support):
        dirs[:] = [d for d in dirs if d not in (".git", "Cache", "GPUCache", "Code Cache", "logs", "CachedData")][:30]
        for fn in files:
            if fn.endswith((".json", ".sqlite", ".db", ".plist", ".jsonl")) or fn.endswith("-wal"):
                p = os.path.join(root, fn)
                try:
                    recent.append((os.path.getmtime(p), p))
                except OSError:
                    pass
    recent.sort(reverse=True)
    for mt, p in recent[:12]:
        print(json.dumps(st(p)))

print("=== CORE_HOPS ===")
for label, p in [
    ("FROM_GROK", os.path.join(GBOT, "inbox-outbox/FROM_GROK_BOT.txt")),
    ("FROM_CURSOR", os.path.join(GBOT, "inbox-outbox/FROM_CURSOR.txt")),
    ("inbox_LATEST", os.path.join(GBOT, "state/inbox/LATEST.json")),
    ("measure_LATEST", os.path.join(GBOT, "state/measure/LATEST.json")),
    ("daycycle_handoff", os.path.join(GBOT, "daycycle/handoff/LATEST.md")),
    ("bridge_LAST", os.path.join(GBOT, "state/bridge/LAST.json")),
    ("bridge_log", os.path.join(GBOT, "state/bridge/bridge.log")),
    ("capsule", os.path.join(GBOT, "state/ir/messages/IR.C0.20261012T152046Z.AGNG_PI_BIND.json")),
]:
    print(label, json.dumps(st(p)))

print("=== USER_BRIDGE ===")
_, out, _ = sh("find '%s' '%s' -maxdepth 4 \\( -iname '*user-bridge*' -o -iname '*read_from_cursor*' -o -iname '*read_cursor_ping*' -o -iname '*ping_cursor*' \\) 2>/dev/null | head -40" % (GBOT, WT))
print(out or "(none)")

print("=== RECEIPTS_NEWEST ===")
if os.path.isdir(RCP):
    entries = []
    for root, dirs, files in os.walk(RCP):
        for fn in files:
            fp = os.path.join(root, fn)
            try:
                entries.append((os.path.getmtime(fp), fp))
            except OSError:
                pass
    entries.sort(reverse=True)
    for mt, fp in entries[:12]:
        print(datetime.fromtimestamp(mt).strftime("%Y-%m-%d %H:%M:%S"), os.path.getsize(fp), fp.replace(HOME, "~"))
else:
    print("RECEIPTS DIR MISSING")

print("=== GBOT_RECEIPTS_ANY_NEWEST ===")
entries = []
for root, dirs, files in os.walk(GBOT):
    base = os.path.basename(root).lower()
    if base in (".git", "node_modules", "cache", "logs"):
        dirs.clear()
        continue
    for fn in files:
        if "receipt" in fn.lower() or "RECEIPT" in fn or "CAPP0" in fn or fn.startswith("IR."):
            fp = os.path.join(root, fn)
            try:
                entries.append((os.path.getmtime(fp), fp))
            except OSError:
                pass
entries.sort(reverse=True)
for mt, fp in entries[:15]:
    print(datetime.fromtimestamp(mt).strftime("%Y-%m-%d %H:%M:%S"), os.path.getsize(fp), fp.replace(HOME, "~"))

print("=== IR_MESSAGES_NEWEST ===")
irm = os.path.join(GBOT, "state/ir/messages")
if os.path.isdir(irm):
    entries = []
    for fn in os.listdir(irm):
        fp = os.path.join(irm, fn)
        if os.path.isfile(fp):
            try:
                entries.append((os.path.getmtime(fp), fp))
            except OSError:
                pass
    entries.sort(reverse=True)
    for mt, fp in entries[:8]:
        print(datetime.fromtimestamp(mt).strftime("%Y-%m-%d %H:%M:%S"), os.path.getsize(fp), os.path.basename(fp), sha16(fp))

print("=== INBOX_OUTBOX_NEWEST ===")
io = os.path.join(GBOT, "inbox-outbox")
if os.path.isdir(io):
    entries = []
    for fn in os.listdir(io):
        fp = os.path.join(io, fn)
        if os.path.isfile(fp):
            try:
                entries.append((os.path.getmtime(fp), fp))
            except OSError:
                pass
    entries.sort(reverse=True)
    for mt, fp in entries[:10]:
        print(datetime.fromtimestamp(mt).strftime("%Y-%m-%d %H:%M:%S"), os.path.getsize(fp), os.path.basename(fp), sha16(fp))

print("=== ROUTER_RECEIPTS ===")
rr = os.path.join(GBOT, "state/router/receipts")
print("ROUTER_DIR", rr.replace(HOME, "~"), "exists" if os.path.isdir(rr) else "MISSING")
if os.path.isdir(rr):
    entries = []
    for root, dirs, files in os.walk(rr):
        for fn in files:
            fp = os.path.join(root, fn)
            try:
                entries.append((os.path.getmtime(fp), fp))
            except OSError:
                pass
    entries.sort(reverse=True)
    for mt, fp in entries[:10]:
        rec = st(fp)
        print(rec["mtime"], rec["size"], rec["path"].split("/")[-1], rec.get("sha16"))

print("=== WORKTREE ===")
_, br, _ = sh("git rev-parse --abbrev-ref HEAD", cwd=WT)
_, hd, _ = sh("git log -1 --format='%h %ci %s'", cwd=WT)
_, stt, _ = sh("git status -sb", cwd=WT)
_, log, _ = sh("git log -5 --format='%h %ci %s'", cwd=WT)
print("branch", br)
print("head", hd)
print("status")
print(stt[:2500])
print("log")
print(log)

print("=== MEASURE_FIELDS ===")
for label, p in [
    ("measure", os.path.join(GBOT, "state/measure/LATEST.json")),
    ("inbox", os.path.join(GBOT, "state/inbox/LATEST.json")),
]:
    if os.path.exists(p):
        d = json.load(open(p))
        print(label, "KEYS", list(d.keys())[:50])
        slim = {}
        for k in ["measured_at","sha16","file_sha16","semantic_digest16","observation_digest16","incoming_fresh_24h_total","owner_inject_ready_total","ready_total","digest16","at","generated_at","as_of"]:
            if k in d:
                slim[k] = d[k]
        print(label, json.dumps(slim, default=str)[:2000])

print("=== G0_MC0_WATCH ===")
watch = os.path.join(WT, ".agng/state/G0/mc0-watch/WATCH_LATEST.v1.json")
print("WATCH", json.dumps(st(watch)))
if os.path.exists(watch):
    print("WATCH_JSON", open(watch).read()[:2500])

print("=== PRODUCE ===")
prod = os.path.join(HOME, "Desktop/AGNG2/AGNG ENGAGEMENT/video/PRODUCTION.STATUS.v6.json")
print("PRODUCE", json.dumps(st(prod)))
if os.path.exists(prod):
    print(open(prod).read()[:2000])
_, out, _ = sh("ps -p 34971 -o pid=,etime=,pcpu=,lstart=,command= 2>/dev/null || echo 'produce pid 34971 not running'")
print("PRODUCE_PID", out)
_, out, _ = sh("pgrep -lf 'produce_v6|PRODUCTION' | head -10")
print("PRODUCE_PGREP", out)

print("=== PACED ===")
lock = os.path.join(PUB, "DRIVER.lock")
print("LOCK", json.dumps(st(lock)))
if os.path.exists(lock):
    print("LOCK_BODY", open(lock, errors="replace").read()[:800])
logp = os.path.join(PUB, "agng_vid_paced_run.log")
print("LOG", json.dumps(st(logp)))
stdoutlog = os.path.join(PUB, "agng_vid_paced_run.stdout.log")
print("STDOUT_LOG", json.dumps(st(stdoutlog)))
_, out, _ = sh("pgrep -lf 'agng_vid_paced_run|serial.?poster|RUNNER.MAINTENANCE' | head -20")
print("PACED_PGREP", out)

ledger_candidates = []
drafts = os.path.join(HOME, "Desktop/AGNG2/AGNG ENGAGEMENT/drafts")
if os.path.isdir(drafts):
    for fn in os.listdir(drafts):
        if "LEDGER" in fn.upper() or fn.startswith("PUBLISH_LEDGER"):
            p = os.path.join(drafts, fn)
            try:
                ledger_candidates.append((os.path.getmtime(p), p))
            except OSError:
                pass
if os.path.isdir(PUB):
    for fn in os.listdir(PUB):
        if "LEDGER" in fn.upper():
            p = os.path.join(PUB, fn)
            try:
                ledger_candidates.append((os.path.getmtime(p), p))
            except OSError:
                pass
ledger_candidates.sort(reverse=True)
print("LEDGER_CANDIDATES")
for mt, p in ledger_candidates[:8]:
    print(json.dumps(st(p)))
if ledger_candidates:
    lp = ledger_candidates[0][1]
    print("LEDGER_TAIL", lp.replace(HOME, "~"))
    lines = open(lp, errors="replace").read().splitlines()
    print("LEDGER_LINES", len(lines))
    for i, line in enumerate(lines[-20:], start=max(1, len(lines)-19)):
        print("L%d:%s" % (i, line[:900]))

if os.path.exists(logp):
    keys = re.compile(r"POSTED|CANCELLED|SUBMIT_CLICK|LOCK_|PLAN |BEGIN |TILE_PERMALINK|FB_COMPOSER|SKIPPED|WARN|BLOCK|error|Error|permalink|CAPTION|ok=|ledger_lines|RELEASE|ACQUIRE|rc=|VID2-|ENG-|SUMMARY|PENDING|FAIL|EXCEPTION", re.I)
    with open(logp, encoding="utf-8", errors="replace") as f:
        f.seek(0, 2)
        size = f.tell()
        f.seek(max(0, size - 300000))
        data = f.read()
    kept = []
    for line in data.splitlines():
        if re.search(r"09:", line) and keys.search(line):
            kept.append(line)
    print("LOG_KEY_LINES_SINCE_0900", len(kept))
    for line in kept[-80:]:
        print(line[:500])
    raw = data.splitlines()
    print("LOG_RAW_TAIL")
    for line in raw[-20:]:
        print(line[:500])

print("=== PUB_NEWEST ===")
if os.path.isdir(PUB):
    entries = []
    for dirpath, dirs, files in os.walk(PUB):
        if dirpath.count(os.sep) - PUB.count(os.sep) > 2:
            dirs.clear()
            continue
        for fn in files:
            fp = os.path.join(dirpath, fn)
            try:
                entries.append((os.path.getmtime(fp), fp))
            except OSError:
                pass
    entries.sort(reverse=True)
    for mt, fp in entries[:15]:
        print(datetime.fromtimestamp(mt).strftime("%Y-%m-%d %H:%M:%S"), os.path.getsize(fp), fp.replace(HOME, "~"))


print("=== SERIAL_MAINTENANCE ===")
maint = os.path.join(HOME, "Desktop/Aphorism Reel/work/RUNNER.MAINTENANCE.json")
print("MAINT", json.dumps(st(maint)))
if os.path.exists(maint):
    print("MAINT_BODY", open(maint, errors="replace").read()[:800])
_, out, _ = sh("ps -p 85800 -o pid=,etime=,pcpu=,lstart=,command= 2>/dev/null || echo 'serial pid 85800 not running'")
print("SERIAL_PID", out)

print("=== CODEX_JSONL_RECENT ===")
codex_roots = [
    os.path.join(HOME, ".codex"),
    os.path.join(HOME, "Library/Application Support/Codex"),
    os.path.join(HOME, "Library/Application Support/Agentastic.dev"),
]
found = []
for root in codex_roots:
    if not os.path.isdir(root):
        continue
    for dirpath, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in (".git", "Cache", "GPUCache", "Code Cache", "logs", "CachedData")][:40]
        for fn in files:
            if fn.endswith(".jsonl") and "codex" in fn.lower():
                fp = os.path.join(dirpath, fn)
                try:
                    found.append((os.path.getmtime(fp), fp))
                except OSError:
                    pass
found.sort(reverse=True)
for mt, fp in found[:6]:
    print(json.dumps(st(fp)))

print("LOOK_END", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
