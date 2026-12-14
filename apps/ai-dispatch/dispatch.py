#!/usr/bin/env python3
"""
ai-dispatch - tiered task router for the GbotAR0 backend.

Division of labour:
  * LOCAL tier  -> Ollama on this host. Easy, repetitive, high-volume work.
  * CLAUDE tier -> left for Claude. Critical, high-level, irreversible work.

Routing is deterministic and auditable: a pattern table decides the tier, and
the local model is never asked to classify its own eligibility. Anything that
does not clearly match the repetitive table escalates to Claude (fail-safe:
ambiguity goes UP a tier, never down).

Every completed task is notified to the backend bridge feed and appended
write-forward to its own hash chain (ai-dispatch-ledger-1).

Usage:
  dispatch.py submit --kind summarize --text "..."   [--origin chat-1]
  dispatch.py route  --text "..."                    # dry-run the router
  dispatch.py worker --name chat-1                   # one terminal per worker
  dispatch.py status
  dispatch.py verify
"""
import fcntl
import hashlib
import json
import os
import socket
import sys
import time
import urllib.request
import uuid
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))
CONFIG = os.path.join(ROOT, "dispatch.json")
CHAIN = os.path.join(ROOT, "ledger", "ai-dispatch-chain.jsonl")
LOCK = os.path.join(ROOT, "state", "dispatch.lock")
LOG = os.path.join(ROOT, "logs", "dispatch.log")
Q = os.path.join(ROOT, "queue")
PENDING = os.path.join(Q, "pending")
ACTIVE = os.path.join(Q, "active")
DONE = os.path.join(Q, "done")
FAILED = os.path.join(Q, "failed")
ESCALATED = os.path.join(Q, "escalated")

GENESIS = "0" * 64

# ---- deterministic routing table -------------------------------------------
# Repetitive work the local model handles well. Matched on task kind first,
# then on the text.
LOCAL_KINDS = {
    "summarize", "classify", "extract", "label", "tag", "triage", "dedupe",
    "rename", "reformat", "json_fix", "regex", "translate_short", "keywords",
    "titlecase", "spellcheck", "sentiment", "shorten", "bullets", "transcribe_clean",
}

# Work that must stay with Claude regardless of anything else. Checked FIRST,
# so a "summarize" task about credentials still escalates.
CLAUDE_SIGNALS = (
    "architecture", "architect", "security", "vulnerab", "exploit", "credential",
    "secret", "token", "password", "api key", "api_key", "private key",
    "migration", "migrate", "refactor", "redesign", "deploy", "release",
    "publish", "delete", "destroy", "drop table", "force push", "rebase",
    "gate-a", "gate-b", "gate a", "gate b", "custody", "ledger seal", "owner gate",
    "d2ecff", "successor", "admission", "convivio",
    "legal", "contract", "financial", "payment", "invoice", "tax",
    "irreversible", "production", "prod ", "rollback", "incident",
)


def now_iso():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def log(msg):
    try:
        with open(LOG, "a") as f:
            f.write("%s %s\n" % (now_iso(), msg))
    except Exception:
        pass


def cfg():
    with open(CONFIG) as f:
        return json.load(f)


def ensure_dirs():
    for d in (PENDING, ACTIVE, DONE, FAILED, ESCALATED,
              os.path.join(ROOT, "ledger"), os.path.join(ROOT, "state"),
              os.path.join(ROOT, "logs")):
        os.makedirs(d, exist_ok=True)


# ---- router -----------------------------------------------------------------
def route(kind, text):
    """Return (tier, reason). Fail-safe: anything unclear goes to Claude."""
    hay = ("%s %s" % (kind or "", text or "")).lower()
    for sig in CLAUDE_SIGNALS:
        if sig in hay:
            return "claude", "matched critical signal %r" % sig
    k = (kind or "").strip().lower()
    if k in LOCAL_KINDS:
        if len(text or "") > 8000:
            return "claude", "payload %d chars exceeds local context budget" % len(text)
        return "local", "kind %r is repetitive work" % k
    return "claude", "kind %r not in the repetitive table (fail-safe escalation)" % k


# ---- hash chain -------------------------------------------------------------
def chain_tip():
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


def entry_hash(e):
    body = {k: v for k, v in e.items() if k != "hash"}
    return hashlib.sha256(
        json.dumps(body, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def append_chain(entries, feed):
    if not entries:
        return 0
    with open(LOCK, "a+") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        try:
            h, prev = chain_tip()
            with open(CHAIN, "a") as cf, open(feed, "a") as bf:
                for e in entries:
                    h += 1
                    e["height"] = h
                    e["prev_hash"] = prev
                    e["hash"] = entry_hash(e)
                    prev = e["hash"]
                    cf.write(json.dumps(e, sort_keys=True) + "\n")
                    bf.write(json.dumps({
                        "actionId": e["task_id"],
                        "chain_id": e["chain_id"],
                        "dispatch_height": e["height"],
                        "dispatch_hash": e["hash"],
                        "host": e["host"],
                        "timestamp": e["timestamp"],
                        "tier": e["tier"],
                        "routed_to": e["routed_to"],
                        "route_reason": e["route_reason"],
                        "kind": e["kind"],
                        "worker": e["worker"],
                        "status": e["status"],
                        "model": e.get("model"),
                        "latency_ms": e.get("latency_ms"),
                        "attribution_tag": ("LOCAL_LLM_OFFLOAD" if e["tier"] == "local"
                                            else "ESCALATED_TO_PAID_THIRD_PARTY"),
                        "summary": (e.get("result") or "")[:200],
                    }, sort_keys=True) + "\n")
                cf.flush(); os.fsync(cf.fileno())
                bf.flush(); os.fsync(bf.fileno())
            return len(entries)
        finally:
            fcntl.flock(lk, fcntl.LOCK_UN)


# ---- ollama -----------------------------------------------------------------
def run_local(o, kind, text):
    """Run one repetitive task on the local model."""
    instruction = {
        "summarize": "Summarize the text in at most 3 sentences.",
        "classify": "Classify the text. Reply with one short label only.",
        "extract": "Extract the key facts as a short bullet list.",
        "label": "Give 3 short labels for the text, comma separated.",
        "tag": "Give 3 short tags, comma separated.",
        "triage": "Reply with one of: urgent, normal, low. Then a 6-word reason.",
        "keywords": "List 5 keywords, comma separated.",
        "bullets": "Rewrite as at most 5 short bullets.",
        "shorten": "Rewrite more concisely, keeping all facts.",
        "sentiment": "Reply with one word: positive, negative or neutral.",
        "spellcheck": "Return the text with spelling and grammar corrected only.",
        "titlecase": "Return the text in Title Case only.",
        "reformat": "Reformat cleanly. Return only the reformatted text.",
        "json_fix": "Return only valid JSON for this content.",
        "dedupe": "Remove duplicate lines. Return the deduplicated list only.",
        "transcribe_clean": "Clean up filler words and false starts. Keep wording.",
    }.get((kind or "").lower(), "Do the task described. Be brief and factual.")

    prompt = "%s\n\nText:\n%s\n" % (instruction, (text or "")[:6000])
    t0 = time.time()
    # /api/chat with think=false is required, not cosmetic: granite4.2 and
    # bonsai-2 advertise a "thinking" capability and spend the whole
    # num_predict budget on hidden reasoning, returning an EMPTY content field.
    # Measured: granite4.2:3b 6.7s/empty with thinking on, 0.9s/14 tokens with
    # it off. qwen2.5 has no thinking capability and ignores the flag.
    req = urllib.request.Request(
        o["endpoint"].rstrip("/") + "/api/chat",
        data=json.dumps({
            "model": o["model"],
            "messages": [{"role": "user", "content": prompt}],
            "stream": False,
            "think": o.get("think", False),
            "keep_alive": o.get("keep_alive", "20m"),
            "options": {"num_predict": o.get("num_predict", 220), "temperature": 0.2},
        }).encode(),
        headers={"Content-Type": "application/json"})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=o.get("timeout_s", 300)))
    except Exception as ex:
        return None, "%s: %s" % (type(ex).__name__, ex), int((time.time() - t0) * 1000)
    ms = int((time.time() - t0) * 1000)
    if "error" in r:
        return None, str(r["error"])[:300], ms
    content = ((r.get("message") or {}).get("content") or "").strip()
    if not content:
        thinking = ((r.get("message") or {}).get("thinking") or "").strip()
        if thinking:
            return None, ("model returned only hidden reasoning and no content; "
                          "raise num_predict or keep think=false"), ms
        return None, "model returned empty content (eval_count=%s)" % r.get("eval_count"), ms
    return content, None, ms


# ---- queue ------------------------------------------------------------------
def submit(kind, text, origin):
    ensure_dirs()
    tid = "task-%s-%s" % (datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S"),
                          uuid.uuid4().hex[:8])
    tier, reason = route(kind, text)
    task = {
        "task_id": tid,
        "kind": kind,
        "text": text,
        "origin": origin or "cli",
        "created": now_iso(),
        "tier": tier,
        "route_reason": reason,
    }
    target = PENDING if tier == "local" else ESCALATED
    path = os.path.join(target, tid + ".json")
    with open(path, "w") as f:
        json.dump(task, f, indent=1, sort_keys=True)
    return task, path


def claim_one(worker):
    """Atomically claim a pending task; os.rename cannot be won by two workers."""
    try:
        names = sorted(os.listdir(PENDING))
    except FileNotFoundError:
        return None
    for n in names:
        if not n.endswith(".json"):
            continue
        src = os.path.join(PENDING, n)
        dst = os.path.join(ACTIVE, "%s__%s" % (worker, n))
        try:
            os.rename(src, dst)
        except OSError:
            continue  # another worker took it
        try:
            with open(dst) as f:
                return json.load(f), dst
        except Exception:
            return None
    return None


def cmd_worker(c, name, max_tasks=0):
    ensure_dirs()
    o = c["ollama"]
    feed = c["backend_notify"]["bridge_feed"]
    idle = c.get("worker", {}).get("idle_sleep_s", 3)
    print("[%s] ai-dispatch worker up | model=%s | tier=LOCAL" % (name, o["model"]))
    print("[%s] watching %s" % (name, PENDING))
    sys.stdout.flush()
    n_done = 0
    while True:
        got = claim_one(name)
        if not got:
            time.sleep(idle)
            continue
        task, apath = got
        tid = task["task_id"]
        print("\n[%s] >> %s  kind=%s  (%s)" % (name, tid, task.get("kind"), task.get("route_reason")))
        sys.stdout.flush()
        out, err, ms = run_local(o, task.get("kind"), task.get("text"))
        status = "done" if out is not None else "failed"
        entry = {
            "chain_id": c["chain_id"],
            "schema": "gbotar0.ai-dispatch.entry/v1",
            "entry_type": "task_dispatch",
            "host": c.get("host") or socket.gethostname(),
            "timestamp": now_iso(),
            "task_id": tid,
            "kind": task.get("kind"),
            "origin": task.get("origin"),
            "worker": name,
            "tier": "local",
            "routed_to": o["model"],
            "route_reason": task.get("route_reason"),
            "status": status,
            "model": o["model"],
            "latency_ms": ms,
            "result": (out or "")[:1500],
            "error": err,
        }
        append_chain([entry], feed)
        task["result"] = out
        task["error"] = err
        task["latency_ms"] = ms
        task["completed"] = now_iso()
        dest = os.path.join(DONE if status == "done" else FAILED, tid + ".json")
        with open(dest, "w") as f:
            json.dump(task, f, indent=1, sort_keys=True)
        try:
            os.remove(apath)
        except OSError:
            pass
        n_done += 1
        if out is not None:
            print("[%s] << %s  %dms  %s" % (name, status, ms, out[:220].replace("\n", " ")))
        else:
            print("[%s] << FAILED %dms  %s" % (name, ms, err))
        print("[%s] total handled: %d" % (name, n_done))
        sys.stdout.flush()
        if max_tasks and n_done >= max_tasks:
            print("[%s] reached --max %d, exiting" % (name, max_tasks))
            return


def cmd_status(c):
    ensure_dirs()
    def n(d):
        try:
            return len([x for x in os.listdir(d) if x.endswith(".json")])
        except FileNotFoundError:
            return 0
    h, tip = chain_tip()
    o = c["ollama"]
    print("ai-dispatch status")
    print("  host          : %s" % (c.get("host") or socket.gethostname()))
    print("  local model   : %s   (LOCAL tier)" % o["model"])
    print("  claude tier   : critical / high-level / irreversible -> escalated/")
    print("  chain         : %s  height=%d  tip=%s" % (c["chain_id"], h, tip[:16]))
    print("  bridge feed   : %s" % c["backend_notify"]["bridge_feed"])
    print("  queue pending : %d" % n(PENDING))
    print("  queue active  : %d" % n(ACTIVE))
    print("  queue done    : %d" % n(DONE))
    print("  queue failed  : %d" % n(FAILED))
    print("  escalated     : %d  (waiting for Claude)" % n(ESCALATED))


def cmd_verify():
    if not os.path.exists(CHAIN):
        print("chain absent")
        return 0
    prev = GENESIS
    bad = 0
    n = 0
    with open(CHAIN) as f:
        for i, ln in enumerate(f, 1):
            if not ln.strip():
                continue
            d = json.loads(ln)
            if d.get("prev_hash") != prev or entry_hash(d) != d.get("hash"):
                bad += 1
            prev = d.get("hash")
            n += 1
    print("verified %d entries; %d problem(s)" % (n, bad))
    return 1 if bad else 0


def main():
    a = sys.argv[1:]
    cmd = a[0] if a else "status"

    def opt(flag, default=None):
        return a[a.index(flag) + 1] if flag in a and len(a) > a.index(flag) + 1 else default

    ensure_dirs()
    c = cfg()

    if cmd == "status":
        cmd_status(c); return 0
    if cmd == "verify":
        return cmd_verify()
    if cmd == "route":
        t, r = route(opt("--kind", ""), opt("--text", ""))
        print("tier=%s  reason=%s" % (t, r)); return 0
    if cmd == "submit":
        task, path = submit(opt("--kind", ""), opt("--text", ""), opt("--origin"))
        print("%s  tier=%s  -> %s" % (task["task_id"], task["tier"], path))
        print("  reason: %s" % task["route_reason"]); return 0
    if cmd == "worker":
        cmd_worker(c, opt("--name", "worker-1"), int(opt("--max", "0") or 0)); return 0
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main())
