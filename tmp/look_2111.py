#!/usr/bin/env python3
import hashlib, os, json, subprocess
from pathlib import Path
from datetime import datetime

HOME = Path.home()
GB = HOME / "Desktop/GbotAR0"
WT = HOME / "Desktop/openai-codex-execution-prompt-ag-ng-2"
PUB = HOME / "Desktop/grokbot_publish_20261109"
WORK = HOME / "Desktop/Aphorism Reel/work"
LEDGER = HOME / "Desktop/AGNG2/AGNG ENGAGEMENT/drafts/PUBLISH_LEDGER.20261116.jsonl"
SPARK = HOME / "Desktop/AGNG2"

def sh16(p):
    try:
        b = Path(p).read_bytes()
        return hashlib.sha256(b).hexdigest()[:16], len(b)
    except Exception as e:
        return f"ERR:{e}", 0

def run(cmd):
    try:
        r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        return (r.stdout or "").rstrip(), (r.stderr or "").rstrip(), r.returncode
    except Exception as e:
        return "", str(e), 1

def iso(p):
    try:
        return datetime.fromtimestamp(Path(p).stat().st_mtime).astimezone().isoformat()
    except Exception as e:
        return f"ERR:{e}"

print("===HOST===", flush=True)
out, err, rc = run("date '+%Y-%m-%d %H:%M:%S %Z'; hostname; scutil --get LocalHostName; scutil --get ComputerName")
print(out)
if err: print("host_err", err)

print("===AGENASTIC_PID===", flush=True)
out, _, _ = run("ps -p 659 -o pid=,etime=,lstart=,pcpu=,command=")
print(out)
out, _, _ = run("ps aux | grep -i -E 'Agentastic|agentastic' | grep -v grep")
print("grep_agentastic")
print(out[:2000])

for p in [
    HOME / "Library/Application Support/Agentastic/instances/primary.json",
    HOME / "Library/Application Support/Agentastic/settings.json",
    HOME / "Library/Application Support/Agentastic/scheduler.sqlite",
]:
    if p.exists():
        h, n = sh16(p)
        print("AS", iso(p), "sha16", h, "size", n, p)
    else:
        print("AS_ABSENT", p)

print("===RECEIPTS===", flush=True)
rcp = GB / "receipts"
if rcp.exists():
    files = []
    for p in rcp.rglob("*"):
        if p.is_file():
            try:
                files.append((p.stat().st_mtime, p, p.stat().st_size))
            except Exception:
                pass
    files.sort(reverse=True)
    for mt, p, n in files[:15]:
        h, n2 = sh16(p)
        print(datetime.fromtimestamp(mt).astimezone().isoformat(), "sha16", h, "size", n2, p.relative_to(rcp) if str(p).startswith(str(rcp)) else p)
else:
    print("RECEIPTS_ABSENT", rcp)

# also Face / any receipts elsewhere commonly watched
print("===FACE_RECEIPTS_NEWEST===", flush=True)
face_cands=[]
for base in [GB / "face/receipts", GB / "state/face/receipts", GB / "receipts/face"]:
    if base.exists():
        for p in base.rglob("*"):
            if p.is_file():
                try:
                    face_cands.append((p.stat().st_mtime, p))
                except Exception:
                    pass
# known handoff
for p in GB.rglob("AGNG2_ICLOUD_HANDOFF.20261028T225544Z.t2608u.v1.json"):
    try:
        face_cands.append((p.stat().st_mtime, p))
    except Exception:
        pass
# newest any receipt-like under GB/receipts already printed; also state/router/receipts newest
router_rcp = GB / "state/router/receipts"
if router_rcp.exists():
    rfiles=sorted((p for p in router_rcp.rglob("*") if p.is_file()), key=lambda p: p.stat().st_mtime, reverse=True)
    print("ROUTER_RECEIPTS_NEWEST")
    for p in rfiles[:5]:
        h,n=sh16(p)
        print(iso(p), "sha16", h, "size", n, p)
face_cands.sort(reverse=True)
for mt,p in face_cands[:5]:
    h,n=sh16(p)
    print("FACE", iso(p), "sha16", h, "size", n, p)

print("===RECEIPTS_NEWEST_ANY_MCP===")
mcp = list(GB.rglob("MCP_PANE_RELOAD.20261029T095942Z.A0-C0-G0.v1.json"))
for p in mcp[:3]:
    h,n=sh16(p)
    print("MCP", iso(p), "sha16", h, "size", n, p)

cap = GB / "state/ir/messages/IR.C0.20261012T152046Z.AGNG_PI_BIND.json"
print("===CAPSULE===", flush=True)
if cap.exists():
    h, n = sh16(cap)
    print("CAPSULE", iso(cap), "sha16", h, "size", n, cap)
else:
    hits = list(GB.rglob("IR.C0.20261012T152046Z.AGNG_PI_BIND.json"))
    print("capsule_default_absent; hits", hits[:5])
    for p in hits[:3]:
        h, n = sh16(p)
        print("CAPSULE", iso(p), "sha16", h, "size", n, p)

print("===IR_MESSAGES_NEWEST===", flush=True)
irm = GB / "state/ir/messages"
if irm.exists():
    files = sorted((p for p in irm.iterdir() if p.is_file()), key=lambda p: p.stat().st_mtime, reverse=True)
    for p in files[:8]:
        h, n = sh16(p)
        print(iso(p), "sha16", h, "size", n, p.name)

print("===INBOX_OUTBOX===", flush=True)
for name in ["FROM_GROK_BOT.txt", "FROM_CURSOR.txt"]:
    hits = list(GB.rglob(name)) + (list(WT.rglob(name)) if WT.exists() else [])
    seen=set()
    for p in hits:
        sp=str(p)
        if sp in seen: continue
        seen.add(sp)
        h, n = sh16(p)
        print(name, iso(p), "sha16", h, "size", n, p)

io_bases = []
for cand in [GB / "inbox-outbox", GB / "state/inbox-outbox", WT / "inbox-outbox"]:
    if cand.exists() and cand.is_dir():
        for p in cand.iterdir():
            if p.is_file():
                try:
                    io_bases.append((p.stat().st_mtime, p, p.stat().st_size))
                except Exception:
                    pass
io_bases.sort(reverse=True)
print("IO_NEWEST")
seen=set()
count=0
for mt,p,n in io_bases:
    if str(p) in seen: continue
    seen.add(str(p))
    h,n2=sh16(p)
    print(datetime.fromtimestamp(mt).astimezone().isoformat(), "sha16", h, "size", n2, p)
    count += 1
    if count >= 8: break

print("===USER_BRIDGE===", flush=True)
found=[]
for rootp in [GB, WT]:
    if not rootp.exists(): continue
    for dirpath, dirnames, filenames in os.walk(rootp):
        rel = Path(dirpath).relative_to(rootp)
        if len(rel.parts) > 4:
            dirnames[:] = []
            continue
        for fn in list(filenames)+list(dirnames):
            low=fn.lower()
            if any(s in low for s in ["read_from_cursor","read_cursor_ping","ping_cursor","user-bridge","user_bridge"]):
                found.append(str(Path(dirpath)/fn))
print("found", found[:40] if found else "NONE")

print("===WORKTREE===", flush=True)
if WT.exists():
    os.chdir(WT)
    print("branch", run("git rev-parse --abbrev-ref HEAD")[0])
    print("head", run("git log -1 --format='%h %ci %s'")[0])
    print("status")
    print(run("git status -sb")[0])
    br = run("git rev-parse --abbrev-ref HEAD")[0]
    print("ahead_behind", run(f"git rev-list --left-right --count origin/{br}...HEAD")[0])
    print("RECENT")
    print(run("git log -8 --oneline")[0])
    print("PORCELAIN")
    print(run("git status --porcelain")[0])
else:
    print("WT_ABSENT")

print("===INBOX_MEASURE===", flush=True)
for p in [
    GB / "state/inbox/LATEST.json",
    GB / "measure/LATEST.json",
    GB / "state/measure/LATEST.json",
]:
    if p.exists():
        h,n=sh16(p)
        print(p, iso(p), "sha16", h, "size", n)
        try:
            data=json.loads(p.read_text())
            if isinstance(data, dict):
                # compact glance
                keys=["sha16","file_sha16","semantic_digest16","incoming_fresh_24h_total","owner_inject_ready_total","ready_total","measured_at","at","digest16","semantic"]
                for k in keys:
                    if k in data:
                        print("  ", k, data[k])
                # hunt nested
                def walk(obj, prefix=""):
                    if isinstance(obj, dict):
                        for k,v in obj.items():
                            lk=str(k).lower()
                            if any(s in lk for s in ["fresh","ready","semantic","digest","inject","sha16","measured"]):
                                if not isinstance(v, (dict, list)):
                                    print("  ", prefix+k, v)
                            walk(v, prefix+k+".")
                    elif isinstance(obj, list) and len(obj)<3:
                        for i,v in enumerate(obj):
                            walk(v, prefix+f"[{i}].")
                walk(data)
        except Exception as e:
            print("  json_err", e)

print("===G0_MC0_WATCH===", flush=True)
cands=[]
for base in [GB, WT]:
    if not base.exists(): continue
    for p in base.rglob("WATCH_LATEST.v1.json"):
        try:
            cands.append((p.stat().st_mtime, p, p.stat().st_size))
        except Exception:
            pass
cands.sort(reverse=True)
for mt,p,n in cands[:4]:
    h,n2=sh16(p)
    print("WATCH", datetime.fromtimestamp(mt).astimezone().isoformat(), "sha16", h, "size", n2, p)
    try:
        print(p.read_text()[:2000])
    except Exception as e:
        print("readerr", e)

print("===DAYCYCLE===", flush=True)
handoff = GB / "daycycle/handoff/LATEST.md"
if handoff.exists():
    h,n=sh16(handoff)
    print("HANDOFF", iso(handoff), "sha16", h, "size", n)
arch = GB / "daycycle/archive"
if arch.exists():
    dirs=sorted([p.name for p in arch.iterdir() if p.is_dir()], reverse=True)
    print("ARCHIVE_DIRS", dirs[:8])

print("===LEDGER===", flush=True)
if LEDGER.exists():
    h,n=sh16(LEDGER)
    lines=sum(1 for _ in open(LEDGER, "rb"))
    print("LEDGER", iso(LEDGER), "sha16", h, "size", n, "lines", lines, LEDGER)
    txt=LEDGER.read_text(errors="replace").splitlines()
    print("LEDGER_TAIL")
    for line in txt[-12:]:
        print(line[:2000])
else:
    print("LEDGER_ABSENT", LEDGER)

print("===DRIVER_LOCK===", flush=True)
# also search common publish dirs
lock_hits=[]
for base in [PUB, WORK, HOME/"Desktop/AGNG2", HOME/"Desktop/grokbot_publish_20261109"]:
    if not base.exists(): continue
    for p in base.rglob("DRIVER.lock"):
        lock_hits.append(p)
if not lock_hits:
    print("DRIVER.lock absent in known trees")
for p in lock_hits[:8]:
    print(p, "PRESENT")
    try:
        print(p.read_text()[:800])
        h,n=sh16(p)
        print("  ", iso(p), "sha16", h, "size", n)
    except Exception as e:
        print("readerr", e)

print("===PACED_PIDS===", flush=True)
out,_,_=run("ps aux | grep -E 'agng_vid_paced_run|produce_v6' | grep -v grep")
print(out[:4000] if out else "none")
out2,_,_=run("ps -p 34971,48067,54584,85800 -o pid=,etime=,lstart=,pcpu=,command=")
print("ps_known")
print(out2)

print("===SERIAL===", flush=True)
out,_,rc=run("ps -p 85800 -o pid=,etime=,lstart=,pcpu=,command=")
print("ps85800 rc", rc)
print(out)
if WORK.exists():
    for name in ["RUNNER.MAINTENANCE.json","PRIVACY.ACTIVATION.json","PRIVACY.REVIEW.json","PRIVACY.QUARANTINE.json","OWNER_CLEARANCE.json","OWNER_ORDER.20261110T1642.json"]:
        p=WORK/name
        if p.exists():
            h,n=sh16(p)
            print(name, iso(p), "sha16", h, "size", n)
        else:
            print(name, "ABSENT")
    files=sorted((p for p in WORK.iterdir() if p.is_file()), key=lambda p: p.stat().st_mtime, reverse=True)
    print("WORK_NEWEST")
    for p in files[:18]:
        print(iso(p), p.name, p.stat().st_size)
    # any logs
    for p in files:
        low=p.name.lower()
        if "log" in low or "serial" in low or "wait" in low or "maintenance" in low:
            h,n=sh16(p)
            print("WORKLOG", p.name, iso(p), "sha16", h, "size", n)
            try:
                lines=p.read_text(errors="replace").splitlines()
                print("WORKLOG_TAIL", p.name)
                for line in lines[-8:]:
                    print(line[:500])
            except Exception as e:
                print("readerr", e)

print("===PUB_NEWEST===", flush=True)
if PUB.exists():
    files=sorted((p for p in PUB.rglob("*") if p.is_file()), key=lambda p: p.stat().st_mtime, reverse=True)
    for p in files[:20]:
        try:
            print(iso(p), p.relative_to(PUB), p.stat().st_size)
        except Exception:
            print(iso(p), p, p.stat().st_size)

for p in [
    PUB / "agng_vid_paced_run.log",
    HOME / "Desktop/AGNG2/AGNG ENGAGEMENT/agng_vid_paced_run.log",
]:
    if p.exists():
        print("PACEDLOG", iso(p), p, p.stat().st_size)
        try:
            lines=p.read_text(errors="replace").splitlines()
            print("PACEDLOG_TAIL")
            for line in lines[-25:]:
                print(line[:500])
        except Exception as e:
            print("readerr", e)

print("===PRODUCE===", flush=True)
# known likely paths first to avoid huge walks if possible
known_prod = [
    HOME/"Desktop/AGNG2/AGNG ENGAGEMENT/video/PRODUCTION.STATUS.v6.json",
    HOME/"Desktop/Aphorism Reel/work/PRODUCTION.STATUS.v6.json",
    HOME/"Desktop/Aphorism Reel/PRODUCTION.STATUS.v6.json",
    GB/"state/PRODUCTION.STATUS.v6.json",
]
cands=[]
for p in known_prod:
    if p.exists():
        cands.append((p.stat().st_mtime, p))
if not cands:
    for base in [HOME/"Desktop/Aphorism Reel", GB, HOME/"Desktop/AGNG2"]:
        if not base.exists(): continue
        try:
            for p in base.rglob("PRODUCTION.STATUS.v6.json"):
                try:
                    cands.append((p.stat().st_mtime, p))
                except Exception:
                    pass
        except Exception:
            pass
cands.sort(reverse=True)
for mt,p in cands[:3]:
    h,n=sh16(p)
    print("PRODUCE", iso(p), "sha16", h, "size", n, p)
    try:
        print(p.read_text()[:1500])
    except Exception as e:
        print("readerr", e)

print("===SPARK===")
# glance newest spark markers under AGNG2 / Desktop without full deep wait if possible
spark_roots=[]
for cand in [
    HOME/"Desktop/AGNG2",
    HOME/"Desktop",
]:
    if cand.exists():
        spark_roots.append(cand)
# only search likely spark dirs
spark_dirs=[]
desk=HOME/"Desktop"
if desk.exists():
    for p in desk.iterdir():
        name=p.name
        if p.is_dir() and ("spark" in name.lower() or "AGNG Spark" in name or "MC0 RESUME" in name or name=="AGNG2"):
            spark_dirs.append(p)
# also nested known
for p in desk.glob("*Spark*"):
    spark_dirs.append(p)
for p in desk.glob("*SPARK*"):
    spark_dirs.append(p)
# AGNG2 subdirs
agng2=HOME/"Desktop/AGNG2"
if agng2.exists():
    for p in agng2.iterdir():
        if p.is_dir() and ("spark" in p.name.lower() or "MC0" in p.name or "RESUME" in p.name):
            spark_dirs.append(p)
seen=set()
uniq=[]
for p in spark_dirs:
    sp=str(p)
    if sp not in seen:
        seen.add(sp); uniq.append(p)
print("spark_dirs", [str(p) for p in uniq[:20]])
markers=[]
for base in uniq[:12]:
    try:
        for p in base.rglob("*"):
            if not p.is_file(): continue
            name=p.name
            if any(s in name for s in ["BATCH_AVAILABILITY","CONTINUATION_AFTER","CHECKPOINT_QUALITY","TURN_END_READBACK","0011640","00116"]):
                try:
                    markers.append((p.stat().st_mtime, p))
                except Exception:
                    pass
    except Exception as e:
        print("spark_walk_err", base, e)
markers.sort(reverse=True)
print("spark_markers_newest")
for mt,p in markers[:8]:
    h,n=sh16(p)
    print(iso(p), "sha16", h, "size", n, p)

print("===CIRQUE===")
cirq=[]
if desk.exists():
    for p in desk.iterdir():
        if "cirque" in p.name.lower() or "mistral-20261106" in p.name.lower():
            cirq.append(p)
    ag=desk/"AGNG2"
    if ag.exists():
        for p in ag.iterdir():
            if "cirque" in p.name.lower():
                cirq.append(p)
if cirq:
    for p in cirq:
        try:
            print("CIRQUE", p, iso(p) if p.exists() else "?", "dir" if p.is_dir() else "file")
        except Exception as e:
            print("cirque_err", e)
else:
    print("cirque_not_listed_at_Desktop_or_AGNG2_top")

print("DONE", datetime.now().astimezone().isoformat(), flush=True)
