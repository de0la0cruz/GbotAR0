#!/usr/bin/env python3
import os, hashlib, subprocess, json
from datetime import datetime
from pathlib import Path

home = Path.home()
gb = home / "Desktop/GbotAR0"
wt = home / "Desktop/openai-codex-execution-prompt-ag-ng-2"
pub = home / "Desktop/grokbot_publish_20261109"
reel = home / "Desktop/Aphorism Reel/work"
eng = home / "Desktop/AGNG2/AGNG ENGAGEMENT/drafts"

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
for base in [gb, wt]:
    p = base / "state/ir/messages/IR.C0.20261012T152046Z.AGNG_PI_BIND.json"
    if p.exists():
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
out, err, _ = sh("find ~/Desktop/GbotAR0 ~/Desktop/openai-codex-execution-prompt-ag-ng-2 -maxdepth 4 \\( -iname '*user-bridge*' -o -iname '*read_from_cursor*' -o -iname '*read_cursor_ping*' -o -iname '*ping_cursor*' \\) 2>/dev/null | head -80")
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
out, _, _ = sh("git -C ~/Desktop/openai-codex-execution-prompt-ag-ng-2 rev-parse --abbrev-ref HEAD && git -C ~/Desktop/openai-codex-execution-prompt-ag-ng-2 log -5 --format='%h %ci %s' && echo '---STATUS---' && git -C ~/Desktop/openai-codex-execution-prompt-ag-ng-2 status -sb && echo '---AHEAD---' && git -C ~/Desktop/openai-codex-execution-prompt-ag-ng-2 rev-list --left-right --count origin/cursor/agng3z-c0-g0-reoffer-claim-plan-8765...HEAD")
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

print("\n=== WATCH_LATEST ===")
cands = [
    wt / ".agng/state/G0/mc0-watch/WATCH_LATEST.v1.json",
    wt / "state/G0/mc0-watch/WATCH_LATEST.v1.json",
    gb / "state/G0/mc0-watch/WATCH_LATEST.v1.json",
]
# also known untracked path pattern
out, _, _ = sh("find ~/Desktop/openai-codex-execution-prompt-ag-ng-2 ~/Desktop/GbotAR0 -name 'WATCH_LATEST.v1.json' 2>/dev/null | head")
print("find:", out or "(none)")
for line in (out or "").splitlines():
    cands.append(Path(line))
seen=set()
for p in cands:
    if str(p) in seen or not p.exists():
        continue
    seen.add(str(p))
    h,s,t = sha16(p)
    print(f"  {t} sha16={h} size={s} {p}")
    print(p.read_text()[:900])

print("\n=== produce_v6 ===")
out, _, _ = sh("pgrep -lf produce_v6 | head; ps -p 34971 -o pid,pcpu,etime,lstart,command= 2>/dev/null || echo 'pid 34971 not found'")
print(out)
status_cands = [
    reel / "PRODUCTION.STATUS.v6.json",
    home / "Desktop/AGNG2/PRODUCTION.STATUS.v6.json",
    pub / "PRODUCTION.STATUS.v6.json",
]
out, _, _ = sh("find ~/Desktop/Aphorism\\ Reel ~/Desktop/AGNG2 ~/Desktop/grokbot_publish_20261109 ~/Desktop/GbotAR0 -name 'PRODUCTION.STATUS.v6.json' 2>/dev/null | head")
print("find status:", out or "(none)")
for line in (out or "").splitlines():
    status_cands.append(Path(line))
seen=set()
for p in status_cands:
    if str(p) in seen or not Path(p).exists():
        continue
    seen.add(str(p))
    h,s,t = sha16(p)
    print(f"  {t} sha16={h} size={s} {p}")
    print(Path(p).read_text()[:900])

print("\n=== paced / publish ===")
out, _, _ = sh("pgrep -lf 'agng_vid_paced|paced_run|post_ready_serial|grokbot_publish' | head -30 || true")
print("pgrep:\n", out or "(none)")
out, _, _ = sh("ps -p 37614 -o pid,pcpu,etime,lstart,command= 2>/dev/null || echo 'pid 37614 not found'")
print("pid 37614:\n", out)
out, _, _ = sh("ps -p 85800 -o pid,pcpu,etime,lstart,command= 2>/dev/null || echo 'pid 85800 not found'")
print("pid 85800:\n", out)

def show(p, label=None, head=0, tail=0):
    p = Path(p)
    h,s,t = sha16(p)
    print(f"  {(label or p.name)} exists={p.exists()} mtime={t} size={s} sha16={h} path={p}")
    if p.exists() and p.is_file() and (head or tail):
        try:
            text = p.read_text(errors='replace')
        except Exception as e:
            print("    read err", e)
            return
        if head:
            print("    HEAD:\n" + "\n".join(text.splitlines()[:head]))
        if tail:
            print("    TAIL:\n" + "\n".join(text.splitlines()[-tail:]))

# lock / summary / logs in session dir
print("-- session dir listing (newest 25) --")
if pub.exists():
    files=[]
    for f in pub.iterdir():
        if f.is_file():
            try:
                st=f.stat()
                files.append((st.st_mtime, f, st.st_size))
            except Exception:
                pass
    files.sort(reverse=True)
    for mt,f,sz in files[:25]:
        h=hashlib.sha256(f.read_bytes()).hexdigest()[:16] if f.stat().st_size < 5_000_000 else "big"
        print(f"  {datetime.fromtimestamp(mt).strftime('%Y-%m-%d %H:%M:%S')} {sz} sha16={h} {f.name}")
else:
    print("MISSING", pub)

for name in ["DRIVER.lock", "LOCK_RELEASE", "LOCK_RELEASE.txt", "RUN_SUMMARY.json", "RUN_SUMMARY.txt", "SUMMARY.json", "platforms_stopped.json"]:
    show(pub/name, tail=20 if "SUMMARY" in name or name=="DRIVER.lock" or "LOCK" in name else 0)

# common log names
for pat in ["*.log", "PACED*", "LOCK*"]:
    pass
pub_q = str(pub).replace(" ", "\\ ")
out, _, _ = sh("ls -lt " + pub_q + "/*.log " + pub_q + "/*SUMMARY* " + pub_q + "/*LOCK* " + pub_q + "/*DRIVER* 2>/dev/null | head -40")
print("session logs/locks:\n", out or "(none)")

# ledger
led = eng / "PUBLISH_LEDGER.20261117.jsonl"
h,s,t = sha16(led)
print(f"LEDGER mtime={t} size={s} sha16={h}")
if led.exists():
    lines = led.read_text().splitlines()
    print(f"  lines={len(lines)}")
    print("  LAST 12:")
    for line in lines[-12:]:
        print("   ", line[:500])

# maint / owner order
show(reel/"RUNNER.MAINTENANCE.json", tail=40)
show(reel/"OWNER_ORDER.20261110T1642.json")
show(reel/"PRIVACY.QUARANTINE.json")
show(reel/"SPARK.POSTER.PAUSE.json")

print("\n=== inbox LATEST ===")
for p in [gb/"inbox/LATEST.json", gb/"state/inbox/LATEST.json", wt/"inbox/LATEST.json", wt/"state/inbox/LATEST.json", gb/"state/inbox/measure/LATEST.json"]:
    if p.exists():
        h,s,t = sha16(p)
        print(f"  {t} sha16={h} size={s} {p}")

print("\n=== router receipts newest ===")
for d in [gb/"state/router/receipts", wt/"state/router/receipts"]:
    if d.exists():
        print(f"-- {d} --")
        print("\n".join(newest(d, 8)))

print("\n=== DONE LOOK ===")
print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
