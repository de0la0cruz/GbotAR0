#!/usr/bin/env python3
import os, hashlib, json, subprocess
from pathlib import Path
from datetime import datetime

def sha16(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()[:16]

def show(p):
    p = Path(os.path.expanduser(str(p)))
    if not p.exists():
        print("MISSING", p)
        return None
    st = p.stat()
    mt = datetime.fromtimestamp(st.st_mtime).astimezone()
    s = sha16(p) if p.is_file() else "-"
    line = "%s size=%s sha16=%s %s" % (mt.strftime("%Y-%m-%d %H:%M:%S %Z"), st.st_size, s, p)
    print(line)
    return {"path": str(p), "mtime": mt.isoformat(), "size": st.st_size, "sha16": s}

home = Path.home()
gb = home / "Desktop/GbotAR0"
wt = home / "Desktop/openai-codex-execution-prompt-ag-ng-2"
print("look_at", datetime.now().astimezone().isoformat())
print("=== CORE FILES ===")
for p in [
    gb / "state/ir/messages/IR.C0.20261012T152046Z.AGNG_PI_BIND.json",
    gb / "daycycle/handoff/LATEST.md",
    wt / ".agng/state/G0/mc0-watch/WATCH_LATEST.v1.json",
    home / "Library/Application Support/Agentastic.dev/instances/primary.json",
    home / "Desktop/AGNG2/AGNG ENGAGEMENT/drafts/PUBLISH_LEDGER.20261117.jsonl",
    home / "Desktop/AGNG2/AGNG ENGAGEMENT/video/PRODUCTION.STATUS.v6.json",
    home / "Desktop/grokbot_publish_20261109/agng_vid_paced_run.log",
    home / "Desktop/grokbot_publish_20261109/DRIVER.lock",
]:
    show(p)

print("=== PRODUCE STATUS BODY ===")
ps = home / "Desktop/AGNG2/AGNG ENGAGEMENT/video/PRODUCTION.STATUS.v6.json"
print(ps.read_text() if ps.exists() else "missing")

print("=== GB TOP DIRS ===")
for c in sorted(gb.iterdir()):
    print(("D " if c.is_dir() else "F ") + c.name)

print("=== CANDIDATES ===")
for rel in [
    "inbox-outbox",
    "inbox_outbox",
    "state/inbox-outbox",
    "state/relay/inbox-outbox",
    "user-bridge",
    "bridge",
    "lanes/cursor",
    "inbox-outbox/FROM_GROK_BOT.txt",
    "inbox-outbox/FROM_CURSOR.txt",
    "state/inbox-outbox/FROM_GROK_BOT.txt",
    "state/inbox-outbox/FROM_CURSOR.txt",
]:
    for base in (gb, wt):
        p = base / rel
        if p.exists():
            print("HIT", p)
            show(p)

# locate FROM_* without walking huge trees
print("=== FIND FROM in likely trees ===")
subtrees = [
    gb / "inbox-outbox",
    gb / "state",
    gb / "bridge",
    gb / "user-bridge",
    gb / "lanes",
    gb / "receipts",
    gb / "tmp",
    gb / "bus",
    wt / "inbox-outbox",
    wt / "state",
    wt / ".agng",
]
for sub in subtrees:
    if not sub.exists():
        continue
    r = subprocess.run(
        ["find", str(sub), "-maxdepth", "5", "(", "-name", "FROM_GROK_BOT.txt", "-o", "-name", "FROM_CURSOR.txt", "-o", "-iname", "*user-bridge*", "-o", "-iname", "read_from_cursor*", "-o", "-iname", "read_cursor_ping*", ")"],
        capture_output=True, text=True,
    )
    if r.stdout.strip():
        print("from", sub)
        print(r.stdout)
        for line in r.stdout.splitlines():
            if line:
                show(line)

# mdfind
r = subprocess.run(["mdfind", "kMDItemFSName == 'FROM_GROK_BOT.txt'"], capture_output=True, text=True)
print("mdfind FROM_GROK_BOT.txt:")
print(r.stdout.strip() or "(none)")
for line in r.stdout.splitlines():
    if line:
        show(line)
r = subprocess.run(["mdfind", "kMDItemFSName == 'FROM_CURSOR.txt'"], capture_output=True, text=True)
print("mdfind FROM_CURSOR.txt:")
print(r.stdout.strip() or "(none)")
for line in r.stdout.splitlines():
    if line:
        show(line)

# ledger line count + last 3 sha already printed
ledger = home / "Desktop/AGNG2/AGNG ENGAGEMENT/drafts/PUBLISH_LEDGER.20261117.jsonl"
if ledger.exists():
    lines = ledger.read_text().splitlines()
    print("ledger_lines", len(lines))
    print("=== last 3 ledger rows ===")
    for line in lines[-3:]:
        print(line)

# leftover literal-tilde copy
print("=== leftover copy cwd ===")
print("cwd", os.getcwd())
for cand in [
    Path.cwd() / "~/Desktop/GbotAR0/tmp/capp0_cursor_look.py",
    Path("~/Desktop/GbotAR0/tmp/capp0_cursor_look.py"),
]:
    print("cand", cand, "exists", cand.exists())

print("LOOK2_DONE")
