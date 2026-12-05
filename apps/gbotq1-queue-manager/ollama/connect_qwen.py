#!/usr/bin/env python3
"""connect_qwen.py - GbotQ1 Ollama Qwen connector (stdlib-only, Python 3.8+).

Read-only by default: --check only calls GET /api/tags (+ a tiny /api/generate ping
unless --no-ping). Never writes files, never pulls models, never touches secrets.

Usage:
  python3 ollama/connect_qwen.py --check                  # detect host, verify, ping
  python3 ollama/connect_qwen.py --check --all-local      # also ping every Qwen tag
  python3 ollama/connect_qwen.py --host mini --prompt "Summarize the queue"
  python3 ollama/connect_qwen.py --endpoint http://192.168.1.156:11434 --model qwen2.5:7b-instruct --prompt "Reply OK"
  python3 ollama/connect_qwen.py --chat --prompt "What is the 4-6 cap?"   # /api/chat with GbotQ1 system context
Exit codes: 0 ok, 1 endpoint unreachable, 2 no Qwen model installed, 3 inference failed.
"""
import argparse, json, os, platform, socket, sys, time, urllib.request, urllib.error
from datetime import datetime, timezone, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
HOSTS_JSON = os.path.join(HERE, "hosts.json")
DEFAULT_ENDPOINT = "http://127.0.0.1:11434"

GBOTQ1_CONTEXT = (
    "You are the local Qwen assistant for GbotQ1 (Queue Manager) in Edgar de la Cruz's GbotAR0 hub. "
    "Rules: 4-6 real concurrent workstreams (45 aspirational pool); SOP-Parallelism for disjoint paths; "
    "SOP-Sequentialism for shared paths and verification gates; SOP-WorkStealing for idle lanes; "
    "SOP-GitArchitecture keeps AGNG2 strictly separate; never output secrets, tokens or keys; "
    "zero deletions until verified. GbotQ1 is read-only: plan and report, do not claim to modify files."
)

def detroit_now():
    # America/Detroit is UTC-5 (EST) in December; use zoneinfo when available.
    try:
        from zoneinfo import ZoneInfo
        return datetime.now(ZoneInfo("America/Detroit")).isoformat(timespec="seconds")
    except Exception:
        return datetime.now(timezone(timedelta(hours=-5))).isoformat(timespec="seconds")

def http_json(url, payload=None, timeout=120):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())

def load_registry():
    try:
        with open(HOSTS_JSON) as f:
            return json.load(f)
    except Exception:
        return {"hosts": {}}

def detect_host():
    n = socket.gethostname().lower()
    if "macstudio" in n.replace("-", "").replace(" ", ""): return "studio"
    if "mini" in n: return "mini"
    if "air" in n: return "air"
    if platform.system() == "Linux": return "box"
    return "unknown"

def is_qwen(tag):
    return tag.lower().startswith("qwen")

def pick_model(tags, registry_default=None, wanted=None):
    qwens = [t for t in tags if is_qwen(t)]
    if wanted:
        return wanted if wanted in tags else None
    if registry_default and registry_default in qwens:
        return registry_default
    return qwens[0] if qwens else None

def list_tags(endpoint):
    d = http_json(endpoint.rstrip("/") + "/api/tags", timeout=10)
    return [m["name"] for m in d.get("models", [])]

def generate(endpoint, model, prompt, chat=False, timeout=180):
    base = endpoint.rstrip("/")
    t0 = time.time()
    if chat:
        d = http_json(base + "/api/chat", {"model": model, "stream": False, "think": False,
            "messages": [{"role": "system", "content": GBOTQ1_CONTEXT}, {"role": "user", "content": prompt}],
            "options": {"num_predict": 256}}, timeout)
        text = d.get("message", {}).get("content", "")
    else:
        d = http_json(base + "/api/generate", {"model": model, "stream": False, "think": False,
            "system": GBOTQ1_CONTEXT, "prompt": prompt, "options": {"num_predict": 256}}, timeout)
        text = d.get("response", "")
    if d.get("error"):
        raise RuntimeError(d["error"])
    return text.strip(), round(time.time() - t0, 2)

def main():
    ap = argparse.ArgumentParser(description="GbotQ1 Ollama Qwen connector")
    ap.add_argument("--host", choices=["studio", "mini", "air", "box"], help="registry host (default: auto-detect)")
    ap.add_argument("--endpoint", help="override endpoint, e.g. http://192.168.1.156:11434")
    ap.add_argument("--model", help="override Qwen model tag")
    ap.add_argument("--check", action="store_true", help="verify /api/tags and ping the model")
    ap.add_argument("--no-ping", action="store_true", help="with --check: skip the inference ping")
    ap.add_argument("--all-local", action="store_true", help="with --check: ping every Qwen tag")
    ap.add_argument("--prompt", help="prompt to send to Qwen")
    ap.add_argument("--chat", action="store_true", help="use /api/chat instead of /api/generate")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    a = ap.parse_args()

    reg = load_registry().get("hosts", {})
    host = a.host or detect_host()
    entry = reg.get(host, {})
    endpoint = a.endpoint or (os.environ.get("OLLAMA_HOST_URL") or entry.get("endpoint") or DEFAULT_ENDPOINT)
    if not a.endpoint and not a.host and host == detect_host():
        endpoint = DEFAULT_ENDPOINT  # local detection always prefers loopback
    out = {"host": host, "endpoint": endpoint, "checked_at": detroit_now()}
    try:
        tags = list_tags(endpoint)
    except Exception as e:
        out.update(ok=False, error="endpoint unreachable: %s" % e)
        print(json.dumps(out) if a.json else "FAIL %s %s -> %s" % (host, endpoint, out["error"]))
        return 1
    qwens = [t for t in tags if is_qwen(t)]
    model = pick_model(tags, entry.get("default_model"), a.model)
    out.update(tags=tags, qwen_models=qwens, model=model)
    if not model:
        out.update(ok=False, error="no Qwen model installed on this endpoint" if not a.model else "model %s not installed" % a.model)
        print(json.dumps(out) if a.json else "NO-QWEN %s %s: tags=%s" % (host, endpoint, tags))
        return 2
    exit_code = 0
    try:
        if a.check:
            targets = qwens if a.all_local else [model]
            out["pings"] = {}
            if not a.no_ping:
                for m in targets:
                    try:
                        text, secs = generate(endpoint, m, "Reply OK", timeout=240)
                        out["pings"][m] = {"ok": True, "reply": text[:60], "seconds": secs}
                    except Exception as e:
                        out["pings"][m] = {"ok": False, "error": str(e)[:160]}
                        if m == model: exit_code = 3
        if a.prompt:
            text, secs = generate(endpoint, model, a.prompt, chat=a.chat)
            out["response"], out["seconds"] = text, secs
    except Exception as e:
        out.update(ok=False, error="inference failed: %s" % e)
        print(json.dumps(out) if a.json else "FAIL %s %s %s: %s" % (host, endpoint, model, e))
        return 3
    out["ok"] = exit_code == 0
    if a.json:
        print(json.dumps(out, indent=2))
    else:
        print("%s %s %s %s" % ("OK" if out["ok"] else "FAIL", host, endpoint, model))
        print("  qwen models: %s" % (", ".join(qwens) or "none"))
        for m, p in out.get("pings", {}).items():
            print("  ping %-22s %s" % (m, ("reply=%r %.2fs" % (p["reply"], p["seconds"])) if p["ok"] else "FAILED " + p["error"]))
        if "response" in out:
            print("  response (%.2fs): %s" % (out["seconds"], out["response"]))
        print("  checked_at: %s" % out["checked_at"])
    return exit_code

if __name__ == "__main__":
    sys.exit(main())
