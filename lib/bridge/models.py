"""Model-mesh tools for the ping bridge (/bridge/mcp): models_list, model_generate.

Calls Ollama on the registered hosts (config/model-mesh.hosts.json) only.
Remote hosts are reached over Tailscale (DELACRUZ identity) and get the header
"Host: localhost", because Ollama answers 403 when the Host header is the
MagicDNS name. "think": false is sent so reasoning models do not spend the
token budget on hidden thinking. No bearer, no arbitrary URL, no shell.
"""
from __future__ import annotations

import json
import os
import re
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from private_addresses import PLACEHOLDER, expand

REGISTRY_REL = Path("config") / "model-mesh.hosts.json"
HOST_ALIASES = {
    "mac-mini": "mini",
    "macmini": "mini",
    "mac-studio": "studio",
    "macstudio": "studio",
    "macbook-air": "air",
    "macbookair": "air",
}
_NAME_OK = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:/+-]{0,127}$")
_EMBED_HINTS = ("embed", "bge-", "nomic")

FIX = {
    "UNKNOWN_HOST": "host must be one of the registry keys in config/model-mesh.hosts.json",
    "HOST_DISABLED": "set enabled=true for that host in config/model-mesh.hosts.json, then gbotar0 bridge up --reload",
    "HOST_OFFLINE": "host or its Ollama is not reachable over Tailscale; check the host is on and Ollama is running",
    "OLLAMA_FORBIDDEN": "Ollama refused the Host header; keep host_header=localhost for that host in config/model-mesh.hosts.json",
    "MODEL_NOT_FOUND": "run models_list for that host and pick an installed model",
    "BAD_PROMPT": "prompt must be non-empty text",
    "BAD_MODEL": "model name has unexpected characters",
    "TIMEOUT": "model did not answer in time (cold 70B load can be slow); raise timeout_s or retry once it is warm",
    "OLLAMA_ERROR": "Ollama returned an error; see detail",
    "REGISTRY_MISSING": "config/model-mesh.hosts.json is missing or unreadable",
    "ADDRESS_MISSING": "that host is not in this machine's private address note, ~/.gbotar0/private-addresses.env",
    "NO_MODELS": "that host's Ollama has no generation model installed",
}


def home() -> Path:
    return Path(os.environ.get("GBOTAR0_HOME", Path(__file__).resolve().parents[2]))


def registry_path() -> Path:
    return Path(os.environ.get("MODEL_MESH_HOSTS", str(home() / REGISTRY_REL)))


def load_registry() -> dict:
    path = registry_path()
    data = json.loads(expand(path.read_text(encoding="utf-8")))
    if not isinstance(data, dict) or not isinstance(data.get("hosts"), dict):
        raise ValueError("registry has no hosts")
    data.setdefault("defaults", {})
    return data


def _fail(code: str, **extra: Any) -> dict:
    card = {"ok": False, "code": code, "fix": FIX.get(code, "")}
    card.update(extra)
    return card


def _norm_host(host: str) -> str:
    key = (host or "").strip().lower()
    return HOST_ALIASES.get(key, key)


def _request(url: str, host_header: str | None, timeout: float, body: dict | None = None) -> tuple[int, Any]:
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url, data=data, method="POST" if data is not None else "GET")
    if data is not None:
        req.add_header("Content-Type", "application/json")
    if host_header:
        req.add_header("Host", host_header)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
            status = resp.status
    except urllib.error.HTTPError as exc:
        raw = exc.read() or b""
        status = exc.code
    try:
        parsed = json.loads(raw.decode("utf-8")) if raw else {}
    except (UnicodeDecodeError, json.JSONDecodeError):
        parsed = {"error": raw[:200].decode("utf-8", "replace")}
    return status, parsed


def _is_generation_model(row: dict) -> bool:
    name = str(row.get("name") or "").lower()
    caps = row.get("capabilities")
    if isinstance(caps, list) and caps and "completion" not in caps:
        return False
    return not any(h in name for h in _EMBED_HINTS)


def _model_rows(tags: Any) -> list[dict]:
    rows = tags.get("models") if isinstance(tags, dict) else None
    out = []
    for row in rows or []:
        if not isinstance(row, dict):
            continue
        details = row.get("details") if isinstance(row.get("details"), dict) else {}
        out.append({
            "name": row.get("name"),
            "size_gb": round((row.get("size") or 0) / 1e9, 2),
            "parameter_size": details.get("parameter_size"),
            "quantization": details.get("quantization_level"),
            "_size": row.get("size") or 0,
            "_gen": _is_generation_model(row),
        })
    return out


def largest_model(rows: list[dict]) -> str | None:
    gen = [r for r in rows if r["_gen"]] or rows
    if not gen:
        return None
    return max(gen, key=lambda r: r["_size"]).get("name")


def _public(rows: list[dict]) -> list[dict]:
    return [{k: v for k, v in r.items() if not k.startswith("_")} for r in rows]


def probe_host(name: str, cfg: dict, timeout: float) -> dict:
    card: dict = {
        "host": name,
        "label": cfg.get("label", name),
        "url": cfg.get("url"),
        "enabled": bool(cfg.get("enabled", True)),
    }
    if not card["enabled"]:
        card.update({"ok": False, "state": "DISABLED", "code": "HOST_DISABLED"})
        return card
    if PLACEHOLDER.search(str(cfg.get("url"))):
        card.update({"ok": False, "state": "NO_ADDRESS", "code": "ADDRESS_MISSING"})
        return card
    t0 = time.time()
    try:
        status, body = _request(str(cfg.get("url")).rstrip("/") + "/api/tags", cfg.get("host_header"), timeout)
    except Exception as exc:  # URLError, timeout, connection refused
        card.update({
            "ok": False,
            "state": "OFFLINE",
            "code": "HOST_OFFLINE",
            "detail": type(exc).__name__,
            "latency_s": round(time.time() - t0, 2),
        })
        return card
    card["latency_s"] = round(time.time() - t0, 2)
    if status == 403:
        card.update({"ok": False, "state": "FORBIDDEN", "code": "OLLAMA_FORBIDDEN"})
        return card
    if status != 200:
        card.update({"ok": False, "state": "ERROR", "code": "OLLAMA_ERROR", "http": status})
        return card
    rows = _model_rows(body)
    try:
        _s, ver = _request(str(cfg.get("url")).rstrip("/") + "/api/version", cfg.get("host_header"), timeout)
        card["ollama_version"] = ver.get("version") if isinstance(ver, dict) else None
    except Exception:
        card["ollama_version"] = None
    largest = largest_model(rows)
    preferred = cfg.get("preferred_model")
    names = [r["name"] for r in rows]
    default = preferred if preferred in names else largest
    card.update({
        "ok": True,
        "state": "ONLINE",
        "models_n": len(rows),
        "largest_model": largest,
        "default_model": default,
        "preferred_model": preferred if preferred in names else None,
        "models": _public(sorted(rows, key=lambda r: -r["_size"])),
    })
    return card


def models_list(host: str = "") -> dict:
    """List models per registered host. Unreachable hosts report OFFLINE, never raise."""
    try:
        reg = load_registry()
    except Exception as exc:
        return _fail("REGISTRY_MISSING", detail=type(exc).__name__, path=str(registry_path()))
    hosts = reg["hosts"]
    timeout = float(reg["defaults"].get("probe_timeout_s", 6))
    if host:
        key = _norm_host(host)
        if key not in hosts:
            return _fail("UNKNOWN_HOST", host=host, known_hosts=sorted(hosts))
        names = [key]
    else:
        names = list(hosts)
    results = [probe_host(n, hosts[n], timeout) for n in names]
    return {
        "ok": True,
        "registry": str(registry_path()),
        "hosts": results,
        "online": [r["host"] for r in results if r.get("ok")],
        "offline": [r["host"] for r in results if not r.get("ok")],
    }


def _clamp_int(value: Any, default: int, lo: int, hi: int) -> int:
    try:
        n = int(value)
    except (TypeError, ValueError):
        n = default
    if n <= 0:
        n = default
    return max(lo, min(hi, n))


def model_generate(
    host: str,
    prompt: str,
    model: str = "",
    max_tokens: int = 0,
    timeout_s: int = 0,
    system: str = "",
) -> dict:
    """Generate text on one registered host. model empty -> largest generation model there."""
    try:
        reg = load_registry()
    except Exception as exc:
        return _fail("REGISTRY_MISSING", detail=type(exc).__name__, path=str(registry_path()))
    defaults = reg["defaults"]
    key = _norm_host(host)
    hosts = reg["hosts"]
    if key not in hosts:
        return _fail("UNKNOWN_HOST", host=host, known_hosts=sorted(hosts))
    cfg = hosts[key]
    if not cfg.get("enabled", True):
        return _fail("HOST_DISABLED", host=key)
    if PLACEHOLDER.search(str(cfg.get("url"))):
        return _fail("ADDRESS_MISSING", host=key)
    if not isinstance(prompt, str) or not prompt.strip():
        return _fail("BAD_PROMPT", host=key)
    model = (model or "").strip()
    if model and not _NAME_OK.match(model):
        return _fail("BAD_MODEL", host=key)
    num_predict = _clamp_int(
        max_tokens,
        int(defaults.get("max_tokens_default", 256)),
        1,
        int(defaults.get("max_tokens_cap", 2048)),
    )
    timeout = _clamp_int(
        timeout_s,
        int(defaults.get("timeout_s_default", 300)),
        5,
        int(defaults.get("timeout_s_cap", 600)),
    )
    base = str(cfg.get("url")).rstrip("/")
    header = cfg.get("host_header")
    probe_timeout = float(defaults.get("probe_timeout_s", 6))
    t0 = time.time()
    try:
        status, tags = _request(base + "/api/tags", header, probe_timeout)
    except Exception as exc:
        return _fail("HOST_OFFLINE", host=key, detail=type(exc).__name__, latency_s=round(time.time() - t0, 2))
    if status == 403:
        return _fail("OLLAMA_FORBIDDEN", host=key)
    if status != 200:
        return _fail("OLLAMA_ERROR", host=key, http=status)
    rows = _model_rows(tags)
    names = [r["name"] for r in rows]
    if not model:
        preferred = cfg.get("preferred_model")
        if preferred and preferred in names:
            model = preferred
            chosen = "preferred"
        else:
            model = largest_model(rows) or ""
            chosen = "largest"
        if not model:
            return _fail("NO_MODELS", host=key)
    else:
        chosen = "requested"
        if model not in names and f"{model}:latest" not in names:
            return _fail("MODEL_NOT_FOUND", host=key, model=model, installed=names)
    body: dict = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "think": bool(defaults.get("think", False)),
        "options": {"num_predict": num_predict},
    }
    if system:
        body["system"] = system
    t1 = time.time()
    try:
        status, out = _request(base + "/api/generate", header, timeout, body)
    except TimeoutError:
        return _fail("TIMEOUT", host=key, model=model, timeout_s=timeout, latency_s=round(time.time() - t1, 2))
    except Exception as exc:
        code = "TIMEOUT" if "timed out" in str(exc).lower() else "HOST_OFFLINE"
        return _fail(code, host=key, model=model, detail=f"{type(exc).__name__}: {exc}"[:200],
                     latency_s=round(time.time() - t1, 2))
    latency = round(time.time() - t1, 2)
    if status == 403:
        return _fail("OLLAMA_FORBIDDEN", host=key, model=model)
    if status == 404:
        return _fail("MODEL_NOT_FOUND", host=key, model=model, installed=names)
    if status != 200 or not isinstance(out, dict):
        detail = out.get("error") if isinstance(out, dict) else str(out)
        return _fail("OLLAMA_ERROR", host=key, model=model, http=status, detail=str(detail)[:300])
    text = str(out.get("response") or "")
    card = {
        "ok": True,
        "host": key,
        "model": out.get("model") or model,
        "model_choice": chosen,
        "text": text.strip(),
        "max_tokens": num_predict,
        "timeout_s": timeout,
        "think": body["think"],
        "done_reason": out.get("done_reason"),
        "latency_s": latency,
        "load_s": round((out.get("load_duration") or 0) / 1e9, 2),
        "server_total_s": round((out.get("total_duration") or 0) / 1e9, 2),
        "prompt_tokens": out.get("prompt_eval_count"),
        "eval_tokens": out.get("eval_count"),
    }
    if out.get("thinking"):
        card["thinking_chars"] = len(str(out.get("thinking")))
    return card
