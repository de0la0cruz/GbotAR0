#!/usr/bin/env python3
import os, json, hashlib, subprocess, time
from datetime import datetime
from pathlib import Path

HOME = str(Path.home())
DESK = os.path.join(HOME, "Desktop")
LIB = os.path.join(HOME, "Library")
PUB = os.path.join(DESK, "grokbot_publish_20261109")
LEDGER = os.path.join(DESK, "AGNG2", "AGNG ENGAGEMENT", "drafts", "PUBLISH_LEDGER.20261116.jsonl")
APHOR = os.path.join(DESK, "Aphorism Reel", "work")
SINCE = "2026-11-16 18:14:03"
PREV_PIDS = {"agentastic": 659, "produce": 34971, "serial": 85800}

def sh(*args, cwd=None, timeout=30):
    try:
        r = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=timeout)
        return r.returncode, r.stdout.strip(), r.stderr.strip()
    except Exception as e:
        return 1, "", str(e)

def sha16(path):
    h = hashlib.sha256()
    try:
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(1<<16), b""):
                h.update(chunk)
        return h.hexdigest()[:16]
    except Exception as e:
        return f"ERR:{e}"

def meta(path):
    p = Path(path)
    if not p.exists():
        return {"path": path, "exists": False}
    st = p.stat()
    return {
        "path": path,
        "exists": True,
        "size": st.st_size,
        "mtime": datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M:%S"),
        "mtime_epoch": st.st_mtime,
        "sha16": sha16(path) if p.is_file() else None,
    }

def find_file(roots, name, maxdepth=8, prune=(".git", "node_modules", "Caches", "logs")):
    hits = []
    for root in roots:
        if not os.path.exists(root):
            continue
        for dirpath, dirnames, filenames in os.walk(root):
            rel = os.path.relpath(dirpath, root)
            depth = 0 if rel == "." else rel.count(os.sep) + 1
            if depth > maxdepth:
                dirnames[:] = []
                continue
            dirnames[:] = [n for n in dirnames if n not in prune]
            if name in filenames:
                hits.append(os.path.join(dirpath, name))
    return hits

print("=== DATE ===")
rc, out, _ = sh("date", "+%Y-%m-%d %H:%M:%S %Z")
print("date:", out)

print("\n=== PROCESSES (targeted) ===")
# ps for known pids and name patterns
rc, out, err = sh("ps", "-ax", "-o", "pid=,ppid=,etime=,lstart=,pcpu=,command=", timeout=20)
lines = out.splitlines() if out else []
print("ps_lines", len(lines))
patterns = (
    "Agentastic", "agentastic", "Agentastic.app",
    "agng_vid_paced", "DRIVER.lock", "post_spark",
    "produce_v6", "PRODUCTION.STATUS",
    "post_ready_serial", "serial", "Aphorism",
)
# also check specific pids
wanted_pids = set(str(v) for v in PREV_PIDS.values())
matched = []
for line in lines:
    s = line.strip()
    if not s:
        continue
    parts = s.split()
    pid = parts[0] if parts else ""
    low = s.lower()
    if pid in wanted_pids or any(p.lower() in low for p in (
        "agentastic", "agng_vid_paced", "produce_v6", "post_spark",
        "paced_run", "collage", "codex"
    )):
        # filter noise
        if any(x in low for x in ("agentastic", "agng_vid_paced", "produce_v6", "post_spark", "paced_run", "post_ready")) or pid in wanted_pids:
            matched.append(s)
print("MATCHED_PROCS:")
for m in matched:
    print(m)

# liveness of specific pids
for name, pid in PREV_PIDS.items():
    rc, out, _ = sh("ps", "-p", str(pid), "-o", "pid=,etime=,lstart=,pcpu=,command=")
    print(f"PID_{name}_{pid}:", out or "NOT_RUNNING")

print("\n=== AGENTASTIC files ===")
# hunt primary.json, settings.json under Application Support
as_roots = [
    os.path.join(LIB, "Application Support"),
    os.path.join(LIB, "Application Support", "Agentastic"),
    os.path.join(LIB, "Application Support", "Codex"),
]
# list Application Support dirs matching agent/codex
as_base = os.path.join(LIB, "Application Support")
if os.path.isdir(as_base):
    try:
        names = os.listdir(as_base)
        hits = [n for n in names if any(k in n.lower() for k in ("agent", "codex", "cursor", "openai"))]
        print("AppSupport candidates:", hits)
    except Exception as e:
        print("AppSupport list err", e)

for name in ("primary.json", "settings.json", "scheduler.sqlite", "agent-conversations.sqlite", "codex.jsonl"):
    hits = find_file([as_base], name, maxdepth=5, prune=(".git", "node_modules", "Caches", "Code Cache", "GPUCache", "logs", "Cache"))
    # also Desktop
    if not hits:
        hits = find_file([DESK], name, maxdepth=4)
    print(f"FILE {name} hits:", hits[:8])
    for p in hits[:8]:
        print(" ", json.dumps(meta(p)))

# workspace-state plist
plist_hits = []
for dirpath, dirnames, filenames in os.walk(as_base):
    rel = os.path.relpath(dirpath, as_base)
    depth = 0 if rel == "." else rel.count(os.sep) + 1
    if depth > 5:
        dirnames[:] = []
        continue
    dirnames[:] = [n for n in dirnames if n not in {".git", "Caches", "Code Cache", "GPUCache", "Cache", "logs"}]
    for fn in filenames:
        if "workspace-state" in fn.lower() or fn.endswith(".plist") and "workspace" in fn.lower():
            plist_hits.append(os.path.join(dirpath, fn))
print("workspace-state hits:", plist_hits[:8])
for p in plist_hits[:8]:
    print(" ", json.dumps(meta(p)))

print("\n=== PACED POSTING ===")
print("DRIVER.lock", json.dumps(meta(os.path.join(PUB, "DRIVER.lock"))))
print("LEDGER", json.dumps(meta(LEDGER)))
if os.path.exists(LEDGER):
    with open(LEDGER) as f:
        lines = f.read().splitlines()
    print("ledger_lines", len(lines))
    print("ledger_last5:")
    for ln in lines[-5:]:
        print(" ", ln[:500])

# log files
log_hits = []
for root in (PUB, os.path.join(DESK, "AGNG2"), os.path.join(DESK, "grokbot_publish_20261109")):
    if not os.path.exists(root):
        continue
    for dirpath, dirnames, filenames in os.walk(root):
        rel = os.path.relpath(dirpath, root)
        depth = 0 if rel == "." else rel.count(os.sep) + 1
        if depth > 3:
            dirnames[:] = []
            continue
        for fn in filenames:
            if "paced" in fn.lower() and (fn.endswith(".log") or fn.endswith(".txt") or fn.endswith(".json")):
                log_hits.append(os.path.join(dirpath, fn))
print("paced log/status files:")
for p in sorted(log_hits, key=lambda x: os.path.getmtime(x) if os.path.exists(x) else 0, reverse=True)[:15]:
    print(" ", json.dumps(meta(p)))

# tail newest paced log
if log_hits:
    newest = max(log_hits, key=lambda x: os.path.getmtime(x) if os.path.exists(x) else 0)
    print("NEWEST_PACED_LOG", newest)
    try:
        with open(newest, errors="replace") as f:
            tail = f.readlines()[-40:]
        print("TAIL:")
        for ln in tail:
            print(ln.rstrip()[:300])
    except Exception as e:
        print("tail err", e)

# work-dir recent pngs in PUB
if os.path.isdir(PUB):
    recent = []
    for dirpath, dirnames, filenames in os.walk(PUB):
        rel = os.path.relpath(dirpath, PUB)
        depth = 0 if rel == "." else rel.count(os.sep) + 1
        if depth > 3:
            dirnames[:] = []
            continue
        for fn in filenames:
            fp = os.path.join(dirpath, fn)
            try:
                st = os.stat(fp)
            except OSError:
                continue
            if st.st_mtime >= datetime.strptime(SINCE, "%Y-%m-%d %H:%M:%S").timestamp():
                recent.append(meta(fp))
    recent.sort(key=lambda x: x.get("mtime_epoch", 0), reverse=True)
    print("PUB files newer than last look:", len(recent))
    for m in recent[:25]:
        print(" ", json.dumps(m))

print("\n=== PRODUCE v6 ===")
prod_hits = find_file([DESK], "PRODUCTION.STATUS.v6.json", maxdepth=5)
print("prod_hits", prod_hits)
for p in prod_hits:
    print("PROD", json.dumps(meta(p)))
    try:
        with open(p) as f:
            print("PROD_CONTENT", f.read()[:2000])
    except Exception as e:
        print("prod read err", e)

print("\n=== SERIAL / APHORISM ===")
print("APHOR dir exists", os.path.isdir(APHOR))
if os.path.isdir(APHOR):
    for fn in sorted(os.listdir(APHOR)):
        fp = os.path.join(APHOR, fn)
        if os.path.isfile(fp) and any(k in fn for k in ("MAINTENANCE", "OWNER", "PRIVACY", "STATUS", "CLEARANCE")):
            print(" ", json.dumps(meta(fp)))
# serial log tail if present
if os.path.isdir(APHOR):
    logs = []
    for fn in os.listdir(APHOR):
        if fn.endswith(".log") or "WAIT" in fn or "serial" in fn.lower() or "runner" in fn.lower():
            logs.append(os.path.join(APHOR, fn))
    # also walk one level
    for dirpath, dirnames, filenames in os.walk(APHOR):
        if dirpath != APHOR:
            dirnames[:] = []
        for fn in filenames:
            if fn.endswith(".log"):
                logs.append(os.path.join(dirpath, fn))
    logs = sorted(set(logs), key=lambda x: os.path.getmtime(x) if os.path.exists(x) else 0, reverse=True)
    print("aphor logs:")
    for p in logs[:8]:
        print(" ", json.dumps(meta(p)))
    if logs:
        newest = logs[0]
        print("SERIAL_LOG_TAIL", newest)
        try:
            with open(newest, errors="replace") as f:
                for ln in f.readlines()[-15:]:
                    print(ln.rstrip()[:300])
        except Exception as e:
            print("serial tail err", e)

print("\n=== SPARK markers since Nov 12 13:16 and since last look ===")
spark_roots = [
    os.path.join(DESK, "AGNG2"),
    os.path.join(DESK, "AGNG Spark MC0 RESUME 1000001 20261108T222000Z"),
]
# find dirs with Spark in name
if os.path.isdir(DESK):
    for n in os.listdir(DESK):
        if "spark" in n.lower() or "SPARK" in n or "MC0 RESUME" in n:
            spark_roots.append(os.path.join(DESK, n))
print("spark_roots", spark_roots)
marker_newer = []
for root in spark_roots:
    if not os.path.exists(root):
        continue
    for dirpath, dirnames, filenames in os.walk(root):
        rel = os.path.relpath(dirpath, root)
        depth = 0 if rel == "." else rel.count(os.sep) + 1
        if depth > 4:
            dirnames[:] = []
            continue
        for fn in filenames:
            if any(k in fn for k in ("TURN_END", "BATCH_AVAIL", "CHECKPOINT_QUALITY", "CONTINUATION_AFTER", "0011640")):
                fp = os.path.join(dirpath, fn)
                m = meta(fp)
                if m.get("mtime_epoch", 0) >= datetime.strptime("2026-11-12 13:16:16", "%Y-%m-%d %H:%M:%S").timestamp():
                    marker_newer.append(m)
print("spark markers after 13:16:16 Nov 12:", len(marker_newer))
for m in marker_newer[:20]:
    print(" ", json.dumps(m))

# known last spark file hunt
turn_hits = find_file(spark_roots, "TURN_END_READBACK_THROUGH_0011640.20261112T181616Z", maxdepth=5)  # exact may fail
# broader
print("looking TURN_END*1640*")
for root in spark_roots:
    if not os.path.exists(root):
        continue
    for dirpath, dirnames, filenames in os.walk(root):
        depth = os.path.relpath(dirpath, root).count(os.sep) + (0 if os.path.relpath(dirpath, root) == "." else 1)
        if depth > 5:
            dirnames[:] = []
            continue
        for fn in filenames:
            if "TURN_END_READBACK_THROUGH_0011640" in fn:
                print(" ", json.dumps(meta(os.path.join(dirpath, fn))))

print("LOOK_PART2_DONE")
