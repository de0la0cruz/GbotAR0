#!/usr/bin/env python3
"""GbotAR0 Discerner (GAR-82) - live implementation of SOP-AppCreationModusOperandi.md section 5.

Schema in : gbotar0.discerner.event/v1
Schema out: gbotar0.discerner.classification/v1  (wrapped in gbotar0.discerner.filing/v1)

- Ingests events from inbox/*.json and from HTTP POST 127.0.0.1:<port>/discern
- Classifies each event as (a) new master-task-list item, (b) MO/SOP update, (c) other (+subtype)
- Classify-only model step via local Ollama (http://127.0.0.1:11434, host default model from
  ollama-local.env); deterministic keyword fallback when Ollama is busy/unreachable/invalid.
- Files write-forward, append-only JSONL + MD records into GbotAR0/00-Olympus/discerner/filed/ and
  Chaucer/ollama-qwen-sync/discerner/filed/. Never edits, moves or deletes anything else.
- Stdlib only; Python 3.9+. Binds 127.0.0.1 only.
"""
import datetime
import hashlib
import json
import os
import re
import sys
import threading
import time
import urllib.request
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

VERSION = "1.0.0-GAR-82"
EVENT_SCHEMA = "gbotar0.discerner.event/v1"
CLASS_SCHEMA = "gbotar0.discerner.classification/v1"
FILING_SCHEMA = "gbotar0.discerner.filing/v1"
HERE = os.path.dirname(os.path.abspath(__file__))
SUBTYPES = ["app-state", "reference-artifact", "ledger-event", "sub-app-change", "isolated-room", "hold-skip"]
TZ_NAME = "America/Detroit"
MAX_TEXT = 600
CONF_FLOOR = 0.5

ROUTE_C = {
    "app-state": ("GbotAR0", "apps/<app>/", "append"),
    "sub-app-change": ("GbotAR0", "apps/<app>/", "append"),
    "reference-artifact": ("GbotAR0", "apps/<app>/REFERENCE.md", "append"),
    "ledger-event": ("GbotAR0", "apps/master-task-list/cosmos-ledger-proposals/", "create-new-file"),
    "isolated-room": ("GbotAR0", "apps/master-task-list/ai-activity/", "append"),
    "hold-skip": ("GbotAR0", "apps/discerner/holds/", "create-new-file"),
}

SECRET_PATTERNS = [
    re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"sk-[A-Za-z0-9_\-]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"xox[abprs]-[A-Za-z0-9\-]{10,}"),
    re.compile(r"(?i)bearer\s+[A-Za-z0-9._\-]{20,}"),
    re.compile(r"(?i)(password|passwd|secret|api[_-]?key|token)\s*[:=]\s*\S+"),
    re.compile(r"AG_NG_GITHUB_TOKEN\s*[:=]\s*\S+"),
    re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
]


def now_iso():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def redact(s):
    hits = 0
    if not isinstance(s, str):
        s = "" if s is None else str(s)
    for p in SECRET_PATTERNS:
        s, n = p.subn("[REDACTED]", s)
        hits += n
    return s[:MAX_TEXT], hits


def load_env_file(path):
    env = {}
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                m = re.match(r"\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)=(.*)$", line)
                if m and not line.lstrip().startswith("#"):
                    env[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    except OSError:
        pass
    return env


def find_chaucer_sync():
    cands = []
    if os.environ.get("DISCERNER_CHAUCER_SYNC"):
        cands.append(os.environ["DISCERNER_CHAUCER_SYNC"])
    gb_root = os.path.abspath(os.path.join(HERE, "..", ".."))
    parent = os.path.dirname(gb_root)
    home = os.path.expanduser("~")
    for base in (os.path.join(parent, "Chaucer"), os.path.join(parent, "chaucer"),
                 os.path.join(home, "Desktop", "Chaucer"), "/workspace/chaucer"):
        cands.append(os.path.join(base, "ollama-qwen-sync"))
    for c in cands:
        if os.path.isdir(c):
            return c
    return None


class Config:
    def __init__(self):
        self.gb_root = os.path.abspath(os.path.join(HERE, "..", ".."))
        self.chaucer_sync = find_chaucer_sync()
        env = load_env_file(os.path.join(self.chaucer_sync, "ollama-local.env")) if self.chaucer_sync else {}
        self.host = os.environ.get("DISCERNER_HOST") or env.get("CHAUCER_HOST_ROLE") or "other"
        self.ollama = (os.environ.get("OLLAMA_BASE_URL") or env.get("OLLAMA_BASE_URL") or "http://127.0.0.1:11434").rstrip("/")
        self.model = os.environ.get("GBOTAR0_OLLAMA_MODEL") or env.get("GBOTAR0_OLLAMA_MODEL") or "qwen2.5:1.5b-instruct"
        self.port = int(os.environ.get("DISCERNER_PORT", "8795"))
        self.ollama_timeout = float(os.environ.get("DISCERNER_OLLAMA_TIMEOUT", "75"))
        self.busy_wait = float(os.environ.get("DISCERNER_BUSY_WAIT", "2"))
        self.inbox = os.path.join(HERE, "inbox")
        self.filed_gb = os.path.join(HERE, "filed")
        self.filed_ch = os.path.join(self.chaucer_sync, "discerner", "filed") if self.chaucer_sync else None
        # box: remember machine id only if the launcher exported it
        self.machine_id = os.environ.get("DISCERNER_MACHINE_ID")


# ---------------------------------------------------------------- classification

KW = {
    "b": [r"\bsop\b", r"modus operandi", r"standing (rule|instruction|order)", r"standard operating procedure",
          r"from now on", r"\balways\b", r"\bnever\b", r"going forward", r"\brules?\b", r"\bpolicy\b", r"\bprotocol\b"],
    "a": [r"\b(create|build|add|make|scaffold|write|set up|setup|implement|publish|post|upload|fix|offload|clean ?up)\b",
          r"\bto-?do\b", r"\btask\b", r"\bneed(s)? to\b", r"\bremember to\b", r"\bplease\b", r"\bnew (app|item|feature)\b",
          r"\bmust\b", r"\bshould\b", r"\bwe need\b"],
    "ledger-event": [r"cosmos", r"blockchain", r"double[- ]ledger", r"\bledger\b"],
    "isolated-room": [r"ai-activity", r"edgar-messages", r"swear", r"isolated room"],
    "sub-app-change": [r"sub-?app", r"consolidat", r"new app folder", r"app folder"],
    "app-state": [r"\bstatus\b", r"\bhealth\b", r"is (running|live|up|down|done|complete)", r"\bcompleted?\b",
                  r"\bverified\b", r"\bpassed\b", r"\bfailed\b", r"\bstalled\b", r"\bblocked\b", r"\bdeployed\b"],
    "reference-artifact": [r"\breference\b", r"\bdocument\b", r"\btranscript\b", r"\bdocs?\b", r"\battachment\b",
                           r"\bartifact\b", r"\breadme\b", r"\bfile\b"],
}


def _hits(text, pats):
    return sum(1 for p in pats if re.search(p, text, re.I))


def deterministic_classify(text, kind):
    t = text.lower()
    sc = {k: _hits(t, v) for k, v in KW.items()}
    labels = []
    # (b) wins when an SOP/MO instruction is evident
    b_strong = bool(re.search(r"\bsop\b|modus operandi|standing (rule|instruction|order)|standard operating procedure", t))
    if sc["ledger-event"]:
        labels.append(("c", "ledger-event", min(0.9, 0.6 + 0.1 * sc["ledger-event"]), "ledger keywords present; proposal only"))
    if sc["isolated-room"]:
        labels.append(("c", "isolated-room", min(0.9, 0.6 + 0.1 * sc["isolated-room"]), "isolated-room keywords present"))
    if b_strong or (sc["b"] >= 2 and sc["b"] >= sc["a"]):
        labels.append(("b", None, min(0.9, 0.6 + 0.1 * sc["b"]), "SOP/modus-operandi/standing-rule language"))
    elif sc["a"] >= 2 or (sc["a"] == 1 and kind in ("prompt", "message", "transcription")):
        if not labels:
            labels.append(("a", None, min(0.85, 0.5 + 0.1 * sc["a"]), "imperative/task language indicates a new work item"))
    if not labels:
        for sub in ("sub-app-change", "app-state", "reference-artifact"):
            if sc[sub]:
                labels.append(("c", sub, min(0.8, 0.5 + 0.1 * sc[sub]), "%s keywords present" % sub))
                break
    if not labels:
        labels.append(("c", "hold-skip", 0.3, "insufficient information to classify honestly"))
    return labels


SYSTEM_PROMPT = (
    "You are the GbotAR0 Discerner. Classify ONE event. Classes: "
    "a = a NEW master task list item (new work to be done); "
    "b = an update to the modus operandi or an SOP (a standing rule/instruction); "
    "c = another category with a subtype, one of: app-state (state of an existing app), reference-artifact "
    "(reference material), ledger-event (Cosmos/blockchain ledger), sub-app-change (create/update a sub-app), "
    "isolated-room (ai-activity/edgar-messages), hold-skip (not enough information). "
    "Never guess: if unclear use class c with subtype hold-skip and low confidence. "
    'Reply with ONLY JSON: {"labels":[{"class":"a|b|c","subtype":null or one subtype,"confidence":0.0-1.0,'
    '"rationale":"short reason"}]}'
)


class Discerner:
    def __init__(self, cfg):
        self.cfg = cfg
        self.write_lock = threading.Lock()
        self.model_lock = threading.Lock()
        self.seen = set()
        self.counts = {"total": 0, "ollama": 0, "fallback": 0, "a": 0, "b": 0, "c": 0}
        self.started = now_iso()
        self.last_ollama_ok = None
        self.last_error = None
        self._load_seen()

    def _filed_dirs(self):
        dirs = [self.cfg.filed_gb]
        if self.cfg.filed_ch:
            dirs.append(self.cfg.filed_ch)
        return dirs

    def _load_seen(self):
        try:
            for fn in os.listdir(self.cfg.filed_gb):
                if fn.endswith(".jsonl"):
                    with open(os.path.join(self.cfg.filed_gb, fn), "r", encoding="utf-8") as f:
                        for line in f:
                            m = re.search(r'"eventId":\s*"([^"]+)"', line)
                            if m:
                                self.seen.add(m.group(1))
        except OSError:
            pass

    # -- ollama
    def ask_ollama(self, text, kind, source):
        if not self.model_lock.acquire(timeout=self.cfg.busy_wait):
            return None, "ollama busy (model lock held > %ss)" % self.cfg.busy_wait
        try:
            body = json.dumps({
                "model": self.cfg.model, "stream": False, "format": "json", "keep_alive": "30m",
                "options": {"temperature": 0, "num_predict": 260},
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": "kind=%s actor=%s\nevent: %s" % (kind, source.get("actor"), text)},
                ]}).encode()
            req = urllib.request.Request(self.cfg.ollama + "/api/chat", data=body,
                                         headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=self.cfg.ollama_timeout) as r:
                out = json.loads(r.read().decode())
            content = (out.get("message") or {}).get("content", "")
            m = re.search(r"\{.*\}", content, re.S)
            data = json.loads(m.group(0)) if m else None
            labels = self._validate(data)
            if not labels:
                return None, "ollama returned invalid classification"
            self.last_ollama_ok = now_iso()
            return labels, None
        except Exception as e:  # noqa
            return None, "ollama error: %s" % (str(e)[:160])
        finally:
            self.model_lock.release()

    @staticmethod
    def _validate(data):
        if not isinstance(data, dict):
            return None
        raw = data.get("labels")
        if isinstance(raw, dict):
            raw = [raw]
        if not isinstance(raw, list) or not raw or len(raw) > 3:
            return None
        out = []
        for l in raw:
            if not isinstance(l, dict):
                return None
            c = str(l.get("class", "")).strip().lower().strip("()")
            if c not in ("a", "b", "c"):
                return None
            sub = l.get("subtype")
            sub = sub.strip().lower() if isinstance(sub, str) and sub.strip() and sub.lower() != "null" else None
            if c == "c" and sub not in SUBTYPES:
                return None
            if c != "c":
                sub = None
            try:
                conf = max(0.0, min(1.0, float(l.get("confidence", 0))))
            except (TypeError, ValueError):
                return None
            rat, _ = redact(str(l.get("rationale", ""))[:200])
            out.append((c, sub, conf, rat or "model rationale empty"))
        return out

    def classify(self, text, kind, source, mode):
        method, reason, labels = "deterministic-fallback", None, None
        if mode != "deterministic":
            labels, reason = self.ask_ollama(text, kind, source)
            if labels:
                method = "ollama"
        if not labels:
            labels = deterministic_classify(text, kind)
            if mode == "deterministic":
                reason = "mode=deterministic requested"
        else:
            # rigor cross-check: a small local model may be overconfident. When strong keyword evidence
            # (>=0.8) names a different class/subtype than the model's labels, the rule label wins and the
            # model's labels are preserved in the fallback reason (no silent drop).
            det = [l for l in deterministic_classify(text, kind) if l[2] >= 0.8]
            mkeys = set((l[0], l[1]) for l in labels)
            if det and not any((l[0], l[1]) in mkeys for l in det):
                reason = "rule cross-check overrode model labels %s" % json.dumps(sorted([str(k) for k in mkeys]))
                labels, method = det, "rule-override"
        # SOP 5.4: low confidence -> (c) hold-skip
        final = []
        for c, sub, conf, rat in labels:
            if conf < CONF_FLOOR:
                final.append(("c", "hold-skip", conf, "low confidence (%.2f) -> hold-skip; %s" % (conf, rat)))
            else:
                final.append((c, sub, conf, rat))
        if len(final) > 1 and any(l[1] == "hold-skip" for l in final):
            final = [l for l in final if l[1] != "hold-skip"] or final[:1]
        return final, method, reason

    # -- routes
    @staticmethod
    def routes_for(labels):
        routes = []
        for c, sub, _, _ in labels:
            if c == "a":
                routes.append({"tree": "GbotAR0", "path": "apps/master-task-list/", "op": "append",
                               "via": "append-task.js --add (follow-on worker; not applied by Discerner)"})
            elif c == "b":
                routes.append({"tree": "GbotAR0", "path": "SOP-*.md | apps/master-task-list/modus-operandi.md | sops.md",
                               "op": "update-dated-entry", "via": "follow-on worker; not applied by Discerner"})
            else:
                tree, path, op = ROUTE_C[sub]
                routes.append({"tree": tree, "path": path, "op": op, "via": "follow-on worker; not applied by Discerner"})
        return routes

    # -- main entry
    def discern(self, ev, mode="auto"):
        errs = []
        if not isinstance(ev, dict):
            raise ValueError("event must be a JSON object")
        payload = ev.get("payload") if isinstance(ev.get("payload"), dict) else {}
        raw_text = payload.get("summary") or payload.get("action") or ev.get("text") or ev.get("summary") or ""
        if not str(raw_text).strip():
            errs.append("no payload.summary/action/text")
        text, nred = redact(str(raw_text))
        action, nred2 = redact(str(payload.get("action", "")))
        src = ev.get("source") if isinstance(ev.get("source"), dict) else {}
        source = {
            "host": src.get("host") or self.cfg.host, "machineId": src.get("machineId") or self.cfg.machine_id,
            "channel": src.get("channel") or "other", "actor": src.get("actor") or "other-agent",
            "app": src.get("app") or "other"}
        kind = ev.get("kind") if ev.get("kind") in ("prompt", "action", "message", "transcription", "system-event") else "message"
        event_id = str(ev.get("eventId") or uuid.uuid4())
        event_id = re.sub(r"[^A-Za-z0-9\-_.]", "", event_id)[:64] or str(uuid.uuid4())
        if event_id in self.seen:
            return {"status": "duplicate", "eventId": event_id}
        norm = {
            "schema": EVENT_SCHEMA, "eventId": event_id, "observedAt": ev.get("observedAt") or now_iso(),
            "timezone": TZ_NAME, "source": source, "kind": kind,
            "payload": {"summary": text, "textRef": redact(str(payload.get("textRef", "")))[0] or None, "action": action or None},
            "related": ev.get("related") if isinstance(ev.get("related"), dict) else {"taskIds": [], "sopIds": [], "appIds": []},
        }
        if errs:
            labels = [("c", "hold-skip", 0.0, "; ".join(errs))]
            method, reason = "rejected-input", "; ".join(errs)
        else:
            labels, method, reason = self.classify(text, kind, source, mode)
        cls = {
            "schema": CLASS_SCHEMA, "eventId": event_id, "classifiedAt": now_iso(), "timezone": TZ_NAME,
            "host": self.cfg.host, "model": {"endpoint": self.cfg.ollama, "name": self.cfg.model},
            "labels": [{"class": c, "subtype": s, "confidence": round(cf, 2), "rationale": r} for c, s, cf, r in labels],
            "routes": self.routes_for(labels),
            "guardrails": {"writeForwardOnly": True, "noUndo": True, "zeroDeletions": True, "forcePush": False},
        }
        rec = {
            "schema": FILING_SCHEMA, "eventId": event_id, "discernerVersion": VERSION, "host": self.cfg.host, "pid": os.getpid(),
            "method": method, "fallbackReason": reason if method != "ollama" else None,
            "secretsRedacted": nred + nred2, "applied": False,
            "note": "filing record only; follow-on worker applies routes per SOP 5.5",
            "event": norm, "classification": cls,
        }
        self._file(rec)
        with self.write_lock:
            self.seen.add(event_id)
            self.counts["total"] += 1
            self.counts["ollama" if method == "ollama" else "fallback"] += 1
            for c, _, _, _ in labels:
                self.counts[c] += 1
        return {"status": "filed", "eventId": event_id, "method": method, "fallbackReason": rec["fallbackReason"],
                "labels": cls["labels"], "routes": cls["routes"], "host": self.cfg.host, "model": self.cfg.model}

    def _file(self, rec):
        day = datetime.date.today().isoformat()
        line = json.dumps(rec, ensure_ascii=False, separators=(",", ":")) + "\n"
        labs = ", ".join("(%s%s %.2f)" % (l["class"], "/" + l["subtype"] if l["subtype"] else "", l["confidence"])
                         for l in rec["classification"]["labels"])
        md = "- `%s` %s | host=%s | via=%s | **%s** | %s\n" % (
            rec["classification"]["classifiedAt"], rec["eventId"], rec["host"], rec["method"], labs,
            rec["event"]["payload"]["summary"].replace("\n", " ")[:160])
        with self.write_lock:
            for d in self._filed_dirs():
                try:
                    os.makedirs(d, exist_ok=True)
                    with open(os.path.join(d, day + ".jsonl"), "a", encoding="utf-8") as f:
                        f.write(line)
                        f.flush()
                        os.fsync(f.fileno())
                    mdp = os.path.join(d, day + ".md")
                    new = not os.path.exists(mdp)
                    with open(mdp, "a", encoding="utf-8") as f:
                        if new:
                            f.write("# Discerner filings %s (append-only, GAR-82)\n\n" % day)
                        f.write(md)
                except OSError as e:
                    self.last_error = "file error %s: %s" % (d, e)
                    log("ERROR " + self.last_error)

    def health(self):
        ol = None
        try:
            with urllib.request.urlopen(self.cfg.ollama + "/api/tags", timeout=3) as r:
                names = [m.get("name") for m in json.loads(r.read().decode()).get("models", [])]
            ol = {"reachable": True, "modelInstalled": self.cfg.model in names, "installed": len(names)}
        except Exception as e:  # noqa
            ol = {"reachable": False, "error": str(e)[:100]}
        return {"ok": True, "service": "gbotar0-discerner", "version": VERSION, "schema": EVENT_SCHEMA, "host": self.cfg.host,
                "pid": os.getpid(), "port": self.cfg.port, "endpoint": "http://127.0.0.1:%d/discern" % self.cfg.port,
                "ollama": dict(ol, endpoint=self.cfg.ollama, model=self.cfg.model, lastOk=self.last_ollama_ok),
                "paths": {"inbox": self.cfg.inbox, "filedGbotAR0": self.cfg.filed_gb, "filedChaucer": self.cfg.filed_ch},
                "counts": self.counts, "started": self.started, "now": now_iso(), "lastError": self.last_error}


def log(msg):
    sys.stdout.write("%s %s\n" % (now_iso(), msg))
    sys.stdout.flush()


def inbox_loop(d):
    os.makedirs(d.cfg.inbox, exist_ok=True)
    done = {}
    while True:
        try:
            for fn in sorted(os.listdir(d.cfg.inbox)):
                if not fn.endswith(".json") or fn in done:
                    continue
                p = os.path.join(d.cfg.inbox, fn)
                try:
                    with open(p, "rb") as f:
                        raw = f.read()
                except OSError:
                    continue
                sha = hashlib.sha256(raw).hexdigest()
                try:
                    ev = json.loads(raw.decode("utf-8"))
                    if isinstance(ev, dict) and not ev.get("eventId"):
                        ev["eventId"] = "inbox-" + sha[:32]
                    r = d.discern(ev, mode=(ev.get("mode") if isinstance(ev, dict) else "auto") or "auto")
                except Exception as e:  # noqa
                    r = d.discern({"eventId": "inbox-bad-" + sha[:24], "kind": "system-event", "source": {"actor": "other-agent"},
                                   "payload": {"summary": "inbox file %s rejected: %s" % (fn, str(e)[:100])}}, mode="deterministic")
                done[fn] = sha
                log("inbox %s -> %s %s" % (fn, r.get("status"), json.dumps(r.get("labels"))))
        except Exception as e:  # noqa
            d.last_error = "inbox loop: %s" % e
        time.sleep(2)


def make_handler(d):
    class H(BaseHTTPRequestHandler):
        server_version = "GbotAR0-Discerner/" + VERSION

        def log_message(self, fmt, *a):
            pass

        def _send(self, code, obj):
            b = json.dumps(obj, ensure_ascii=False).encode()
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)

        def do_GET(self):
            if self.path.split("?")[0] in ("/health", "/healthz", "/"):
                self._send(200, d.health())
            else:
                self._send(404, {"error": "not found", "endpoints": ["GET /health", "POST /discern"]})

        def do_POST(self):
            if self.path.split("?")[0] != "/discern":
                return self._send(404, {"error": "not found"})
            try:
                n = int(self.headers.get("Content-Length", "0"))
                if n <= 0 or n > 256 * 1024:
                    return self._send(413, {"error": "body size invalid"})
                ev = json.loads(self.rfile.read(n).decode("utf-8"))
                mode = ev.get("mode", "auto") if isinstance(ev, dict) else "auto"
                self._send(200, d.discern(ev, mode=mode))
            except ValueError as e:
                self._send(400, {"error": str(e)})
            except Exception as e:  # noqa
                d.last_error = "post: %s" % e
                self._send(500, {"error": str(e)[:200]})
    return H


def main():
    cfg = Config()
    d = Discerner(cfg)
    os.makedirs(cfg.inbox, exist_ok=True)
    os.makedirs(cfg.filed_gb, exist_ok=True)
    log("discerner %s host=%s model=%s ollama=%s port=%d chaucer_filed=%s pid=%d" % (
        VERSION, cfg.host, cfg.model, cfg.ollama, cfg.port, cfg.filed_ch, os.getpid()))
    threading.Thread(target=inbox_loop, args=(d,), daemon=True).start()
    srv = ThreadingHTTPServer(("127.0.0.1", cfg.port), make_handler(d))
    srv.daemon_threads = True
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
