#!/usr/bin/env python3
"""Root anchor for per-app Cosmos ledgers.

Reads the tip (last entry) of every app chain, builds a Merkle root over the
tips, and appends ONE entry to a separate hash-chained file, anchors.jsonl.

Safety: app chains are opened read-only and never modified. The existing root
ledger (cosmos-ledger.jsonl) is not touched. Output is append-only.

  anchor.py status            show what would be anchored (writes nothing)
  anchor.py anchor            append one anchor entry + a leaves snapshot
  anchor.py verify            check anchors.jsonl chain and that anchored tips
                              are still present in their app chains
"""
import hashlib, json, os, sys, time
from pathlib import Path

HOME = Path.home()
DESK = HOME / "Desktop"
HERE = Path(__file__).resolve().parent
LEDGER = HERE / "anchors.jsonl"
SNAPS = HERE / "snapshots"
NAMES = {"cosmos_chain.jsonl", "ai-notary-chain.jsonl"}
ROOTS = [
    DESK / "GbotAR0" / "apps",
    DESK / "Chaucer" / "Apps",
    DESK / "Edgar's AI Apps" / "bot-repos",
    DESK / "bot-repos",
    DESK / "voice-memo-bot",
    DESK / "Edgar's AI Apps" / "voice-memo-bot",
]


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode()).hexdigest()


def find_chains():
    seen, out = set(), []
    for root in ROOTS:
        if not root.exists():
            continue
        for dp, dn, fn in os.walk(root):
            dn[:] = [d for d in dn if d not in ("node_modules", ".git")]
            for f in fn:
                if f in NAMES:
                    p = Path(dp) / f
                    rp = os.path.realpath(p)
                    if rp not in seen:
                        seen.add(rp)
                        out.append(p)
    return sorted(out)


def tail_line(p):
    with open(p, "rb") as fh:
        fh.seek(0, 2)
        size = fh.tell()
        block, data = 8192, b""
        while size > 0 and data.count(b"\n") < 3:
            step = min(block, size)
            size -= step
            fh.seek(size)
            data = fh.read(step) + data
            block *= 2
        lines = [l for l in data.split(b"\n") if l.strip()]
        return lines[-1] if lines else b""


def leaf_for(p):
    raw = tail_line(p)
    rec = {"path": str(p).replace(str(HOME), "~"), "bytes": p.stat().st_size}
    try:
        j = json.loads(raw)
        rec["chain_id"] = j.get("chain_id") or j.get("ledger_id") or ""
        rec["height"] = j.get("height")
        rec["tip_hash"] = j.get("hash") or sha(raw)
        rec["tip_time"] = j.get("timestamp") or j.get("event_timestamp") or ""
    except Exception:
        rec.update(chain_id="", height=None, tip_hash=sha(raw), tip_time="", note="tip not JSON; hashed raw line")
    rec["leaf"] = sha(json.dumps({k: rec[k] for k in ("path", "chain_id", "height", "tip_hash")}, sort_keys=True))
    return rec


def merkle(leaves):
    level = sorted(leaves)
    if not level:
        return sha("EMPTY")
    while len(level) > 1:
        if len(level) % 2:
            level.append(level[-1])
        level = [sha(level[i] + level[i + 1]) for i in range(0, len(level), 2)]
    return level[0]


def last_anchor():
    if not LEDGER.exists():
        return None
    raw = tail_line(LEDGER)
    return json.loads(raw) if raw else None


def cmd_status():
    leaves = [leaf_for(p) for p in find_chains()]
    total = sum(l["bytes"] for l in leaves)
    print(f"chains found: {len(leaves)}  total bytes: {total:,}")
    for l in sorted(leaves, key=lambda x: -x["bytes"])[:8]:
        print(f"  {l['bytes']:>12,}  h={l['height']}  {l['tip_time']}  {l['path']}")
    print("merkle root:", merkle([l["leaf"] for l in leaves]))
    la = last_anchor()
    print("last anchor:", (la["seq"], la["ts"], la["root"][:16]) if la else "none yet")


def cmd_anchor():
    leaves = [leaf_for(p) for p in find_chains()]
    root = merkle([l["leaf"] for l in leaves])
    prev = last_anchor()
    ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    seq = (prev["seq"] + 1) if prev else 0
    prev_hash = prev["hash"] if prev else "GENESIS"
    SNAPS.mkdir(exist_ok=True)
    snap_name = f"anchor-{seq:05d}.json"
    snap = {"seq": seq, "ts": ts, "root": root, "leaves": leaves}
    (SNAPS / snap_name).write_text(json.dumps(snap, indent=1, sort_keys=True))
    entry = {"schema": "cosmos.root-anchor/v1", "seq": seq, "ts": ts, "root": root,
             "leaf_count": len(leaves), "snapshot": f"snapshots/{snap_name}",
             "prev_hash": prev_hash}
    entry["hash"] = sha(f"{prev_hash}|{ts}|{root}|{len(leaves)}")
    with open(LEDGER, "a") as fh:
        fh.write(json.dumps(entry, sort_keys=True) + "\n")
    print(f"anchored seq={seq} leaves={len(leaves)} root={root}")


def tip_present(path, tip):
    p = Path(path.replace("~", str(HOME), 1))
    if not p.exists():
        return False
    needle = tip.encode()
    with open(p, "rb") as fh:
        tail = b""
        while True:
            chunk = fh.read(1 << 20)
            if not chunk:
                return False
            if needle in tail + chunk:
                return True
            tail = chunk[-len(needle):]


def cmd_verify():
    if not LEDGER.exists():
        print("no anchors yet")
        return
    prev, ok = "GENESIS", True
    entries = [json.loads(l) for l in open(LEDGER) if l.strip()]
    for e in entries:
        exp = sha(f"{prev}|{e['ts']}|{e['root']}|{e['leaf_count']}")
        if e["prev_hash"] != prev or e["hash"] != exp:
            print(f"BROKEN anchor chain at seq {e['seq']}")
            ok = False
        prev = e["hash"]
    print(f"anchor chain: {'VALID' if ok else 'INVALID'} ({len(entries)} entries)")
    snap = json.loads((HERE / entries[-1]["snapshot"]).read_text())
    if merkle([l["leaf"] for l in snap["leaves"]]) != snap["root"]:
        print("snapshot root mismatch")
        ok = False
    missing = [l["path"] for l in snap["leaves"] if not tip_present(l["path"], l["tip_hash"])]
    print(f"latest snapshot tips still present: {len(snap['leaves']) - len(missing)}/{len(snap['leaves'])}")
    for m in missing:
        print("  MISSING (chain rewritten, moved or removed?):", m)
    sys.exit(0 if ok and not missing else 1)


if __name__ == "__main__":
    {"status": cmd_status, "anchor": cmd_anchor, "verify": cmd_verify}.get(
        sys.argv[1] if len(sys.argv) > 1 else "status", cmd_status)()
