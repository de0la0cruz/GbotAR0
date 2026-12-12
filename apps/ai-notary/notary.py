#!/usr/bin/env python3
"""
ai-notary - backend notarizer for non-local (paid third-party) AI activity.

Watches every action taken by third-party AI CLIs on this host (Claude Code,
Codex, Grok), attributes it as PAID / NON-LOCAL, runs it through Ollama for a
local classification pass, and appends the result write-forward to its OWN
hash-chained ledger (ai-notary-ledger-1).

Guardrails (GbotAR0 SOP):
  * write-forward only; never rewrites or deletes ledger entries
  * never writes to or forks claude-bridge-ledger-1
  * never reads or touches AG_NG_GITHUB_TOKEN

Usage:
  notary.py status                 show wiring, chain tip, model tiers
  notary.py backfill [--limit N] [--enrich N]
  notary.py once [--enrich]
  notary.py run                    daemon loop (launchd entrypoint)
  notary.py verify                 re-verify the hash chain
"""
import fcntl
import glob
import hashlib
import json
import os
import socket
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))
CONFIG = os.path.join(ROOT, "notary.json")
CURSORS = os.path.join(ROOT, "state", "cursors.json")
CHAIN = os.path.join(ROOT, "ledger", "ai-notary-chain.jsonl")
LOCK = os.path.join(ROOT, "state", "notary.lock")
LOG = os.path.join(ROOT, "logs", "notary.log")

GENESIS = "0" * 64


def now_iso():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def log(msg):
    line = "%s %s\n" % (now_iso(), msg)
    try:
        with open(LOG, "a") as f:
            f.write(line)
    except Exception:
        pass
    if os.environ.get("NOTARY_VERBOSE"):
        sys.stderr.write(line)


def cfg():
    with open(CONFIG) as f:
        return json.load(f)


# ---------- cursor state ----------
def load_cursors():
    try:
        with open(CURSORS) as f:
            return json.load(f)
    except Exception:
        return {}


def save_cursors(c):
    tmp = CURSORS + ".tmp"
    with open(tmp, "w") as f:
        json.dump(c, f, indent=1, sort_keys=True)
    os.replace(tmp, CURSORS)


# ---------- hash chain (append-only) ----------
def chain_tip():
    """Return (height, prev_hash) by reading only the tail of the chain."""
    if not os.path.exists(CHAIN) or os.path.getsize(CHAIN) == 0:
        return 0, GENESIS
    size = os.path.getsize(CHAIN)
    with open(CHAIN, "rb") as f:
        f.seek(max(0, size - 65536))
        tail = f.read().splitlines()
    for line in reversed(tail):
        if not line.strip():
            continue
        try:
            d = json.loads(line)
            return int(d["height"]), d["hash"]
        except Exception:
            continue
    return 0, GENESIS


def entry_hash(entry):
    body = {k: v for k, v in entry.items() if k != "hash"}
    blob = json.dumps(body, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(blob).hexdigest()


def append_entries(entries, bridge_feed):
    """Append under an exclusive lock so parallel runs cannot fork the chain."""
    if not entries:
        return 0
    with open(LOCK, "a+") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        try:
            height, prev = chain_tip()
            with open(CHAIN, "a") as cf, open(bridge_feed, "a") as bf:
                for e in entries:
                    height += 1
                    e["height"] = height
                    e["prev_hash"] = prev
                    e["hash"] = entry_hash(e)
                    prev = e["hash"]
                    cf.write(json.dumps(e, sort_keys=True) + "\n")
                    bf.write(json.dumps(bridge_summary(e), sort_keys=True) + "\n")
                cf.flush()
                os.fsync(cf.fileno())
                bf.flush()
                os.fsync(bf.fileno())
            return len(entries)
        finally:
            fcntl.flock(lk, fcntl.LOCK_UN)


def bridge_summary(e):
    """Compact row written to the existing backend bridge feed."""
    a = e["attribution"]
    n = e["notary"]
    s = e["scope"]
    tag = "PAID_THIRD_PARTY_NON_LOCAL" if a["paid_third_party"] else "LOCAL_LLM"
    return {
        "actionId": e["source_ref"]["action_id"],
        "notary_height": e["height"],
        "notary_hash": e["hash"],
        "chain_id": e["chain_id"],
        "host": e["host"],
        "timestamp": e["timestamp"],
        "provider": a["provider"],
        "surface": a["surface"],
        "attribution_tag": tag,
        "paid_third_party": a["paid_third_party"],
        "local_llm": a["local_llm"],
        "cwd": s["cwd"],
        "in_scope_folder": s["in_scope_folder"],
        "notary_model": n.get("model"),
        "notary_status": n.get("status"),
        "risk": n.get("risk"),
        "kind": n.get("kind"),
        "summary": n.get("summary") or e["source_ref"].get("raw_summary", ""),
    }


# ---------- ollama ----------
_cloud = {"checked": False, "available": False}


def ollama_post(endpoint, path, payload, timeout):
    req = urllib.request.Request(
        endpoint.rstrip("/") + path,
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())


def ollama_up(o):
    try:
        req = urllib.request.Request(o["endpoint"].rstrip("/") + "/api/version")
        with urllib.request.urlopen(req, timeout=5) as r:
            return json.loads(r.read().decode()).get("version")
    except Exception:
        return None


def cloud_available(o):
    """Probe once whether the paid Ollama cloud model answers (needs signin)."""
    if _cloud["checked"]:
        return _cloud["available"]
    _cloud["checked"] = True
    model = o.get("tier_largest_cloud")
    if not model or not o.get("prefer_cloud_when_available"):
        return False
    try:
        r = ollama_post(
            o["endpoint"],
            "/api/chat",
            {
                "model": model,
                "stream": False,
                "messages": [{"role": "user", "content": "ok"}],
                "options": {"num_predict": 1},
            },
            20,
        )
        _cloud["available"] = "error" not in r
    except Exception:
        _cloud["available"] = False
    log("cloud_probe model=%s available=%s" % (model, _cloud["available"]))
    return _cloud["available"]


PROMPT = (
    "You are a security notary for AI agent activity. Reply with ONLY one JSON "
    "object, no prose and no code fences.\n"
    "Keys: risk (low, medium or high), kind (read, write, exec, net or other), "
    "one_line (a short factual description of what happened, max 18 words, "
    "never repeat these instructions).\n"
    'Example input: provider=openai event=tool tool=Bash detail=ls -la /tmp\n'
    'Example output: {"risk":"low","kind":"exec","one_line":"Listed files in /tmp"}\n'
    "Now classify this event:\n"
)

# Deterministic risk floor. A 1.5b model measurably under-rates destructive and
# outward-facing commands (observed: `rm -rf build/` and `git push origin main`
# both scored "low"), so the LLM can only ever raise the risk, never lower it
# below what these patterns establish.
RISK_ORDER = {"unknown": -1, "low": 0, "medium": 1, "high": 2}

HIGH_PATTERNS = (
    "rm -rf", "rm -fr", "sudo ", "chmod 777", "mkfs", "dd if=", ":(){",
    "curl | sh", "curl|sh", "| sh", "|bash", "| bash", "shutdown", "reboot",
    "killall", "> /dev/sd", "git push --force", "push -f", "force-push",
    "drop table", "truncate table", "delete from",
)
MEDIUM_PATTERNS = (
    "git push", "git commit", "git reset", "git checkout", "git merge",
    "git rebase", "npm publish", "pip install", "npm install", "brew install",
    "launchctl", "defaults write", "crontab", "write", "edit", "create",
    "delete", "mv ", "cp ", "chmod", "chown", "token", "secret", "password",
    "api_key", "apikey", "credential", "ssh", "scp ", "rsync",
)
NET_PATTERNS = ("curl", "wget", "fetch", "http://", "https://", "api.", "post ")


def heuristic_risk(text):
    """Pattern-based floor for risk and a hint for kind; never uses the model."""
    t = (text or "").lower()
    risk = "low"
    for p in HIGH_PATTERNS:
        if p in t:
            risk = "high"
            break
    if risk == "low":
        for p in MEDIUM_PATTERNS:
            if p in t:
                risk = "medium"
                break
    # `kind` is derived deterministically from the tool name carried in the
    # event text; a 1.5b model guesses it wrongly (observed: a Read of
    # README.md classified "net"). Network egress wins over the tool name
    # because it is the security-relevant fact.
    kind = None
    tool = ""
    if "tool=" in t:
        tool = t.split("tool=", 1)[1].split()[0] if t.split("tool=", 1)[1].strip() else ""
    if tool in ("read", "glob", "grep", "ls", "notebookread"):
        kind = "read"
    elif tool in ("write", "edit", "notebookedit", "multiedit"):
        kind = "write"
    elif tool in ("webfetch", "websearch"):
        kind = "net"
    elif tool in ("bash", "shell", "function_call", "local_shell_call"):
        kind = "exec"
    if any(p in t for p in NET_PATTERNS):
        kind = "net"
    return risk, kind


def merge_risk(llm_risk, floor):
    """Take whichever risk is higher; the floor is authoritative as a minimum."""
    a = RISK_ORDER.get(str(llm_risk).lower(), -1)
    b = RISK_ORDER.get(floor, 0)
    return llm_risk if a >= b else floor


def pick_model(o, tier):
    if tier == "cloud":
        return o["tier_largest_cloud"]
    if tier == "deep":
        return o["tier_deep"]
    return o["tier_live"]


def enrich(o, text, tier):
    """Classify one event with Ollama. Returns (result_dict, model, latency_ms)."""
    model = pick_model(o, tier)
    t0 = time.time()
    try:
        r = ollama_post(
            o["endpoint"],
            "/api/generate",
            {
                "model": model,
                "prompt": PROMPT + text[:o.get("max_prompt_chars", 400)],
                "stream": False,
                # keep_alive holds exactly one small model resident; on 8GB this is
                # what keeps per-event latency flat instead of swapping each call.
                "keep_alive": o.get("keep_alive", "30m"),
                "options": {
                    "num_predict": o.get("num_predict", 48),
                    "temperature": 0,
                },
            },
            o.get("timeout_s", 120),
        )
    except Exception as ex:
        ms = int((time.time() - t0) * 1000)
        return (
            {"status": "deferred", "error": "%s: %s" % (type(ex).__name__, ex)},
            model,
            ms,
        )
    ms = int((time.time() - t0) * 1000)
    if "error" in r:
        return {"status": "deferred", "error": str(r["error"])[:200]}, model, ms
    raw = (r.get("response") or "").strip()
    body = raw
    if body.count("```") >= 2:
        body = body.split("```")[1]
        if body.lstrip().lower().startswith("json"):
            body = body.lstrip()[4:]
    i = body.find("{")
    j = body.rfind("}")
    parsed = {}
    if i != -1 and j > i:
        try:
            parsed = json.loads(body[i:j + 1])
        except Exception:
            parsed = {}
    floor, kind_hint = heuristic_risk(text)
    llm_risk = str(parsed.get("risk", "unknown"))[:12]
    summary = str(parsed.get("one_line", ""))[:220].strip()
    # Guard against the small model echoing the schema instead of describing.
    if (not summary) or "18 words" in summary or summary.lower().startswith("a short"):
        summary = ""
    out = {
        "status": "enriched" if parsed else "unparsed",
        "risk": merge_risk(llm_risk, floor),
        "risk_llm": llm_risk,
        "risk_floor": floor,
        "kind_source": "deterministic" if kind_hint else "llm",
        "kind": str(kind_hint or parsed.get("kind") or "unknown")[:12],
        "summary": summary,
    }
    if not parsed:
        out["raw"] = raw[:200]
    return out, model, ms


# ---------- scope ----------
def in_scope(cwd, roots):
    if not cwd:
        return False, None
    try:
        c = os.path.realpath(cwd)
    except Exception:
        c = cwd
    for r in roots:
        try:
            rr = os.path.realpath(r)
        except Exception:
            rr = r
        if c == rr or c.startswith(rr.rstrip("/") + "/"):
            return True, r
    return False, None


# ---------- tail reader ----------
def read_new_lines(path, cur):
    """Byte-offset tail that survives truncation and inode rotation."""
    try:
        st = os.stat(path)
    except OSError:
        return [], cur
    rec = cur.get(path) or {}
    if rec.get("inode") != st.st_ino:
        rec = {"inode": st.st_ino, "offset": 0}
    if st.st_size < rec.get("offset", 0):
        rec["offset"] = 0
    lines = []
    with open(path, "rb") as f:
        f.seek(rec["offset"])
        data = f.read()
    if data and not data.endswith(b"\n"):
        nl = data.rfind(b"\n")
        data = data[:nl + 1] if nl != -1 else b""
    rec["offset"] = rec["offset"] + len(data)
    for ln in data.splitlines():
        if ln.strip():
            lines.append(ln.decode("utf-8", "replace"))
    cur[path] = rec
    return lines, cur


# ---------- normalizers ----------
def norm_claude(d, path):
    return {
        "action_id": d.get("actionId") or ("claude-" + str(d.get("timestamp", ""))),
        "event": d.get("hook_event", ""),
        "tool": d.get("tool_name", ""),
        "detail": str(d.get("tool_detail", ""))[:220],
        "cwd": d.get("cwd", ""),
        "session_id": d.get("session_id", ""),
        "timestamp": d.get("timestamp", now_iso()),
        "raw_summary": str(d.get("summary", ""))[:200],
        "source_file": path,
    }


def norm_codex(d, path, meta):
    p = d.get("payload") or {}
    t = d.get("type", "")
    if t == "session_meta" and isinstance(p, dict):
        meta["cwd"] = p.get("cwd", "") or meta.get("cwd", "")
        meta["session_id"] = p.get("session_id", "") or meta.get("session_id", "")
    detail = json.dumps(p)[:220] if isinstance(p, (dict, list)) else str(p)[:220]
    return {
        "action_id": "codex-%s-%s" % (os.path.basename(path), d.get("ordinal", "")),
        "event": t,
        "tool": p.get("type", "") if isinstance(p, dict) else "",
        "detail": detail,
        "cwd": meta.get("cwd", ""),
        "session_id": meta.get("session_id", ""),
        "timestamp": d.get("timestamp", now_iso()),
        "raw_summary": "codex " + t,
        "source_file": path,
    }


def norm_grok(d, path, idx):
    slim = {k: v for k, v in d.items() if k not in ("read_write_paths",)}
    return {
        "action_id": "grok-%s-%s" % (os.path.basename(path), idx),
        "event": d.get("event_type", ""),
        "tool": d.get("profile", ""),
        "detail": json.dumps(slim)[:220],
        "cwd": d.get("workspace", ""),
        "session_id": d.get("session_id", ""),
        "timestamp": d.get("timestamp", now_iso()),
        "raw_summary": "grok " + str(d.get("event_type", "")),
        "source_file": path,
    }


def build_entry(c, src, ev, notary):
    ok, root = in_scope(ev.get("cwd"), c["scope_roots"])
    return {
        "chain_id": c["chain_id"],
        "schema": "gbotar0.ai-notary.entry/v1",
        "entry_type": "ai_action_notarization",
        "actor": "ai-notary",
        "host": c.get("host") or socket.gethostname(),
        "timestamp": now_iso(),
        "event_timestamp": ev.get("timestamp"),
        "attribution": {
            "provider": src["provider"],
            "surface": src["surface"],
            "paid_third_party": src["paid_third_party"],
            "local_llm": src["local_llm"],
            "non_local_ai": not src["local_llm"],
        },
        "scope": {
            "cwd": ev.get("cwd", ""),
            "in_scope_folder": ok,
            "scope_root_matched": root,
        },
        "source_ref": ev,
        "notary": notary,
    }


# ---------- collection ----------
def collect(c, cur, limit=None, since_epoch=None):
    """Gather new normalized events from every configured source."""
    out = []
    srcs = c["sources"]

    cc = srcs.get("claude_code")
    if cc and cc.get("kind") == "jsonl":
        lines, cur = read_new_lines(cc["path"], cur)
        for ln in lines:
            try:
                out.append((cc, norm_claude(json.loads(ln), cc["path"])))
            except Exception:
                continue

    cx = srcs.get("codex")
    if cx and cx.get("kind") == "jsonl_glob":
        include = cx.get("include_types")
        for path in sorted(glob.glob(cx["glob"])):
            if since_epoch and path not in cur:
                try:
                    if os.stat(path).st_mtime < since_epoch:
                        continue
                except OSError:
                    continue
            lines, cur = read_new_lines(path, cur)
            if not lines:
                continue
            meta = (cur.get(path) or {}).get("meta") or {}
            for ln in lines:
                try:
                    d = json.loads(ln)
                except Exception:
                    continue
                ev = norm_codex(d, path, meta)
                # session_meta is consumed for cwd/session attribution even when
                # it is not itself notarized as an action.
                if include and d.get("type") not in include:
                    continue
                out.append((cx, ev))
            cur[path]["meta"] = meta

    gk = srcs.get("grok")
    if gk and gk.get("kind") == "jsonl":
        base = (cur.get(gk["path"]) or {}).get("offset", 0)
        lines, cur = read_new_lines(gk["path"], cur)
        for n, ln in enumerate(lines):
            try:
                out.append((gk, norm_grok(json.loads(ln), gk["path"], "%s-%s" % (base, n))))
            except Exception:
                continue

    if limit:
        out = out[:limit]
    return out, cur


def process(c, events, enrich_last=0, tier=None):
    """Attribute every event; LLM-enrich only the newest `enrich_last` of them."""
    o = c["ollama"]
    if tier is None:
        tier = "cloud" if cloud_available(o) else "live"
    entries = []
    start = max(0, len(events) - enrich_last) if enrich_last else len(events)
    for idx, (src, ev) in enumerate(events):
        if idx >= start and enrich_last:
            text = "provider=%s surface=%s event=%s tool=%s cwd=%s detail=%s" % (
                src["provider"], src["surface"], ev.get("event"),
                ev.get("tool"), ev.get("cwd"), ev.get("detail") or ev.get("raw_summary"),
            )
            res, model, ms = enrich(o, text, tier)
            res["model"] = model
            res["model_tier"] = tier
            res["latency_ms"] = ms
        else:
            res = {
                "status": "structural",
                "model": None,
                "model_tier": None,
                "note": "attributed without LLM pass",
            }
        entries.append(build_entry(c, src, ev, res))
    return entries


# ---------- commands ----------
def cmd_status(c):
    o = c["ollama"]
    h, tip = chain_tip()
    ver = ollama_up(o)
    print("ai-notary status")
    print("  host              : %s" % (c.get("host") or socket.gethostname()))
    print("  chain_id          : %s" % c["chain_id"])
    print("  chain height      : %d" % h)
    print("  chain tip         : %s" % tip[:16])
    print("  chain file        : %s" % CHAIN)
    print("  bridge feed       : %s" % c["backend_notify"]["bridge_feed"])
    print("  ollama            : %s" % ("up " + ver if ver else "DOWN"))
    print("  tier_live         : %s" % o["tier_live"])
    print("  tier_deep         : %s" % o["tier_deep"])
    cloud = cloud_available(o) if ver else False
    print("  tier_largest_cloud: %s  (%s)" % (
        o["tier_largest_cloud"],
        "AVAILABLE" if cloud else "unavailable - run: ollama signin"))
    print("  scope roots       :")
    for r in c["scope_roots"]:
        print("      %s" % r)
    print("  watched sources   :")
    for k, s in c["sources"].items():
        p = s.get("path") or s.get("glob") or s.get("kind")
        n = len(glob.glob(s["glob"])) if s.get("glob") else (
            1 if s.get("path") and os.path.exists(s["path"]) else 0)
        print("      %-12s %-8s paid=%-5s local=%-5s files=%d  %s" % (
            k, s["provider"], s["paid_third_party"], s["local_llm"], n, p))


def cmd_verify(c):
    if not os.path.exists(CHAIN):
        print("chain absent - nothing to verify")
        return 0
    prev = GENESIS
    n = 0
    bad = []
    with open(CHAIN) as f:
        for i, ln in enumerate(f, 1):
            if not ln.strip():
                continue
            d = json.loads(ln)
            if d.get("prev_hash") != prev:
                bad.append((i, "prev_hash break"))
            if entry_hash(d) != d.get("hash"):
                bad.append((i, "hash mismatch"))
            prev = d.get("hash")
            n += 1
    print("verified %d entries; %d problem(s)" % (n, len(bad)))
    for b in bad[:10]:
        print("   line %d: %s" % b)
    return 1 if bad else 0


def main():
    args = sys.argv[1:]
    cmd = args[0] if args else "status"
    c = cfg()
    feed = c["backend_notify"]["bridge_feed"]

    def argint(flag, default=0):
        if flag in args:
            try:
                return int(args[args.index(flag) + 1])
            except Exception:
                return default
        return default

    if cmd == "status":
        cmd_status(c)
        return 0
    if cmd == "verify":
        return cmd_verify(c)

    if cmd == "backfill":
        cur = load_cursors()
        limit = argint("--limit") or None
        days = argint("--since-days", 0) or c.get("backfill", {}).get("window_days", 0)
        since = (time.time() - days * 86400) if days else None
        events, cur = collect(c, cur, limit=limit, since_epoch=since)
        if since:
            cutoff = datetime.fromtimestamp(since, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            kept = [(s_, e_) for (s_, e_) in events
                    if str(e_.get("timestamp", "")) >= cutoff]
            skipped = len(events) - len(kept)
            events = kept
            print("backfill window: %d days (cutoff %s); skipped %d older events"
                  % (days, cutoff, skipped))
        n_enrich = argint("--enrich", 0)
        entries = process(c, events, enrich_last=n_enrich)
        wrote = append_entries(entries, feed)
        save_cursors(cur)
        log("backfill events=%d wrote=%d enriched=%d" % (len(events), wrote, n_enrich))
        print("backfill: collected %d, wrote %d (LLM-enriched newest %d)" % (
            len(events), wrote, min(n_enrich, len(events))))
        return 0

    if cmd == "once":
        cur = load_cursors()
        events, cur = collect(c, cur)
        n = len(events) if "--enrich" in args else 0
        entries = process(c, events, enrich_last=n)
        wrote = append_entries(entries, feed)
        save_cursors(cur)
        print("once: collected %d, wrote %d" % (len(events), wrote))
        return 0

    if cmd == "run":
        interval = argint("--interval", 0) or 10
        log("daemon start interval=%ds pid=%d" % (interval, os.getpid()))
        while True:
            try:
                cur = load_cursors()
                events, cur = collect(c, cur)
                if events:
                    entries = process(c, events, enrich_last=len(events))
                    wrote = append_entries(entries, feed)
                    save_cursors(cur)
                    log("cycle events=%d wrote=%d" % (len(events), wrote))
                else:
                    save_cursors(cur)
            except Exception as ex:
                log("cycle ERROR %s: %s" % (type(ex).__name__, ex))
            time.sleep(interval)

    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
