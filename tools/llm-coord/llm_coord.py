#!/usr/bin/python3
"""llm-coord: always-on, READ-ONLY coordination loop for Edgar's local LLM mesh.

Coordinator: llama3.3:70b (Mac Studio).  Workers: gemma4:12b + qwen2.5-coder:7b (Mac Mini),
bonsai-2:9b (MacBook Air), qwen2.5-3b-hf (box, pulls its jobs over HTTP from this daemon).

The loop only observes, thinks, and writes its own files under ~/relay-work/llm-coord.
Network: the four Ollamas + the Mini MCP bridge only (+ its own tiny job server for the box).
It never deletes models, kills/restarts processes, installs, pushes, or messages anyone.
Python 3.9 stdlib only.
"""
import fcntl, glob, json, os, re, shutil, subprocess, sys, threading, time, traceback, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOME = os.path.expanduser("~/relay-work/llm-coord")
STATE = os.path.join(HOME, "state")
QUEUE = os.path.join(HOME, "queue")
SECRETS = os.path.join(HOME, "secrets")
CFG_PATH = os.path.join(HOME, "config.json")
DEFAULT_CFG = {
    "interval_s": 300,          # start-to-start target (5 min)
    "min_gap_s": 60,            # if a cycle overruns, wait at least this long before the next
    "bridge_url": "https://MINI_TAILNET_NAME/bridge/mcp",
    "bridge_health": "https://MINI_TAILNET_NAME/bridge/health",
    "hosts": {
        "studio": "http://127.0.0.1:11434",
        "mini": "http://MINI_TAILNET_NAME:11434",
        "air": "http://AIR_TAILNET_NAME:11434",
    },
    "models": {
        "coordinator": {"host": "studio", "model": "llama3.3:70b", "role": "COORDINATOR"},
        "gemma": {"host": "mini", "model": "gemma4:12b", "role": "WORKER"},
        "coder": {"host": "mini", "model": "qwen2.5-coder:7b", "role": "WORKER"},
        "bonsai": {"host": "air", "model": "bonsai-2:9b", "role": "WORKER"},
        "boxqwen": {"host": "box", "model": "qwen2.5-3b-hf:latest", "role": "WORKER"},
    },
    "primary": {"mini": "gemma4:12b", "air": "bonsai-2:9b", "studio": "llama3.3:70b"},
    "disk_floor_gb": {"studio": 21.47, "box": 1.5},   # Studio floor = 20 GiB
    "box_server_bind": "STUDIO_TAILSCALE_IP",
    "box_server_port": 8795,
    "box_wait_s": 150,
    "box_heartbeat_stale_s": 180,
    "queue_per_cycle": 2,
    "log_cap_bytes": 20 * 1024 * 1024,
    "log_keep_days": 14,
    "log_files": [
        "~/.ollama/logs/server.log",
        "~/relay-work/llm-dashboard/logs/*.log",
        "~/relay-work/llm-dashboard/*.log",
        "~/relay-work/llm-coord/logs/daemon.log",
    ],
}

def private_addr(name):
    """This machine's private address note holds the real addresses. They are never in the repository."""
    home = os.path.expanduser("~")
    for p in (os.environ.get("GBOTAR0_ADDRESSES"), home + "/.gbotar0/private-addresses.env",
              home + "/Desktop/GbotAR0/state/private-addresses.env"):
        try:
            with open(p or "", encoding="utf-8") as f:
                for line in f:
                    if line.startswith(name + "="):
                        return line.split("=", 1)[1].split("#", 1)[0].strip()
        except (OSError, UnicodeDecodeError):
            pass
    return ""

def fill_addresses(cfg):
    text = json.dumps(cfg)
    for name in ("MINI_TAILNET_NAME", "AIR_TAILNET_NAME", "STUDIO_TAILSCALE_IP"):
        if name in text:
            text = text.replace(name, private_addr(name) or sys.exit(
                "STOP: this machine has no private address note (~/.gbotar0/private-addresses.env). See docs/LLM-Master-Skill.md."))
    return json.loads(text)

def load_cfg():
    cfg = json.loads(json.dumps(DEFAULT_CFG))
    try:
        with open(CFG_PATH) as f:
            cfg.update(json.load(f))
    except FileNotFoundError:
        pass
    except Exception as e:
        print("config.json unreadable, using defaults:", e, flush=True)
    return fill_addresses(cfg)

CFG = load_cfg()
WORKERS = ["gemma", "coder", "bonsai", "boxqwen"]

def now():
    return datetime.now().astimezone()

def iso(dt=None):
    return (dt or now()).isoformat(timespec="seconds")

def read_secret(name):
    with open(os.path.join(SECRETS, name)) as f:
        return f.read().strip()

# ---------------------------------------------------------------- logging (bounded)
_log_lock = threading.Lock()
_capped_day = {}

def jlog(rec):
    rec = dict(rec)
    rec.setdefault("ts", iso())
    day = now().strftime("%Y%m%d")
    path = os.path.join(STATE, "coord-%s.jsonl" % day)
    line = json.dumps(rec, ensure_ascii=False) + "\n"
    with _log_lock:
        try:
            size = os.path.getsize(path)
        except OSError:
            size = 0
        if size + len(line) > CFG["log_cap_bytes"]:
            if not _capped_day.get(day):
                _capped_day[day] = True
                with open(path, "a") as f:
                    f.write(json.dumps({"ts": iso(), "kind": "log_cap_reached", "cap_bytes": CFG["log_cap_bytes"]}) + "\n")
            return
        with open(path, "a") as f:
            f.write(line)

def prune_own_logs():
    cutoff = now() - timedelta(days=CFG["log_keep_days"])
    for p in glob.glob(os.path.join(STATE, "coord-*.jsonl")):
        m = re.search(r"coord-(\d{8})\.jsonl$", p)
        if m and datetime.strptime(m.group(1), "%Y%m%d").date() < cutoff.date():
            os.remove(p)  # only the loop's own daily files
    dl = os.path.join(HOME, "logs", "daemon.log")
    try:
        if os.path.getsize(dl) > 5 * 1024 * 1024:
            with open(dl, "r+") as f:
                f.truncate(0)
    except OSError:
        pass

def clip(s, n=400):
    s = (s or "").strip()
    return s if len(s) <= n else s[: n - 1] + "\u2026"

# ---------------------------------------------------------------- status file
_status_lock = threading.Lock()
STATUS = {"loop": "llm-coord", "version": 1, "pid": os.getpid(), "started_at": iso(), "state": "starting",
          "cycle": 0, "interval_s": CFG["interval_s"], "models": {}, "anomalies": [], "last_cycle": None,
          "next_cycle_at": None, "queue": {"pending": 0, "done_total": 0}, "box_worker": None}
for k, m in CFG["models"].items():
    STATUS["models"][k] = {"host": m["host"], "model": m["model"], "role": m["role"], "loaded": None,
                           "current_job": None, "last_job": None, "last_result": None, "last_ok": None,
                           "last_latency_s": None, "via": None, "ts": None}

def write_status():
    with _status_lock:
        STATUS["updated"] = iso()
        tmp = os.path.join(STATE, "status.json.tmp")
        with open(tmp, "w") as f:
            json.dump(STATUS, f, indent=1, ensure_ascii=False)
        os.replace(tmp, os.path.join(STATE, "status.json"))

def set_model(key, **kw):
    with _status_lock:
        STATUS["models"][key].update(kw)
    write_status()

# ---------------------------------------------------------------- HTTP helpers
def http_json(url, body=None, headers=None, timeout=10):
    h = {"Content-Type": "application/json"}
    if headers:
        h.update(headers)
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, headers=h, method="POST" if data is not None else "GET")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode() or "null")

def ollama(host, path, body=None, timeout=10):
    return http_json(CFG["hosts"][host] + path, body, {"Host": "localhost"}, timeout)

class Bridge:
    def __init__(self):
        self.tok = read_secret("bridge.bearer")
        self.sid = None
        self._post({"jsonrpc": "2.0", "id": 1, "method": "initialize",
                    "params": {"protocolVersion": "2025-03-26", "capabilities": {},
                               "clientInfo": {"name": "llm-coord", "version": "1"}}}, 20)
        self._post({"jsonrpc": "2.0", "method": "notifications/initialized"}, 20)

    def _post(self, body, timeout):
        h = {"Authorization": "Bearer " + self.tok, "Content-Type": "application/json",
             "Accept": "application/json, text/event-stream"}
        if self.sid:
            h["mcp-session-id"] = self.sid
        req = urllib.request.Request(CFG["bridge_url"], data=json.dumps(body).encode(), headers=h)
        with urllib.request.urlopen(req, timeout=timeout) as r:
            if not self.sid:
                self.sid = r.headers.get("mcp-session-id")
            b = r.read().decode()
        for line in b.splitlines():
            if line.startswith("data:"):
                b = line[5:]
        return json.loads(b) if b.strip() else None

    def generate(self, host, model, prompt, system="", max_tokens=300, timeout_s=240):
        args = {"host": host, "model": model, "prompt": prompt, "max_tokens": max_tokens, "timeout_s": timeout_s}
        if system:
            args["system"] = system
        d = self._post({"jsonrpc": "2.0", "id": 2, "method": "tools/call",
                        "params": {"name": "model_generate", "arguments": args}}, timeout_s + 30)
        sc = (d or {}).get("result", {}).get("structuredContent") or {}
        if not sc.get("ok"):
            raise RuntimeError("bridge model_generate failed: %s" % clip(json.dumps(d), 300))
        return sc.get("text") or ""

def generate(key, prompt, system="", max_tokens=300, timeout_s=240):
    """Mac models go through the bridge (logged there); direct Ollama is the fallback."""
    m = CFG["models"][key]
    t = time.time()
    try:
        text = Bridge().generate(m["host"], m["model"], prompt, system, max_tokens, timeout_s)
        via = "bridge"
    except Exception as e:
        jlog({"kind": "bridge_fallback", "model": m["model"], "host": m["host"], "error": clip(str(e), 300)})
        body = {"model": m["model"], "prompt": prompt, "stream": False, "think": False,
                "options": {"num_predict": max_tokens}}
        if system:
            body["system"] = system
        text = ollama(m["host"], "/api/generate", body, timeout_s).get("response", "")
        via = "direct-ollama"
    return text.strip(), via, round(time.time() - t, 1)

# ---------------------------------------------------------------- box worker job server
BOX = {"pending": [], "results": {}, "heartbeat": None, "lock": threading.Lock()}

class BoxHandler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _auth(self):
        return self.headers.get("X-Coord-Token", "") == TOKEN

    def _send(self, code, obj=None):
        b = json.dumps(obj).encode() if obj is not None else b""
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        if not self._auth():
            return self._send(403, {"error": "forbidden"})
        if self.path.startswith("/box/job"):
            with BOX["lock"]:
                job = BOX["pending"].pop(0) if BOX["pending"] else None
            if job:
                set_model("boxqwen", current_job=job["job"], ts=iso())
                return self._send(200, job)
            return self._send(204)
        return self._send(404, {"error": "unknown"})

    def do_POST(self):
        if not self._auth():
            return self._send(403, {"error": "forbidden"})
        n = int(self.headers.get("Content-Length", "0") or 0)
        if n > 256 * 1024:
            return self._send(413, {"error": "too large"})
        try:
            d = json.loads(self.rfile.read(n).decode() or "{}")
        except Exception:
            return self._send(400, {"error": "bad json"})
        if self.path.startswith("/box/result"):
            with BOX["lock"]:
                BOX["results"][str(d.get("id"))] = d
            return self._send(200, {"ok": True})
        if self.path.startswith("/box/heartbeat"):
            d["received_at"] = time.time()
            with BOX["lock"]:
                BOX["heartbeat"] = d
            with _status_lock:
                STATUS["box_worker"] = {k: v for k, v in d.items() if k != "received_at"}
                STATUS["box_worker"]["received_at"] = iso()
            return self._send(200, {"ok": True})
        return self._send(404, {"error": "unknown"})

def start_box_server():
    try:
        srv = ThreadingHTTPServer((CFG["box_server_bind"], CFG["box_server_port"]), BoxHandler)
    except Exception as e:
        jlog({"kind": "error", "where": "box_server", "error": str(e)})
        return False
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return True

def box_generate(job_name, prompt, max_tokens=200):
    jid = "%d-%s" % (int(time.time() * 1000), job_name)
    with BOX["lock"]:
        BOX["pending"].append({"id": jid, "job": job_name, "prompt": prompt, "max_tokens": max_tokens,
                               "model": CFG["models"]["boxqwen"]["model"]})
    t = time.time()
    while time.time() - t < CFG["box_wait_s"]:
        with BOX["lock"]:
            r = BOX["results"].pop(jid, None)
        if r:
            if r.get("error"):
                raise RuntimeError("box: " + clip(r["error"], 200))
            return (r.get("text") or "").strip(), "box-pull/" + str(r.get("via", "?")), round(time.time() - t, 1)
        time.sleep(1)
    with BOX["lock"]:
        BOX["pending"] = [j for j in BOX["pending"] if j["id"] != jid]
    raise TimeoutError("box worker did not answer within %ss" % CFG["box_wait_s"])

def run_job(key, job_name, prompt, system="", max_tokens=250, timeout_s=200):
    m = CFG["models"][key]
    set_model(key, current_job=job_name, ts=iso())
    rec = {"kind": "job", "worker": key, "model": m["model"], "host": m["host"], "job": job_name,
           "prompt": clip(prompt, 1500)}
    try:
        if key == "boxqwen":
            text, via, lat = box_generate(job_name, prompt, max_tokens)
        else:
            text, via, lat = generate(key, prompt, system, max_tokens, timeout_s)
        ok = bool(text)
        rec.update({"ok": ok, "via": via, "latency_s": lat, "text": clip(text, 2000)})
        if not ok:
            rec["error"] = "empty response"
    except Exception as e:
        text, via, lat, ok = "", None, None, False
        rec.update({"ok": False, "error": clip(str(e), 400)})
    jlog(rec)
    set_model(key, current_job=None, last_job=job_name, last_result=clip(text or rec.get("error", ""), 400),
              last_ok=ok, last_latency_s=lat, via=via, ts=iso())
    return rec

# ---------------------------------------------------------------- health (plain code, read-only)
def mem_free_pct_local():
    try:
        out = subprocess.run(["/usr/bin/memory_pressure"], capture_output=True, text=True, timeout=20).stdout
        m = re.search(r"free percentage:\s*(\d+)%", out)
        return int(m.group(1)) if m else None
    except Exception:
        return None

def check_host(h):
    r = {"ok": False}
    t = time.time()
    try:
        r["version"] = ollama(h, "/api/version", timeout=8).get("version")
        r["latency_ms"] = int((time.time() - t) * 1000)
        ps = ollama(h, "/api/ps", timeout=8).get("models", [])
        r["loaded"] = [{"name": p["name"], "size_gb": round(p.get("size", 0) / 1e9, 2),
                        "expires_at": p.get("expires_at")} for p in ps]
        r["ok"] = True
    except Exception as e:
        r["error"] = clip(str(e), 200)
    return r

def health():
    f = {"ts": iso(), "hosts": {}, "bridge": {}, "anomalies": []}
    with ThreadPoolExecutor(4) as ex:
        futs = {h: ex.submit(check_host, h) for h in CFG["hosts"]}
        t = time.time()
        try:
            b = http_json(CFG["bridge_health"], timeout=10)
            f["bridge"] = {"ok": bool(b.get("ok")), "latency_ms": int((time.time() - t) * 1000),
                           "tools": b.get("tools")}
        except Exception as e:
            f["bridge"] = {"ok": False, "error": clip(str(e), 200)}
        for h, fu in futs.items():
            f["hosts"][h] = fu.result()
    st = f["hosts"]["studio"]
    try:
        du = shutil.disk_usage("/")
        st["disk_free_gb"] = round(du.free / 1e9, 1)
    except Exception:
        pass
    st["mem_free_pct"] = mem_free_pct_local()
    st["load1"] = round(os.getloadavg()[0], 2)
    for h in ("mini", "air"):
        f["hosts"][h]["disk_free_gb"] = None
        f["hosts"][h]["note"] = "disk/memory not readable over HTTP (no ssh); Ollama status only"
    with BOX["lock"]:
        hb = dict(BOX["heartbeat"]) if BOX["heartbeat"] else None
    if hb:
        age = int(time.time() - hb.pop("received_at"))
        hb["heartbeat_age_s"] = age
        hb["ok"] = age < CFG["box_heartbeat_stale_s"] and bool(hb.get("ollama_ok"))
        f["hosts"]["box"] = hb
    else:
        f["hosts"]["box"] = {"ok": False, "error": "no heartbeat from box worker yet"}
    # anomalies (flagged only, never acted on)
    A = f["anomalies"]
    if not f["bridge"].get("ok"):
        A.append("bridge unreachable: %s" % f["bridge"].get("error", ""))
    for h, r in f["hosts"].items():
        if not r.get("ok"):
            A.append("%s Ollama not OK: %s" % (h, r.get("error", "")))
        elif r.get("latency_ms", 0) > 2000:
            A.append("%s Ollama slow: %d ms" % (h, r["latency_ms"]))
    for key, m in CFG["models"].items():
        r = f["hosts"].get(m["host"], {})
        names = [x["name"] for x in r.get("loaded", [])]
        loaded = m["model"] in names or (m["model"] + ":latest") in names
        with _status_lock:
            STATUS["models"][key]["loaded"] = loaded if r.get("ok") else None
        if r.get("ok") and not loaded:
            A.append("%s %s not loaded on %s" % (key, m["model"], m["host"]))
    for h, floor in CFG["disk_floor_gb"].items():
        v = f["hosts"].get(h, {}).get("disk_free_gb")
        if v is not None and v < floor:
            A.append("%s free disk %.1f GB below floor %.1f GB" % (h, v, floor))
    if st.get("mem_free_pct") is not None and st["mem_free_pct"] < 10:
        A.append("studio memory pressure: %d%% free" % st["mem_free_pct"])
    bx = f["hosts"]["box"]
    if bx.get("mem_avail_gb") is not None and bx["mem_avail_gb"] < 1.0:
        A.append("box memory low: %.1f GB available" % bx["mem_avail_gb"])
    return f

def compact_facts(f):
    out = {"bridge_ok": f["bridge"].get("ok"), "anomalies": f["anomalies"], "hosts": {}}
    for h, r in f["hosts"].items():
        out["hosts"][h] = {k: r.get(k) for k in ("ok", "latency_ms", "version", "disk_free_gb", "mem_free_pct",
                                                    "mem_avail_gb", "load1", "heartbeat_age_s") if r.get(k) is not None}
        out["hosts"][h]["loaded"] = [x["name"] for x in r.get("loaded", [])]
    return out

def log_excerpt(max_chars=3000):
    chunks = []
    for pat in CFG["log_files"]:
        for p in sorted(glob.glob(os.path.expanduser(pat)))[:3]:
            try:
                with open(p, "rb") as fh:
                    fh.seek(0, 2)
                    fh.seek(max(0, fh.tell() - 20000))
                    lines = fh.read().decode("utf-8", "replace").splitlines()[1:]
            except OSError:
                continue
            bad = [l for l in lines if re.search(r"error|fail|panic|exception|warn|timeout|refused|denied", l, re.I)]
            pick = (bad[-8:] if bad else []) + lines[-4:]
            chunks.append("== %s (%d err/warn lines in tail) ==\n%s" % (p.replace(os.path.expanduser("~"), "~"),
                                                                          len(bad), "\n".join(clip(l, 240) for l in pick)))
    s = "\n".join(chunks)
    return s[-max_chars:] if s else "(no readable log files)"

# ---------------------------------------------------------------- queue
def take_queue(n):
    tasks = []
    for p in sorted(glob.glob(os.path.join(QUEUE, "*.json")), key=os.path.getmtime)[:n]:
        dst = os.path.join(QUEUE, "working", os.path.basename(p))
        try:
            os.replace(p, dst)
            with open(dst) as fh:
                t = json.load(fh)
            if not isinstance(t, dict) or not t.get("prompt"):
                raise ValueError("task needs a JSON object with a 'prompt' field")
            t.setdefault("id", os.path.splitext(os.path.basename(p))[0])
            t["_path"] = dst
            tasks.append(t)
        except Exception as e:
            finish_task({"_path": dst, "id": os.path.basename(p)}, None, error=str(e))
    return tasks

def finish_task(t, rec, error=None):
    out = {k: v for k, v in t.items() if not k.startswith("_")}
    out["finished_at"] = iso()
    if rec:
        out.update({"worker": rec.get("worker"), "model": rec.get("model"), "via": rec.get("via"),
                    "ok": rec.get("ok"), "result": rec.get("text"), "error": rec.get("error")})
    if error:
        out.update({"ok": False, "error": error})
    src = t.get("_path")
    dst = os.path.join(QUEUE, "done", os.path.basename(src or (str(t.get("id")) + ".json")))
    with open(dst + ".tmp", "w") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)
    os.replace(dst + ".tmp", dst)
    if src and os.path.exists(src):
        os.remove(src)  # the loop's own working copy; the result now lives in done/
    jlog({"kind": "queue_done", "task": out.get("id"), "ok": out.get("ok"), "worker": out.get("worker")})

def queue_counts():
    return {"pending": len(glob.glob(os.path.join(QUEUE, "*.json"))),
            "working": len(glob.glob(os.path.join(QUEUE, "working", "*.json"))),
            "done_total": len(glob.glob(os.path.join(QUEUE, "done", "*.json")))}

# ---------------------------------------------------------------- plan / summary parsing
SYS_COORD = ("You are the COORDINATOR of Edgar de la Cruz's local LLM mesh (Mac Studio, Mac Mini, MacBook Air, box). "
             "The mesh is strictly READ-ONLY: it observes, reasons and writes notes; it never deletes, restarts, installs or messages anyone. "
             "Be terse and concrete.")

def parse_json_obj(text):
    m = re.search(r"\{.*\}", text or "", re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(0))
    except Exception:
        return None

DEFAULT_JOBS = {
    "gemma": "Summarize the host-health anomalies in at most 3 short bullet points; say 'no anomalies' if none.",
    "coder": "Review these newest log lines for real errors. List each distinct error in one line, or reply 'no errors'.",
    "bonsai": "Double-check the MacBook Air status below. Reply with one line: OK or PROBLEM plus the reason.",
    "boxqwen": "Grade this cycle's mesh health A-F and write a one-line digest.",
}

def worker_payload(key, facts, logs):
    cf = compact_facts(facts)
    if key == "gemma":
        return json.dumps({"anomalies": cf["anomalies"], "hosts": cf["hosts"], "bridge_ok": cf["bridge_ok"]})
    if key == "coder":
        return logs
    if key == "bonsai":
        return json.dumps({"air": cf["hosts"].get("air"), "air_target_models": ["bonsai-2:9b", "qwen2.5:3b"]})
    return json.dumps(cf)

# ---------------------------------------------------------------- cycle
def cycle(n):
    t0 = time.time()
    with _status_lock:
        STATUS.update({"state": "health", "cycle": n, "cycle_started_at": iso()})
    write_status()
    jlog({"kind": "cycle_start", "cycle": n})
    facts = health()
    jlog({"kind": "health", "cycle": n, "facts": compact_facts(facts)})
    with _status_lock:
        STATUS["anomalies"] = list(facts["anomalies"])
    logs = log_excerpt()
    tasks = take_queue(CFG["queue_per_cycle"])

    # ---- plan (70B)
    with _status_lock:
        STATUS["state"] = "planning"
    write_status()
    qdesc = [{"id": t["id"], "prompt": clip(t["prompt"], 300), "worker": t.get("worker")} for t in tasks]
    plan_prompt = (
        "Cycle %d health facts (JSON):\n%s\n\nQueued tasks: %s\n\n"
        "Workers: gemma (gemma4:12b, Mini) = anomaly summarizer; coder (qwen2.5-coder:7b, Mini) = log reviewer; "
        "bonsai (bonsai-2:9b, Air) = Air status checker; boxqwen (qwen2.5-3b, box) = grader/digest.\n"
        "Write the plan. Reply with ONLY a JSON object: "
        '{"plan": "<one or two sentences>", "jobs": {"gemma": "<instruction>", "coder": "<instruction>", '
        '"bonsai": "<instruction>", "boxqwen": "<instruction>"}, "queue": {"<task id>": "<gemma|coder|bonsai|boxqwen>"}}. '
        "Each instruction is one sentence; the worker also receives its data automatically."
    ) % (n, json.dumps(compact_facts(facts)), json.dumps(qdesc))
    prec = run_job("coordinator", "plan", plan_prompt, SYS_COORD, max_tokens=350, timeout_s=300)
    plan = parse_json_obj(prec.get("text", "")) or {}
    jobs = plan.get("jobs") if isinstance(plan.get("jobs"), dict) else {}
    qmap = plan.get("queue") if isinstance(plan.get("queue"), dict) else {}
    jlog({"kind": "plan", "cycle": n, "plan": plan.get("plan"), "parsed": bool(plan), "jobs": jobs, "queue": qmap})
    with _status_lock:
        STATUS["current_plan"] = plan.get("plan") or clip(prec.get("text", ""), 300)

    # ---- work (parallel; one Mini model at a time is fine, the bridge/ollama queue it)
    with _status_lock:
        STATUS["state"] = "working"
    write_status()
    futs = {}
    with ThreadPoolExecutor(6) as ex:
        for key in WORKERS:
            instr = str(jobs.get(key) or DEFAULT_JOBS[key])
            prompt = instr + "\n\nDATA:\n" + worker_payload(key, facts, logs)
            futs[key] = ex.submit(run_job, key, "cycle-%d:%s" % (n, key), prompt, "", 220, 200)
        qfuts = []
        for i, t in enumerate(tasks):
            w = t.get("worker") or qmap.get(t["id"]) or WORKERS[i % len(WORKERS)]
            if w not in CFG["models"]:
                w = "gemma"
            qfuts.append((t, ex.submit(run_job, w, "queue:%s" % t["id"], t["prompt"], "",
                                       int(t.get("max_tokens", 400)), 300)))
        results = {k: f.result() for k, f in futs.items()}
        for t, f in qfuts:
            finish_task(t, f.result())

    # ---- summary (70B)
    with _status_lock:
        STATUS["state"] = "summarizing"
    write_status()
    summ_prompt = ("Cycle %d. Plan: %s\nAnomalies flagged by code: %s\nWorker results:\n%s\n\n"
                   "Write the cycle summary in at most 3 sentences, then a line 'FLAGS:' listing anything Edgar should look at (or 'none')."
                   ) % (n, plan.get("plan", ""), json.dumps(facts["anomalies"]),
                        "\n".join("- %s (%s): %s" % (k, r.get("model"), clip(r.get("text") or ("ERROR " + str(r.get("error"))), 500))
                                  for k, r in results.items()))
    srec = run_job("coordinator", "summary", summ_prompt, SYS_COORD, max_tokens=220, timeout_s=300)

    # ---- keep-alive re-warm (bridge calls reset keep_alive; set it back to forever)
    warm = {}
    for key, m in CFG["models"].items():
        if m["host"] == "box":
            continue  # box worker warms its own model
        try:
            ollama(m["host"], "/api/generate", {"model": m["model"], "keep_alive": -1}, timeout=180)
            warm[key] = "ok"
        except Exception as e:
            warm[key] = "error: " + clip(str(e), 120)
    jlog({"kind": "warm", "cycle": n, "result": warm})

    dur = round(time.time() - t0, 1)
    lc = {"cycle": n, "started_at": STATUS.get("cycle_started_at"), "finished_at": iso(), "duration_s": dur,
          "plan": STATUS.get("current_plan"), "summary": clip(srec.get("text", ""), 1200),
          "anomalies": facts["anomalies"], "workers": {k: {"ok": r.get("ok"), "via": r.get("via"),
                                                           "latency_s": r.get("latency_s"),
                                                           "text": clip(r.get("text") or r.get("error"), 300)}
                                                       for k, r in results.items()},
          "queue_tasks": [t["id"] for t in tasks], "warm": warm}
    jlog(dict(lc, kind="cycle_end"))
    with _status_lock:
        STATUS["last_cycle"] = lc
        STATUS["queue"] = queue_counts()
    return dur

_BOX_SERVER_UP = False

def ensure_box_server():
    """Bind the box job server on the Studio's tailnet IP; retried every cycle (Tailscale may come up late after boot)."""
    global _BOX_SERVER_UP
    if _BOX_SERVER_UP:
        return
    _BOX_SERVER_UP = start_box_server()
    with _status_lock:
        STATUS["box_server"] = ("%s:%s" % (CFG["box_server_bind"], CFG["box_server_port"])) if _BOX_SERVER_UP else "not bound yet (retrying each cycle)"
    write_status()

def wait_for_mesh(max_wait_s=900):
    """After a (re)boot, wait until the local 70B's Ollama and the Mini bridge answer before cycle 1."""
    t = time.time()
    while time.time() - t < max_wait_s:
        ok_o = ok_b = False
        try:
            ollama("studio", "/api/version", timeout=5); ok_o = True
        except Exception:
            pass
        try:
            ok_b = bool(http_json(CFG["bridge_health"], timeout=8).get("ok"))
        except Exception:
            pass
        with _status_lock:
            STATUS["state"] = "waiting for mesh (studio ollama=%s, bridge=%s)" % (ok_o, ok_b)
        write_status()
        if ok_o and ok_b:
            jlog({"kind": "mesh_ready", "waited_s": int(time.time() - t)})
            return True
        ensure_box_server()
        time.sleep(15)
    jlog({"kind": "mesh_wait_timeout", "waited_s": max_wait_s, "note": "starting cycles anyway; anomalies will be flagged"})
    return False

def main():
    os.makedirs(STATE, exist_ok=True)
    for d in ("done", "working"):
        os.makedirs(os.path.join(QUEUE, d), exist_ok=True)
    lockf = open(os.path.join(STATE, "llm-coord.pid"), "a+")
    try:
        fcntl.flock(lockf, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        print("another llm-coord is running; exiting", flush=True)
        sys.exit(0)
    lockf.seek(0); lockf.truncate(); lockf.write(str(os.getpid())); lockf.flush()
    global TOKEN
    TOKEN = read_secret("coord.token")
    # recover tasks left in working/ by a previous crash
    for p in glob.glob(os.path.join(QUEUE, "working", "*.json")):
        os.replace(p, os.path.join(QUEUE, os.path.basename(p)))
    jlog({"kind": "daemon_start", "pid": os.getpid(), "cfg_interval_s": CFG["interval_s"]})
    print(iso(), "llm-coord started pid", os.getpid(), flush=True)
    ensure_box_server()
    wait_for_mesh()
    n = 0
    while True:
        prune_own_logs()
        ensure_box_server()
        if os.path.exists(os.path.join(HOME, "PAUSE")):
            with _status_lock:
                STATUS["state"] = "paused (remove ~/relay-work/llm-coord/PAUSE to resume)"
            write_status()
            time.sleep(30)
            continue
        n += 1
        start = time.time()
        try:
            dur = cycle(n)
        except Exception as e:
            dur = round(time.time() - start, 1)
            jlog({"kind": "error", "cycle": n, "error": clip(str(e), 500), "trace": clip(traceback.format_exc(), 1500)})
        wait = max(CFG["interval_s"] - (time.time() - start), CFG["min_gap_s"])
        if dur > CFG["interval_s"]:
            jlog({"kind": "skip", "cycle": n, "reason": "cycle took %.0fs > interval %ss; waiting %ss instead of piling up" % (dur, CFG["interval_s"], CFG["min_gap_s"])})
        with _status_lock:
            STATUS["state"] = "idle"
            STATUS["next_cycle_at"] = iso(now() + timedelta(seconds=wait))
            STATUS["last_cycle_duration_s"] = dur
        write_status()
        print(iso(), "cycle", n, "done in", dur, "s", flush=True)
        time.sleep(wait)

TOKEN = ""
if __name__ == "__main__":
    main()
