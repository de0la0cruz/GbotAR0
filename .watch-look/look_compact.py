#!/usr/bin/env python3
import hashlib, json, os, subprocess, time
from pathlib import Path
from collections import Counter

home = Path.home()

def run(args, timeout=60):
    try:
        r = subprocess.run(args, capture_output=True, text=True, timeout=timeout)
        out = (r.stdout or "").rstrip()
        err = (r.stderr or "").rstrip()
        if r.returncode != 0 and not out:
            return err or f"exit {r.returncode}"
        return out
    except Exception as e:
        return f"ERR {type(e).__name__}: {e}"

def scutil(key):
    r = subprocess.run(["scutil", "--get", key], capture_output=True, text=True)
    val = (r.stdout or r.stderr or "").strip()
    return val if r.returncode == 0 else "not set"

def sha16(p: Path):
    h = hashlib.sha256(p.read_bytes()).hexdigest()
    return h[:16], p.stat().st_size

def ls_lT(p: Path):
    if not p.exists():
        return "MISSING"
    return run(["ls", "-lT", str(p)])

def newest_files(root: Path, n=8):
    if not root.is_dir():
        return ["NO DIR " + str(root)]
    files = []
    for dirpath, dirnames, filenames in os.walk(root):
        # skip huge caches
        dirnames[:] = [d for d in dirnames if d not in {".git", "node_modules", "graphify-out"}]
        for name in filenames:
            fp = Path(dirpath) / name
            try:
                st = fp.stat()
            except OSError:
                continue
            files.append((st.st_mtime, st.st_size, str(fp)))
    files.sort(reverse=True)
    out = []
    for mt, size, fp in files[:n]:
        out.append(f"{time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(mt))} {size} {fp}")
    return out

def ps_pid(pid):
    r = subprocess.run(["ps", "-p", str(pid), "-o", "pid=,etime=,pcpu=,command="], capture_output=True, text=True)
    s = (r.stdout or "").strip()
    return s if s else "MISSING"

now = run(["date", "+%Y-%m-%d %H:%M:%S %Z"])

# HOST
host = {
    "date": now,
    "hostname": run(["hostname"]),
    "LocalHostName": scutil("LocalHostName"),
    "ComputerName": scutil("ComputerName"),
    "HostName": scutil("HostName"),
}

# AGENTASTIC
pri = home / "Library/Application Support/Agentastic.dev/instances/primary.json"
ag_root = home / "Library/Application Support/Agentastic.dev"
recent20 = 0
if ag_root.is_dir():
    cutoff = time.time() - 20 * 60
    for dirpath, _, filenames in os.walk(ag_root):
        for name in filenames:
            fp = Path(dirpath) / name
            try:
                if fp.stat().st_mtime >= cutoff:
                    recent20 += 1
            except OSError:
                pass
pgrep = run(["pgrep", "-lf", "Agentastic"])
pgrep_count = 0 if not pgrep or pgrep.startswith("ERR") or pgrep.startswith("exit") else len([l for l in pgrep.splitlines() if l.strip()])
pri_info = None
if pri.exists():
    s16, sz = sha16(pri)
    try:
        body = json.loads(pri.read_text())
    except Exception:
        body = pri.read_text()[:200]
    pri_info = {
        "ls": ls_lT(pri),
        "sha16": s16,
        "size": sz,
        "body": body,
    }

# RECEIPTS / CAPSULE / IR / INBOX-OUTBOX
R = home / "Desktop/GbotAR0/receipts"
CAP = home / "Desktop/GbotAR0/state/ir/messages/IR.C0.20261012T152046Z.AGNG_PI_BIND.json"
IR = home / "Desktop/GbotAR0/state/ir/messages"
IO = home / "Desktop/GbotAR0/inbox-outbox"
LAT = home / "Desktop/GbotAR0/state/inbox/LATEST.json"
RR = home / "Desktop/GbotAR0/state/router/receipts"
WT = home / "Desktop/openai-codex-execution-prompt-ag-ng-2"
GB = home / "Desktop/GbotAR0"

capsule = None
if CAP.exists():
    s16, sz = sha16(CAP)
    capsule = {"ls": ls_lT(CAP), "sha16": s16, "size": sz, "path": str(CAP)}

from_files = {}
for name in ("FROM_GROK_BOT.txt", "FROM_CURSOR.txt"):
    p = IO / name
    if p.exists():
        s16, sz = sha16(p)
        from_files[name] = {"ls": ls_lT(p), "sha16": s16, "size": sz}

inbox = None
if LAT.exists():
    s16, sz = sha16(LAT)
    st = LAT.stat()
    keys = ["measured_at","incoming_fresh_24h_total","owner_inject_ready_total","ready_total","sha16","file_sha16","semantic_digest16","observation_digest16"]
    try:
        d = json.loads(LAT.read_text())
        scalars = {k: d[k] for k in keys if k in d}
        if "totals" in d:
            scalars["totals"] = d["totals"]
        scalars["top_keys"] = list(d.keys())[:40]
    except Exception as e:
        scalars = {"error": str(e)}
    inbox = {
        "ls": ls_lT(LAT),
        "file_sha16": s16,
        "size": sz,
        "mtime": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(st.st_mtime)),
        "scalars": scalars,
    }

# USER BRIDGE (bounded names only, maxdepth 5, skip heavy dirs)
bridge_hits = []
skip = {".git", "node_modules", "graphify-out", ".context"}
needles = ("read_from_cursor", "read_cursor_ping", "ping_cursor", "user-bridge", "user_bridge")
for root in (GB, WT):
    if not root.exists():
        continue
    for dirpath, dirnames, filenames in os.walk(root):
        rel = Path(dirpath).relative_to(root)
        if len(rel.parts) >= 5:
            dirnames[:] = []
            continue
        dirnames[:] = [d for d in dirnames if d not in skip]
        for name in dirnames + filenames:
            low = name.lower()
            if any(n in low for n in needles):
                bridge_hits.append(str(Path(dirpath) / name))
        if len(bridge_hits) >= 40:
            break
    if len(bridge_hits) >= 40:
        break

# WORKTREE compact
worktree = {"path": str(WT), "exists": WT.is_dir()}
if WT.is_dir():
    def git(*args, timeout=90):
        r = subprocess.run(["git", *args], cwd=str(WT), capture_output=True, text=True, timeout=timeout)
        return (r.stdout or "").rstrip(), (r.stderr or "").rstrip(), r.returncode
    branch, _, _ = git("rev-parse", "--abbrev-ref", "HEAD")
    head, _, _ = git("log", "-1", "--format=%h %ci %s")
    last5, _, _ = git("log", "-5", "--format=%h %ci %s")
    lr, lrerr, _ = git("rev-list", "--left-right", "--count", "origin/cursor/agng3z-c0-g0-reoffer-claim-plan-8765...HEAD")
    # porcelain counts only — never dump 7k paths
    porc, perr, _ = git("status", "--porcelain", timeout=120)
    lines = [l for l in porc.splitlines() if l.strip()]
    codes = Counter((l[:2] if len(l) >= 2 else l) for l in lines)
    changed = []
    untracked_samples = []
    for l in lines:
        code = l[:2]
        path = l[3:] if len(l) > 3 else l
        if code.strip() and not code.startswith("?"):
            changed.append(l)
        elif code.startswith("?"):
            if "graphify-out" not in path:
                if len(untracked_samples) < 12:
                    untracked_samples.append(path)
    graphify = sum(1 for l in lines if "graphify-out" in l)
    worktree.update({
        "branch": branch,
        "head": head,
        "last5": last5.splitlines(),
        "left_right": lr or lrerr,
        "dirty_total": len(lines),
        "dirty_codes": dict(codes),
        "changed": changed[:40],
        "untracked_non_graphify_samples": untracked_samples,
        "graphify_out_count": graphify,
        "status_err": perr[:300] if perr else "",
    })

# SPARK pause files (compact existence/sha only; no large bodies)
spark = {}
for p in [
    home / "Desktop/Aphorism Reel/work/SPARK.POSTER.PAUSE.json",
    home / "Desktop/Aphorism Reel/work/RUNNER.MAINTENANCE.json",
    home / "Desktop/Aphorism Reel/work/PRIVACY.ACTIVATION.json",
    home / "Desktop/Aphorism Reel/work/OWNER_ORDER.20261110T1642.json",
]:
    if p.exists():
        s16, sz = sha16(p)
        st = p.stat()
        spark[p.name] = {
            "sha16": s16,
            "size": sz,
            "mtime": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(st.st_mtime)),
        }
    else:
        spark[p.name] = "MISSING"

out = {
    "host": host,
    "agentastic": {
        "pid659": ps_pid(659),
        "pid768": ps_pid(768),
        "pgrep_count": pgrep_count,
        "pgrep": (pgrep or "")[:400],
        "primary": pri_info,
        "recent_20m_count": recent20,
    },
    "receipts_dir_top": run(["bash", "-lc", f"ls -ltT {R} 2>/dev/null | head -12"]),
    "receipts_newest": newest_files(R, 12),
    "capsule": capsule,
    "ir_newest": newest_files(IR, 8),
    "inbox_outbox_top": run(["bash", "-lc", f"ls -ltT {IO} 2>/dev/null | head -12"]),
    "inbox_outbox_newest": newest_files(IO, 10),
    "from_files": from_files,
    "bridge_hits": bridge_hits,
    "worktree": worktree,
    "inbox": inbox,
    "router_newest": newest_files(RR, 8),
    "spark": spark,
    "done": run(["date", "+%Y-%m-%d %H:%M:%S %Z"]),
}

dest = Path("/tmp/capp0-cursor-look-compact.json")
dest.write_text(json.dumps(out, indent=2) + "\n")
# compact print for the tool result — keep small
summary = {
    "host": host,
    "agentastic": {
        "pid659": out["agentastic"]["pid659"],
        "pid768": out["agentastic"]["pid768"],
        "pgrep_count": pgrep_count,
        "recent_20m_count": recent20,
        "primary_sha16": (pri_info or {}).get("sha16"),
        "primary_body": (pri_info or {}).get("body"),
        "primary_ls": (pri_info or {}).get("ls"),
    },
    "receipts_newest": out["receipts_newest"][:8],
    "capsule": capsule,
    "ir_newest": out["ir_newest"][:5],
    "from_files": from_files,
    "inbox_outbox_newest": out["inbox_outbox_newest"][:6],
    "bridge_hits_n": len(bridge_hits),
    "bridge_hits": bridge_hits[:10],
    "worktree": {
        "branch": worktree.get("branch"),
        "head": worktree.get("head"),
        "last5": worktree.get("last5"),
        "left_right": worktree.get("left_right"),
        "dirty_total": worktree.get("dirty_total"),
        "dirty_codes": worktree.get("dirty_codes"),
        "changed": worktree.get("changed"),
        "untracked_non_graphify_samples": worktree.get("untracked_non_graphify_samples"),
        "graphify_out_count": worktree.get("graphify_out_count"),
    },
    "inbox": inbox,
    "router_newest": out["router_newest"][:8],
    "spark": spark,
    "done": out["done"],
    "wrote": str(dest),
    "bytes": dest.stat().st_size,
}
print(json.dumps(summary, indent=2))
