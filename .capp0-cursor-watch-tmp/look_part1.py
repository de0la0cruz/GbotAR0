#!/usr/bin/env python3
import os, json, hashlib, subprocess, glob, time
from datetime import datetime
from pathlib import Path

HOME = str(Path.home())
DESK = os.path.join(HOME, "Desktop")
GBOT = os.path.join(DESK, "GbotAR0")
WT = os.path.join(DESK, "openai-codex-execution-prompt-ag-ng-2")
PUB = os.path.join(DESK, "grokbot_publish_20261109")
LEDGER = os.path.join(DESK, "AGNG2", "AGNG ENGAGEMENT", "drafts", "PUBLISH_LEDGER.20261116.jsonl")
APHOR = os.path.join(DESK, "Aphorism Reel", "work")
SINCE = "2026-11-16 18:14:03"
SINCE_NOV11 = "2026-11-11 00:00:00"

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

def find_newer(root, since_str, maxdepth=None):
    try:
        since = datetime.strptime(since_str, "%Y-%m-%d %H:%M:%S").timestamp()
    except Exception:
        since = 0
    out = []
    if not os.path.exists(root):
        return out
    for dirpath, dirnames, filenames in os.walk(root):
        if maxdepth is not None:
            rel = os.path.relpath(dirpath, root)
            depth = 0 if rel == "." else rel.count(os.sep) + 1
            if depth >= maxdepth:
                dirnames[:] = []
        for fn in filenames:
            fp = os.path.join(dirpath, fn)
            try:
                st = os.stat(fp)
            except OSError:
                continue
            if st.st_mtime >= since:
                out.append(meta(fp))
    out.sort(key=lambda x: x.get("mtime_epoch", 0), reverse=True)
    return out

def newest_in(root, n=15):
    if not os.path.isdir(root):
        return []
    files = []
    try:
        for fn in os.listdir(root):
            fp = os.path.join(root, fn)
            if os.path.isfile(fp):
                files.append(meta(fp))
    except OSError as e:
        return [{"error": str(e)}]
    files.sort(key=lambda x: x.get("mtime_epoch", 0), reverse=True)
    return files[:n]

def find_names(roots, names, maxdepth=5):
    hits = []
    namess = set(names)
    for root in roots:
        if not os.path.exists(root):
            continue
        for dirpath, dirnames, filenames in os.walk(root):
            rel = os.path.relpath(dirpath, root)
            depth = 0 if rel == "." else rel.count(os.sep) + 1
            if depth > maxdepth:
                dirnames[:] = []
                continue
            for fn in filenames + dirnames:
                if fn in namess or any(k.lower() in fn.lower() for k in names if k.startswith("*")):
                    hits.append(os.path.join(dirpath, fn))
    return hits

print("=== REACH ===")
rc, out, err = sh("date", "+%Y-%m-%d %H:%M:%S %Z")
print("date:", out)
rc, host, _ = sh("hostname")
print("hostname:", host)
for key in ("LocalHostName", "HostName", "ComputerName"):
    rc, out, _ = sh("scutil", "--get", key)
    print(f"{key}:", out)
print("user:", os.environ.get("USER") or Path.home().name)
print("now_epoch:", time.time())

print("\n=== RECEIPTS ===")
rec = os.path.join(GBOT, "receipts")
print("dir_exists:", os.path.isdir(rec))
print("newest:")
for m in newest_in(rec, 15):
    print(" ", json.dumps(m))
print("since_nov11_count:", len(find_newer(rec, SINCE_NOV11)))
print("since_last_look:")
for m in find_newer(rec, SINCE):
    print(" ", json.dumps(m))

print("\n=== CAPSULE + IR ===")
capsule_name = "IR.C0.20261012T152046Z.AGNG_PI_BIND.json"
caps = []
for root in (GBOT, WT):
    for dirpath, _, filenames in os.walk(root):
        if capsule_name in filenames:
            caps.append(os.path.join(dirpath, capsule_name))
        # don't walk huge trees too deep / skip node_modules .git
        base = os.path.basename(dirpath)
        if base in {".git", "node_modules", "graphify-out", ".agng"} and "mc0-watch" not in dirpath:
            pass
print("capsule_paths:", caps)
# also try known path
known = [
    os.path.join(GBOT, "state", "ir", "messages", capsule_name),
    os.path.join(WT, "state", "ir", "messages", capsule_name),
]
for p in known:
    if os.path.exists(p) and p not in caps:
        caps.append(p)
for p in caps:
    print("CAPSULE", json.dumps(meta(p)))

irdirs = [
    os.path.join(GBOT, "state", "ir", "messages"),
    os.path.join(WT, "state", "ir", "messages"),
]
for d in irdirs:
    print("IRdir", d, "exists", os.path.isdir(d))
    if os.path.isdir(d):
        for m in newest_in(d, 8):
            print(" ", json.dumps(m))
        newer = find_newer(d, SINCE)
        print("  newer_since_last:", len(newer))
        for m in newer:
            print("  NEW", json.dumps(m))

print("\n=== BRIDGE / FROM_* / inbox-outbox ===")
# user-bridge search maxdepth 4
bridge_hits = []
needles = ("user-bridge", "read_from_cursor", "read_cursor_ping", "ping_cursor")
for root in (GBOT, WT):
    if not os.path.exists(root):
        continue
    for dirpath, dirnames, filenames in os.walk(root):
        rel = os.path.relpath(dirpath, root)
        depth = 0 if rel == "." else rel.count(os.sep) + 1
        if depth > 4:
            dirnames[:] = []
            continue
        # skip heavy
        dirnames[:] = [n for n in dirnames if n not in {".git", "node_modules"}]
        for fn in dirnames + filenames:
            low = fn.lower()
            if any(n in low for n in needles):
                bridge_hits.append(os.path.join(dirpath, fn))
print("bridge_hits:", bridge_hits or "NONE")

from_hits = []
for root in (GBOT, WT):
    if not os.path.exists(root):
        continue
    for dirpath, dirnames, filenames in os.walk(root):
        rel = os.path.relpath(dirpath, root)
        depth = 0 if rel == "." else rel.count(os.sep) + 1
        if depth > 5:
            dirnames[:] = []
            continue
        dirnames[:] = [n for n in dirnames if n not in {".git", "node_modules"}]
        for fn in filenames:
            if fn in ("FROM_GROK_BOT.txt", "FROM_CURSOR.txt"):
                from_hits.append(os.path.join(dirpath, fn))
for p in from_hits:
    print("FROM", json.dumps(meta(p)))

io_dirs = []
for root in (GBOT, WT):
    if not os.path.exists(root):
        continue
    for dirpath, dirnames, _ in os.walk(root):
        rel = os.path.relpath(dirpath, root)
        depth = 0 if rel == "." else rel.count(os.sep) + 1
        if depth > 3:
            dirnames[:] = []
            continue
        if os.path.basename(dirpath) == "inbox-outbox":
            io_dirs.append(dirpath)
print("inbox_outbox_dirs:", io_dirs)
for d in io_dirs:
    print("inbox-outbox newest in", d)
    for m in newest_in(d, 8):
        print(" ", json.dumps(m))
    for m in find_newer(d, SINCE):
        print("  NEW", json.dumps(m))

print("\n=== STATE INBOX / MEASURE ===")
candidates = []
for root, dirs, files in os.walk(GBOT):
    rel = os.path.relpath(root, GBOT)
    depth = 0 if rel == "." else rel.count(os.sep) + 1
    if depth > 4:
        dirs[:] = []
        continue
    if "LATEST.json" in files:
        candidates.append(os.path.join(root, "LATEST.json"))
for p in candidates:
    low = p.lower()
    if "inbox" in low or "measure" in low or "daycycle" in low:
        print("LATEST", json.dumps(meta(p)))

print("\n=== DAYCYCLE ===")
for p in (
    os.path.join(GBOT, "daycycle", "handoff", "LATEST.md"),
    os.path.join(GBOT, "daycycle", "archive"),
):
    if os.path.isdir(p):
        print("archive dirs:", sorted(os.listdir(p))[-8:])
    else:
        print(json.dumps(meta(p)))

print("\n=== WORKTREE ===")
if os.path.isdir(os.path.join(WT, ".git")):
    rc, br, _ = sh("git", "rev-parse", "--abbrev-ref", "HEAD", cwd=WT)
    print("branch:", br)
    rc, head, _ = sh("git", "log", "-1", "--format=%h %ci %s", cwd=WT)
    print("head:", head)
    rc, st, _ = sh("git", "status", "-sb", cwd=WT)
    print("status:\n" + st)
    rc, log, _ = sh("git", "log", "-5", "--format=%h %ci %s", cwd=WT)
    print("last5:\n" + log)
    rc, since, _ = sh("git", "log", "--since=" + SINCE, "--format=%h %ci %s", cwd=WT)
    print("commits_since_last_look:", since or "NONE")
else:
    print("worktree missing")

print("\n=== G0 mc0-watch ===")
watch_hits = []
for root in (WT, GBOT):
    if not os.path.exists(root):
        continue
    for dirpath, dirnames, filenames in os.walk(root):
        if "WATCH_LATEST.v1.json" in filenames:
            watch_hits.append(os.path.join(dirpath, "WATCH_LATEST.v1.json"))
        # prune
        dirnames[:] = [n for n in dirnames if n not in {".git", "node_modules", "graphify-out"}]
for p in watch_hits:
    print("WATCH", json.dumps(meta(p)))
    try:
        with open(p) as f:
            d = json.load(f)
        print("WATCH_CONTENT", json.dumps(d, default=str)[:2500])
    except Exception as e:
        print("WATCH_READ_ERR", e)

print("LOOK_PART1_DONE")
