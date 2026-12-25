#!/usr/bin/env python3
"""llm-coord box worker: pulls jobs for qwen2.5-3b-hf from the Studio coordinator (tailnet HTTP),
runs them on the box's local Ollama, posts results + a heartbeat (disk/mem/ps). Read-only toward the world.
Keeps qwen2.5-3b-hf loaded with keep_alive -1."""
import fcntl, json, os, shutil, sys, time, urllib.request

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

BASE = os.environ.get("COORD_URL") or "http://%s:8795" % (private_addr("STUDIO_TAILNET_NAME") or sys.exit(
    "STOP: this machine has no private address note (~/.gbotar0/private-addresses.env). See docs/LLM-Master-Skill.md."))
HERE = os.path.dirname(os.path.abspath(__file__))
TOKEN = open(os.path.join(HERE, "secrets", "coord.token")).read().strip()
MODEL = "qwen2.5-3b-hf:latest"
DIRECT = "http://127.0.0.1:11434"
PROXY = "http://127.0.0.1:11435"   # logging proxy (built by the dashboard worker); used when it answers
LOG = os.path.join(HERE, "box_worker.log")

def log(*a):
    try:
        if os.path.exists(LOG) and os.path.getsize(LOG) > 2 * 1024 * 1024:
            open(LOG, "w").close()
        with open(LOG, "a") as f:
            f.write(time.strftime("%Y-%m-%dT%H:%M:%S ") + " ".join(str(x) for x in a) + "\n")
    except OSError:
        pass

def req(url, body=None, headers=None, timeout=10):
    h = {"Content-Type": "application/json"}
    h.update(headers or {})
    r = urllib.request.Request(url, data=json.dumps(body).encode() if body is not None else None, headers=h,
                               method="POST" if body is not None else "GET")
    with urllib.request.urlopen(r, timeout=timeout) as resp:
        b = resp.read().decode()
        return resp.status, (json.loads(b) if b.strip() else None)

def coord(path, body=None, timeout=15):
    return req(BASE + path, body, {"X-Coord-Token": TOKEN}, timeout)

def ollama_base():
    try:
        req(PROXY + "/api/version", timeout=2)
        return PROXY, "proxy-11435"
    except Exception:
        return DIRECT, "direct-11434"

def heartbeat():
    hb = {"ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "host": "box", "model": MODEL}
    try:
        hb["disk_free_gb"] = round(shutil.disk_usage("/").free / 1e9, 1)
        with open("/proc/meminfo") as f:
            mi = dict(l.split(":", 1) for l in f)
        hb["mem_avail_gb"] = round(int(mi["MemAvailable"].split()[0]) / 1e6, 1)
        hb["load1"] = round(os.getloadavg()[0], 2)
        t = time.time()
        _, ps = req(DIRECT + "/api/ps", timeout=5)
        hb["latency_ms"] = int((time.time() - t) * 1000)
        hb["loaded"] = [{"name": m["name"], "size_gb": round(m.get("size", 0) / 1e9, 2), "expires_at": m.get("expires_at")}
                        for m in (ps or {}).get("models", [])]
        hb["ollama_ok"] = True
    except Exception as e:
        hb["ollama_ok"] = False
        hb["error"] = str(e)[:200]
    coord("/box/heartbeat", hb)

def warm():
    req(DIRECT + "/api/generate", {"model": MODEL, "keep_alive": -1}, timeout=120)

def run(job):
    base, via = ollama_base()
    t = time.time()
    try:
        _, d = req(base + "/api/generate", {"model": MODEL, "prompt": job["prompt"], "stream": False, "think": False,
                                            "keep_alive": -1, "options": {"num_predict": int(job.get("max_tokens", 200))}},
                   timeout=180)
        res = {"id": job["id"], "text": (d or {}).get("response", ""), "via": via, "latency_s": round(time.time() - t, 1)}
    except Exception as e:
        res = {"id": job["id"], "error": str(e)[:300], "via": via}
    coord("/box/result", res)
    log("job", job.get("job"), "via", via, "ok" if res.get("text") else "ERR", res.get("latency_s"))

def main():
    lockf = open(os.path.join(HERE, "box_worker.pid"), "a+")
    try:
        fcntl.flock(lockf, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        print("box worker already running"); sys.exit(0)
    lockf.seek(0); lockf.truncate(); lockf.write(str(os.getpid())); lockf.flush()
    log("start pid", os.getpid())
    last_hb = last_warm = 0
    while True:
        try:
            if time.time() - last_warm > 240:
                warm(); last_warm = time.time()
            if time.time() - last_hb > 30:
                heartbeat(); last_hb = time.time()
            st, job = coord("/box/job")
            if st == 200 and job:
                run(job)
                continue
        except Exception as e:
            log("loop error", str(e)[:200])
            time.sleep(20)
        time.sleep(5)

if __name__ == "__main__":
    main()
