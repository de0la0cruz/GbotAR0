#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Multi-faceted folder launcher (GAR-87) for Chaucer and GbotAR0.
- Discovers EVERY sub-app inside its folder and lets you play each one.
- All inference routes to local Ollama at http://127.0.0.1:11434 (SOP-OllamaDefault).
- Standard library only (Python 3.8+), runs on macOS and Linux.
Modes: (default) web UI + open browser | --headless | --cli | --test | --run-all [--limit N] | --list
Write-forward: never deletes or edits sub-app files; run logs go to a per-user state dir outside the folder.
"""
import argparse, datetime, html, json, mimetypes, os, socket, subprocess, sys, threading, time, urllib.parse, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

VERSION = "1.0.0-gar87"
OLLAMA = "http://127.0.0.1:11434"          # pinned: never 'localhost' (Studio dual-daemon split)
DISCERNER = "http://127.0.0.1:8795"
PREFERRED_MODELS = ["qwen3-coder:30b", "qwen2.5:7b-instruct", "qwen2.5-coder:7b", "qwen2.5:1.5b-instruct", "qwen2.5:0.5b"]
RESERVED_PORTS = {8790, 8795, 11434}
CONTAINERS = {"apps", "applications", "00-olympus", "00-olympian", "consolidated-apps", "bot-repos"}
MARKERS = ["PLAY.html", "index.html", "playcard.json", "app.manifest.json", "README.md", "INSTRUCTIONS.md",
           "PLAYBOOK.md", "REFERENCE.md", "PLAY-CARD.md", "PLAYCARD.md", "server.js", "package.json"]
DOC_ORDER = ["playcard.json", "PLAYCARD.md", "PLAY-CARD.md", "INSTRUCTIONS.md", "README.md", "PLAYBOOK.md",
             "REFERENCE.md", "app.manifest.json", "TASKS.json"]
SKIP = {".git", "node_modules", "__pycache__", "launcher-runs", ".credentials", ".venv", "venv"}
SECRET_HINTS = (".env", "credential", "secret", "token", ".pem", ".key", "id_rsa")

def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")

def http_json(url, payload=None, timeout=5):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", "replace") or "{}")

def probe(url, timeout=2):
    try:
        with urllib.request.urlopen(url, timeout=timeout) as r:
            return {"ok": True, "status": r.status}
    except urllib.error.HTTPError as e:
        return {"ok": True, "status": e.code}       # daemon is up, path just not found
    except Exception as e:
        return {"ok": False, "error": str(e)[:160]}

def read_env_files(root):
    env = {}
    for rel in ["ollama-qwen-sync/ollama-local.env", "apps/gbot-s1-status-monitor/ollama-qwen/ollama-local.env"]:
        p = os.path.join(root, rel)
        try:
            for line in open(p, encoding="utf-8", errors="replace"):
                line = line.strip()
                if line.startswith("export "): line = line[7:]
                if "=" in line and not line.startswith("#"):
                    k, v = line.split("=", 1)
                    env.setdefault(k.strip(), v.strip().strip('"').strip("'"))
        except OSError:
            pass
    return env

def ollama_models():
    try:
        return [m["name"] for m in http_json(OLLAMA + "/api/tags", timeout=4).get("models", [])]
    except Exception:
        return []

def pick_model(root, cfg, models=None):
    models = ollama_models() if models is None else models
    env = read_env_files(root)
    wanted = [os.environ.get(cfg.get("model_env", "")), os.environ.get("GBOTAR0_OLLAMA_MODEL"),
              os.environ.get("CHAUCER_OLLAMA_MODEL"), env.get(cfg.get("model_env", "")),
              env.get("GBOTAR0_OLLAMA_MODEL"), env.get("CHAUCER_OLLAMA_MODEL")] + PREFERRED_MODELS
    for w in wanted:
        if w and w in models:
            return w
    gen = [m for m in models if "embed" not in m]
    return gen[0] if gen else None

def ollama_generate(model, prompt, num_predict=320, timeout=600):
    t0 = time.time()
    out = http_json(OLLAMA + "/api/generate", {"model": model, "prompt": prompt, "stream": False,
                     "options": {"num_predict": num_predict, "temperature": 0.3}}, timeout=timeout)
    return {"model": model, "endpoint": OLLAMA, "seconds": round(time.time() - t0, 2),
            "response": (out.get("response") or "").strip(), "eval_count": out.get("eval_count")}

# ---------------- discovery ----------------
def _entries(path):
    try:
        return sorted(os.scandir(path), key=lambda e: e.name.lower())
    except OSError:
        return []

def describe(root, path, kind):
    names = {e.name for e in _entries(path) if e.is_file()} if kind == "folder" else set()
    rel = os.path.relpath(path, root)
    entry = None
    if kind == "html":
        entry = rel
    else:
        for c in ["PLAY.html", "index.html"]:
            if c in names: entry = os.path.join(rel, c); break
        if not entry:
            htmls = sorted(n for n in names if n.lower().endswith(".html"))
            if htmls: entry = os.path.join(rel, htmls[0])
    docs = [os.path.join(rel, d) for d in DOC_ORDER if d in names]
    scripts = sorted(os.path.join(rel, n) for n in names if n.endswith((".command", ".sh")) or n in ("server.js",))
    title = os.path.basename(path)
    if kind == "html": title = title[:-5]
    return {"id": rel.replace(os.sep, "/"), "title": title, "kind": kind, "path": rel, "entry": entry,
            "docs": docs, "scripts": scripts,
            "playable": bool(entry or docs or kind == "folder")}

def discover(root):
    apps, seen = [], set()
    def add(a):
        if a["id"] not in seen:
            seen.add(a["id"]); apps.append(a)
    for e in _entries(root):
        if e.name.startswith(".") or e.name in SKIP or e.name.endswith(".app"):
            continue
        if e.is_dir(follow_symlinks=False):
            add(describe(root, e.path, "folder"))                       # every top-level folder is a facet
            low = e.name.lower()
            for c in _entries(e.path):
                if c.name.startswith(".") or c.name in SKIP or c.name.endswith(".app"):
                    continue
                if c.is_dir(follow_symlinks=False):
                    inner = {x.name for x in _entries(c.path) if x.is_file()}
                    if low in CONTAINERS or inner.intersection(MARKERS):
                        add(describe(root, c.path, "folder"))
                elif low in CONTAINERS and c.name.lower().endswith(".html"):
                    add(describe(root, c.path, "html"))
        elif e.is_file() and e.name.lower().endswith(".html"):
            add(describe(root, e.path, "html"))
    for a in apps:
        a["group"] = a["id"].split("/")[0] if "/" in a["id"] else "(top level)"
    return apps

def root_docs(root):
    return [n for n in ["PLAY.html", "README.md", "INSTRUCTIONS.md", "READER-ENTRY.md", "INDEX.md", "PACKAGE.md",
                        "SOP-OllamaDefault.md", "master-task-list.md"] if os.path.isfile(os.path.join(root, n))]

def read_snippet(root, rel, limit=2500):
    p = os.path.realpath(os.path.join(root, rel))
    if not p.startswith(os.path.realpath(root)) or any(h in p.lower() for h in SECRET_HINTS):
        return ""
    try:
        with open(p, encoding="utf-8", errors="replace") as f:
            return f.read(limit)
    except OSError:
        return ""

def play_prompt(cfg, root, app, ask=None):
    ctx = []
    for d in app["docs"][:3]:
        s = read_snippet(root, d, 1800)
        if s: ctx.append("### " + d + "\n" + s)
    if not ctx:
        listing = ", ".join(e.name for e in _entries(os.path.join(root, app["path"])))[:1500] if app["kind"] == "folder" else app["path"]
        ctx.append("### contents\n" + listing)
    q = ask or ("Play this sub-app's play card now. In under 150 words: (1) what this app is for, "
                "(2) how Edgar plays/uses it, (3) the next 3 concrete actions. Do not invent live status.")
    return ("You are the %s launcher running locally through Ollama for Edgar de la Cruz. Sub-app: '%s' (%s).\n\n%s\n\n%s"
            % (cfg["name"], app["title"], app["id"], "\n\n".join(ctx), q))

# ---------------- run-all sweep ----------------
def runs_dir(cfg):
    # Run logs live OUTSIDE the app folder (not in git, not in iCloud): macOS ~/Library/Application Support, Linux ~/.local/state
    base = os.path.expanduser("~/Library/Application Support") if sys.platform == "darwin" else os.environ.get("XDG_STATE_HOME", os.path.expanduser("~/.local/state"))
    d = os.path.join(base, "%s-launcher" % cfg["name"], "runs"); os.makedirs(d, exist_ok=True); return d
class Sweep:
    def __init__(self): self.lock = threading.Lock(); self.state = {"running": False}
    def start(self, cfg, root, model, limit=None):
        with self.lock:
            if self.state.get("running"): return self.state
            apps = [a for a in discover(root) if a["playable"]]
            if limit: apps = apps[:limit]
            rd = runs_dir(cfg)
            log = os.path.join(rd, "run-all-%s.jsonl" % datetime.datetime.now().strftime("%Y%m%dT%H%M%S"))
            self.state = {"running": True, "total": len(apps), "done": 0, "ok": 0, "failed": 0,
                          "model": model, "log": log, "started": now(), "results": []}
        threading.Thread(target=self._run, args=(cfg, root, model, apps, log), daemon=True).start()
        return self.state
    def _run(self, cfg, root, model, apps, log):
        for a in apps:
            rec = {"id": a["id"], "at": now()}
            try:
                r = ollama_generate(model, play_prompt(cfg, root, a), num_predict=160)
                rec.update(ok=True, seconds=r["seconds"], response=r["response"][:600])
            except Exception as e:
                rec.update(ok=False, error=str(e)[:200])
            with open(log, "a", encoding="utf-8") as f: f.write(json.dumps(rec) + "\n")
            with self.lock:
                self.state["done"] += 1; self.state["ok" if rec["ok"] else "failed"] += 1
                self.state["results"].append({k: rec.get(k) for k in ("id", "ok", "seconds", "response", "error")})
        with self.lock:
            self.state["running"] = False; self.state["finished"] = now()

SWEEP = Sweep()

# ---------------- web UI ----------------
PAGE = r"""<!doctype html><html><head><meta charset="utf-8"><title>__NAME__ — every app, played locally</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
:root{--bg:#f6f1e7;--ink:#221d16;--mute:#6f6455;--card:#fffdf8;--line:#e2d8c6;--acc:#7a2e1f;--ok:#2f6b3a;--bad:#9b2c2c}
*{box-sizing:border-box}body{margin:0;font:15px/1.45 Georgia,'Iowan Old Style',serif;background:var(--bg);color:var(--ink)}
header{padding:22px 28px 12px;border-bottom:1px solid var(--line)}h1{margin:0;font-size:28px;letter-spacing:.3px}
.sub{color:var(--mute);font-style:italic}.bar{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-top:10px}
.pill{font:12px/1 ui-monospace,Menlo,monospace;padding:6px 9px;border:1px solid var(--line);border-radius:999px;background:var(--card)}
.ok{color:var(--ok)}.bad{color:var(--bad)}button{font:13px Georgia,serif;padding:6px 11px;border:1px solid var(--acc);background:var(--card);color:var(--acc);border-radius:6px;cursor:pointer}
button.primary{background:var(--acc);color:#fff}input{font:14px Georgia,serif;padding:6px 9px;border:1px solid var(--line);border-radius:6px;min-width:260px}
main{display:grid;grid-template-columns:minmax(320px,1fr) minmax(320px,1fr);gap:18px;padding:18px 28px}
@media(max-width:900px){main{grid-template-columns:1fr}}
.group h3{margin:14px 0 6px;font-size:13px;text-transform:uppercase;letter-spacing:1.2px;color:var(--mute)}
.app{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:9px 11px;margin:6px 0;display:flex;justify-content:space-between;gap:8px;align-items:center}
.app b{font-weight:600}.app small{color:var(--mute);font-family:ui-monospace,Menlo,monospace;font-size:11px}
.acts{display:flex;gap:6px;flex-wrap:wrap;justify-content:flex-end}.acts a{font-size:12px;color:var(--acc)}
#out{position:sticky;top:12px;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:14px;min-height:240px;white-space:pre-wrap;max-height:85vh;overflow:auto}
</style></head><body>
<header><h1>__NAME__</h1><div class="sub">__TAGLINE__</div>
<div class="bar"><span class="pill" id="ol">Ollama …</span><span class="pill" id="ds">Discerner …</span><span class="pill" id="ct">apps …</span>
<input id="flt" placeholder="filter apps"><button class="primary" onclick="runAll()">Play every app (sweep)</button><button onclick="load()">Rescan</button></div></header>
<main><section id="list"></section><section><div id="out">Pick any app: Open plays its PLAY.html, Play runs its play card through local Ollama, docs open its instructions.</div></section></main>
<script>
let APPS=[];const out=document.getElementById('out');
function esc(s){return (s||'').replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]))}
function f(p){return '/files/'+p.split('/').map(encodeURIComponent).join('/')}
async function status(){const s=await (await fetch('/api/status')).json();
 document.getElementById('ol').innerHTML=s.ollama.ok?'<span class=ok>●</span> Ollama 127.0.0.1:11434 · '+esc(s.model):'<span class=bad>●</span> Ollama down';
 document.getElementById('ds').innerHTML=s.discerner.ok?'<span class=ok>●</span> Discerner 8795':'<span class=bad>●</span> Discerner offline';}
async function load(){const d=await (await fetch('/api/apps')).json();APPS=d.apps;render();
 document.getElementById('ct').textContent=d.count+' apps · '+d.playable+' playable';}
function render(){const q=document.getElementById('flt').value.toLowerCase();const g={};
 APPS.filter(a=>!q||a.id.toLowerCase().includes(q)).forEach(a=>(g[a.group]=g[a.group]||[]).push(a));
 let h='';Object.keys(g).sort().forEach(k=>{h+='<div class=group><h3>'+esc(k)+' ('+g[k].length+')</h3>';g[k].forEach(a=>{
  h+='<div class=app><div><b>'+esc(a.title)+'</b><br><small>'+esc(a.id)+'</small></div><div class=acts>'+
  (a.entry?'<a href="'+f(a.entry)+'" target=_blank>Open ▸</a>':'')+
  a.docs.slice(0,3).map(d=>'<a href="'+f(d)+'" target=_blank>'+esc(d.split('/').pop())+'</a>').join('')+
  '<button onclick="play(\''+encodeURIComponent(a.id)+'\')">Play</button></div></div>'});h+='</div>'});
 document.getElementById('list').innerHTML=h;}
document.getElementById('flt').oninput=render;
async function play(id){id=decodeURIComponent(id);out.textContent='Playing '+id+' through local Ollama…';
 const r=await (await fetch('/api/play',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id})})).json();
 out.textContent=r.error?('Error: '+r.error):('▶ '+id+'\nmodel '+r.model+' · '+r.seconds+'s · '+r.endpoint+'\n\n'+r.response);}
async function runAll(){await fetch('/api/run-all',{method:'POST'});poll();}
async function poll(){const s=await (await fetch('/api/run-all')).json();
 out.textContent='Sweep: '+s.done+'/'+s.total+' (ok '+s.ok+', failed '+s.failed+') · '+(s.model||'')+'\nlog: '+(s.log||'')+'\n\n'+
 (s.results||[]).slice(-8).reverse().map(r=>(r.ok?'✓ ':'✗ ')+r.id+(r.seconds?' ('+r.seconds+'s)':'')+'\n'+(r.response||r.error||'').slice(0,240)).join('\n\n');
 if(s.running)setTimeout(poll,2500);}
status();load();setInterval(status,15000);
</script></body></html>"""

def make_handler(cfg, root):
    class H(BaseHTTPRequestHandler):
        server_version = "%sLauncher/%s" % (cfg["name"], VERSION)
        def log_message(self, fmt, *a): sys.stderr.write("[%s] %s\n" % (now(), fmt % a))
        def _send(self, code, body, ctype="application/json; charset=utf-8"):
            b = body if isinstance(body, bytes) else (json.dumps(body, indent=1) if not isinstance(body, str) else body).encode()
            self.send_response(code); self.send_header("Content-Type", ctype); self.send_header("Content-Length", str(len(b)))
            self.send_header("Cache-Control", "no-store"); self.end_headers(); self.wfile.write(b)
        def _body(self):
            n = int(self.headers.get("Content-Length") or 0)
            try: return json.loads(self.rfile.read(n) or b"{}")
            except Exception: return {}
        def do_GET(self):
            u = urllib.parse.urlparse(self.path); p = u.path
            if p == "/":
                return self._send(200, PAGE.replace("__NAME__", html.escape(cfg["name"])).replace("__TAGLINE__", html.escape(cfg["tagline"])), "text/html; charset=utf-8")
            if p == "/api/health":
                return self._send(200, {"app": cfg["name"], "version": VERSION, "root": root, "pid": os.getpid(), "at": now()})
            if p == "/api/status":
                models = ollama_models()
                return self._send(200, {"app": cfg["name"], "ollama": {"ok": bool(models), "endpoint": OLLAMA, "models": models},
                                        "model": pick_model(root, cfg, models), "discerner": probe(DISCERNER + "/"), "at": now()})
            if p == "/api/apps":
                apps = discover(root)
                try: os.listdir(root)
                except OSError as e: return self._send(200, {"root": root, "count": 0, "playable": 0, "apps": [], "error": "folder not readable by this process (macOS privacy?): %s" % e})
                return self._send(200, {"root": root, "count": len(apps), "playable": sum(a["playable"] for a in apps),
                                        "root_docs": root_docs(root), "apps": apps})
            if p == "/api/run-all":
                return self._send(200, SWEEP.state)
            if p.startswith("/files/"):
                rel = urllib.parse.unquote(p[len("/files/"):])
                fp = os.path.realpath(os.path.join(root, rel))
                if not (fp == os.path.realpath(root) or fp.startswith(os.path.realpath(root) + os.sep)) or any(h in fp.lower() for h in SECRET_HINTS):
                    return self._send(403, {"error": "outside folder or sensitive"})
                if os.path.isdir(fp):
                    items = "".join('<li><a href="%s">%s</a></li>' % (urllib.parse.quote(e.name + ("/" if e.is_dir() else "")), html.escape(e.name)) for e in _entries(fp) if not e.name.startswith("."))
                    return self._send(200, "<meta charset=utf-8><h3>%s</h3><ul>%s</ul>" % (html.escape(rel), items), "text/html; charset=utf-8")
                if not os.path.isfile(fp): return self._send(404, {"error": "not found"})
                ct = mimetypes.guess_type(fp)[0] or "application/octet-stream"
                if fp.endswith((".md", ".txt", ".json", ".jsonl", ".sh", ".command", ".js", ".py")): ct = "text/plain; charset=utf-8"
                with open(fp, "rb") as f: return self._send(200, f.read(), ct)
            return self._send(404, {"error": "not found"})
        def do_POST(self):
            p = urllib.parse.urlparse(self.path).path; b = self._body()
            if p == "/api/play":
                apps = {a["id"]: a for a in discover(root)}
                a = apps.get(b.get("id"))
                if not a: return self._send(404, {"error": "unknown app"})
                model = b.get("model") or pick_model(root, cfg)
                if not model: return self._send(503, {"error": "no local Ollama model at " + OLLAMA})
                try: return self._send(200, dict(ollama_generate(model, play_prompt(cfg, root, a, b.get("ask"))), id=a["id"]))
                except Exception as e: return self._send(502, {"error": str(e)[:300]})
            if p == "/api/ask":
                model = b.get("model") or pick_model(root, cfg)
                try: return self._send(200, ollama_generate(model, b.get("prompt") or "Say hello.", int(b.get("num_predict") or 200)))
                except Exception as e: return self._send(502, {"error": str(e)[:300]})
            if p == "/api/run-all":
                model = pick_model(root, cfg)
                if not model: return self._send(503, {"error": "no local model"})
                return self._send(200, SWEEP.start(cfg, root, model, b.get("limit")))
            return self._send(404, {"error": "not found"})
    return H

def already_running(port, name):
    try:
        return http_json("http://127.0.0.1:%d/api/health" % port, timeout=1.5).get("app") == name
    except Exception:
        return False

def free_port(start):
    for p in range(start, start + 40):
        if p in RESERVED_PORTS: continue
        with socket.socket() as s:
            try: s.bind(("127.0.0.1", p)); return p
            except OSError: continue
    raise SystemExit("no free port near %d" % start)

def open_browser(url):
    for cmd in (["open", url], ["xdg-open", url]):
        try: subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); return
        except OSError: continue

def serve(cfg, root, port, open_ui):
    if already_running(port, cfg["name"]):
        print("%s already running at http://127.0.0.1:%d" % (cfg["name"], port))
        if open_ui: open_browser("http://127.0.0.1:%d/" % port)
        return
    port = port if port not in RESERVED_PORTS else free_port(port + 1)
    try:
        srv = ThreadingHTTPServer(("127.0.0.1", port), make_handler(cfg, root))
    except OSError:
        port = free_port(port + 1); srv = ThreadingHTTPServer(("127.0.0.1", port), make_handler(cfg, root))
    url = "http://127.0.0.1:%d/" % port
    print("%s %s serving %s  (root=%s, ollama=%s)" % (cfg["name"], VERSION, url, root, OLLAMA), flush=True)
    if open_ui: threading.Timer(0.8, open_browser, args=(url,)).start()
    try: srv.serve_forever()
    except KeyboardInterrupt: pass

def cli(cfg, root):
    apps = discover(root); model = pick_model(root, cfg)
    while True:
        print("\n== %s · %d apps · model %s ==" % (cfg["name"], len(apps), model))
        for i, a in enumerate(apps, 1): print("%3d. %s" % (i, a["id"]))
        c = input("number to play, 'a' play all, 'q' quit > ").strip().lower()
        if c in ("q", ""): return
        sel = apps if c == "a" else [apps[int(c) - 1]] if c.isdigit() and 0 < int(c) <= len(apps) else []
        for a in sel:
            print("\n▶ %s" % a["id"])
            try: print(ollama_generate(model, play_prompt(cfg, root, a), 200)["response"])
            except Exception as e: print("error:", e)

def main():
    ap = argparse.ArgumentParser(description="Multi-faceted local-Ollama launcher")
    ap.add_argument("--config"); ap.add_argument("--root"); ap.add_argument("--port", type=int)
    for m in ("headless", "cli", "test", "run-all", "list", "no-browser"): ap.add_argument("--" + m, action="store_true")
    ap.add_argument("--limit", type=int); ap.add_argument("--ask")
    a = ap.parse_args()
    here = os.path.dirname(os.path.abspath(__file__))
    cfg = json.load(open(a.config or os.path.join(here, "app.json"), encoding="utf-8"))
    root = os.path.abspath(a.root or os.path.join(here, "..", "..", ".."))
    port = a.port or int(os.environ.get(cfg["port_env"], cfg["port"]))
    if a.list:
        apps = discover(root); print(json.dumps({"root": root, "count": len(apps), "apps": [x["id"] for x in apps]}, indent=1)); return
    if a.test:
        apps = discover(root); models = ollama_models(); model = pick_model(root, cfg, models)
        res = {"app": cfg["name"], "version": VERSION, "root": root, "subapps": len(apps),
               "playable": sum(x["playable"] for x in apps), "with_play_html": sum(1 for x in apps if x["entry"]),
               "ollama": {"endpoint": OLLAMA, "ok": bool(models), "models": models}, "model": model,
               "discerner": probe(DISCERNER + "/")}
        if model:
            target = next((x for x in apps if x["entry"]), apps[0] if apps else None)
            try:
                r = ollama_generate(model, play_prompt(cfg, root, target, a.ask) if target else (a.ask or "Say OK."), 120)
                res["live_play"] = {"app": target["id"] if target else None, **r}
            except Exception as e:
                res["live_play"] = {"error": str(e)[:300]}
        print(json.dumps(res, indent=1, ensure_ascii=False)); sys.exit(0 if res.get("live_play", {}).get("response") else 1)
    if a.run_all:
        model = pick_model(root, cfg)
        if not model: sys.exit("no local Ollama model at " + OLLAMA)
        st = SWEEP.start(cfg, root, model, a.limit); print("sweep started: %d apps, model %s, log %s" % (st["total"], model, st["log"]), flush=True)
        last = -1
        while SWEEP.state.get("running"):
            time.sleep(1)
            if SWEEP.state["done"] != last:
                last = SWEEP.state["done"]; r = SWEEP.state["results"][-1] if SWEEP.state["results"] else None
                if r: print("[%d/%d] %s %s" % (last, st["total"], "ok" if r["ok"] else "FAIL", r["id"]), flush=True)
        print(json.dumps({k: SWEEP.state.get(k) for k in ("total", "ok", "failed", "model", "log", "started", "finished")}, indent=1)); return
    if a.cli: return cli(cfg, root)
    serve(cfg, root, port, open_ui=not (a.headless or a.no_browser))

if __name__ == "__main__":
    main()
