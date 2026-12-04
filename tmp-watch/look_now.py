#!/usr/bin/env python3
import os, hashlib, subprocess, time
from datetime import datetime
from pathlib import Path

home = Path.home()
gb = home / "Desktop/GbotAR0"
wt = home / "Desktop/openai-codex-execution-prompt-ag-ng-2"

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

def newest(dirpath, n=10):
    p = Path(dirpath)
    if not p.exists():
        return [f"MISSING {dirpath}"]
    files = []
    for root, dirs, fnames in os.walk(p):
        # skip huge caches
        dirs[:] = [d for d in dirs if d not in {".git", "node_modules", "cache", "graphify-out"}]
        for name in fnames:
            f = Path(root) / name
            try:
                st = f.stat()
                files.append((st.st_mtime, str(f), st.st_size))
            except Exception:
                pass
    files.sort(reverse=True)
    out = []
    for mt, path, sz in files[:n]:
        out.append(f"{datetime.fromtimestamp(mt).strftime('%Y-%m-%d %H:%M:%S')} {sz} {path}")
    return out or ["EMPTY"]

print("=== HOST ===")
out, _, _ = sh("date '+%Y-%m-%d %H:%M:%S %Z'; hostname; scutil --get LocalHostName; scutil --get ComputerName; scutil --get HostName || true")
print(out)

print("\n=== RECEIPTS newest ===")
print("\n".join(newest(gb / "receipts", 15)))

print("\n=== CAPP0-named receipts ===")
capp0 = []
rp = gb / "receipts"
if rp.exists():
    for root, dirs, fnames in os.walk(rp):
        for name in fnames:
            if "CAPP0" in name.upper():
                f = Path(root) / name
                try:
                    capp0.append((f.stat().st_mtime, str(f)))
                except Exception:
                    pass
capp0.sort(reverse=True)
for mt, path in capp0[:8]:
    h,s,t = sha16(path)
    print(f"{t} sha16={h} size={s} {path}")
if not capp0:
    print("none")

print("\n=== CAPSULE ===")
cands = []
for base in [gb, wt]:
    p = base / "state/ir/messages/IR.C0.20261012T152046Z.AGNG_PI_BIND.json"
    if p.exists():
        cands.append(p)
    # shallow search
    ir = base / "state/ir/messages"
    if ir.exists():
        for f in ir.glob("IR.C0.20261012T152046Z.AGNG_PI_BIND.json"):
            cands.append(f)
seen = set()
for p in cands:
    if str(p) in seen:
        continue
    seen.add(str(p))
    h,s,t = sha16(p)
    print(f"path={p} mtime={t} size={s} sha16={h}")
    print(p.read_text()[:400])

print("\n=== IR messages newest ===")
for d in [gb/"state/ir/messages", wt/"state/ir/messages"]:
    if d.exists():
        print(f"-- {d} --")
        print("\n".join(newest(d, 6)))

print("\n=== HOP FILES ===")
names = {"FROM_GROK_BOT.txt", "FROM_CURSOR.txt", "FROM_GROK.txt"}
for base in [gb, wt]:
    if not base.exists():
        continue
    for root, dirs, fnames in os.walk(base):
        depth = Path(root).relative_to(base).parts
        if len(depth) > 5:
            dirs[:] = []
            continue
        dirs[:] = [d for d in dirs if d not in {".git", "node_modules", "cache", "graphify-out"}]
        for name in fnames:
            if name in names:
                f = Path(root)/name
                h,s,t = sha16(f)
                print(f"HOP {f} mtime={t} size={s} sha16={h}")

print("\n=== inbox-outbox ===")
for d in [gb/"inbox-outbox", wt/"inbox-outbox", gb/"state/inbox-outbox", wt/"state/inbox-outbox"]:
    if d.exists():
        print(f"-- {d} --")
        print("\n".join(newest(d, 8)))

print("\n=== user-bridge find ===")
out, err, _ = sh("find ~/Desktop/GbotAR0 ~/Desktop/openai-codex-execution-prompt-ag-ng-2 -maxdepth 4 \( -iname '*user-bridge*' -o -iname '*read_from_cursor*' -o -iname '*read_cursor_ping*' -o -iname '*ping_cursor*' \) 2>/dev/null | head -80")
print(out or "(none)")

print("\n=== state/bridge ===")
for d in [gb/"state/bridge", wt/"state/bridge"]:
    if d.exists():
        print(f"-- {d} --")
        for f in sorted(d.iterdir()):
            if f.is_file():
                h,s,t = sha16(f)
                print(f"  {t} sha16={h} size={s} {f.name}")

print("\n=== WORKTREE ===")
out, _, _ = sh("git -C ~/Desktop/openai-codex-execution-prompt-ag-ng-2 rev-parse --abbrev-ref HEAD && git -C ~/Desktop/openai-codex-execution-prompt-ag-ng-2 log -5 --format='%h %ci %s' && echo '---STATUS---' && git -C ~/Desktop/openai-codex-execution-prompt-ag-ng-2 status -sb")
print(out)

print("\n=== Agentastic ===")
out, _, _ = sh("ps -p 659 -o pid,pcpu,etime,lstart,command= 2>/dev/null || echo 'pid 659 not found'; pgrep -lf Agentastic | head -20")
print(out)
pj = home / "Library/Application Support/Agentastic.dev/instances/primary.json"
h,s,t = sha16(pj)
print(f"primary.json mtime={t} size={s} sha16={h}")
if pj.exists():
    print(pj.read_text()[:400])

app = home / "Library/Application Support/Agentastic.dev"
print("\n=== Agentastic app-support ===")
interesting = [app/"settings.json", app/"scheduler.sqlite", app/"agent-conversations.sqlite", app/"agent-conversations.sqlite-wal"]
ws = list((app/"workspace-state").glob("*.plist")) if (app/"workspace-state").exists() else []
for p in interesting + ws[:4]:
    h,s,t = sha16(p)
    print(f"  {t} sha16={h} size={s} {p}")

print("\n=== Codex jsonl recent ===")
out, _, _ = sh("ls -lt ~/.codex/sessions/*/*codex.jsonl 2>/dev/null | head -6; ls -lt ~/Library/Application\\ Support/Codex/sessions/*/*codex.jsonl 2>/dev/null | head -6; find ~/.codex ~/Library/Application\\ Support -name '*221049c1*' 2>/dev/null | head -10")
print(out or "(none)")

print("\n=== WATCH_LATEST ===")
found = []
for base in [wt, gb]:
    for root, dirs, fnames in os.walk(base):
        dirs[:] = [d for d in dirs if d not in {".git", "node_modules", "cache", "graphify-out"}]
        if "WATCH_LATEST.v1.json" in fnames:
            found.append(Path(root)/"WATCH_LATEST.v1.json")
for p in found[:8]:
    h,s,t = sha16(p)
    print(f"  {t} sha16={h} size={s} {p}")
    try:
        print(p.read_text()[:900])
    except Exception as e:
        print(e)

print("\n=== produce_v6 ===")
out, _, _ = sh("pgrep -lf produce_v6 | head; ps -p 34971 -o pid,pcpu,etime,lstart,command= 2>/dev/null || echo 'pid 34971 not found'")
print(out)
found = []
for base in [wt, gb, home/"Desktop"]:
    if not base.exists():
        continue
    for root, dirs, fnames in os.walk(base):
        dirs[:] = [d for d in dirs if d not in {".git", "node_modules", "cache", "graphify-out"}]
        depth = Path(root).relative_to(base).parts
        if len(depth) > 6:
            dirs[:] = []
            continue
        if "PRODUCTION.STATUS.v6.json" in fnames:
            found.append(Path(root)/"PRODUCTION.STATUS.v6.json")
for p in found[:8]:
    h,s,t = sha16(p)
    print(f"  {t} sha16={h} size={s} {p}")
    try:
        print(p.read_text()[:900])
    except Exception as e:
        print(e)

print("\n=== paced artifacts ===")
out, _, _ = sh(r"""
pgrep -lf 'agng_vid_paced|paced_run' | head -20 || true
echo '---FIND---'
find "$HOME/Desktop/GbotAR0" "$HOME/Desktop/openai-codex-execution-prompt-ag-ng-2" "$HOME/Desktop" -maxdepth 5 \
  \( -name 'DRIVER.lock' -o -name 'LOCK_RELEASE*' -o -name 'PUBLISH_LEDGER.20261117.jsonl' -o -name 'agng_vid_paced*' -o -name 'PRODUCTION.STATUS.v6.json' -o -name 'WATCH_LATEST.v1.json' \) 2>/dev/null | head -80
""")
print(out)

print("\n=== DONE LOOK ===")
print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
