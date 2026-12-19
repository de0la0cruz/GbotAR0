#!/usr/bin/env python3
"""Watcher audit call: local Ollama only. usage: audit_call.py <host> <model> <promptfile> <outfile> [num_predict]"""
import json, sys, time, urllib.request, os
HOSTS = {"studio": "http://100.82.160.85:11434", "box": "http://127.0.0.1:11434", "air": "http://100.85.12.105:11434"}
host, model, pf, of = sys.argv[1:5]
np_ = int(sys.argv[5]) if len(sys.argv) > 5 else 900
prompt = open(pf, encoding="utf-8").read()
body = json.dumps({"model": model, "stream": False, "messages": [
  {"role": "system", "content": "You are a strict audit reviewer for Edgar de la Cruz's agent fleet. Compare the SYNTHESIS text against the SOURCE text and the standing rules. Quote exact lines. Never invent facts. Output concise Markdown."},
  {"role": "user", "content": prompt}], "options": {"temperature": 0.1, "num_predict": np_, "num_ctx": 16384}}).encode()
t0 = time.time()
req = urllib.request.Request(HOSTS[host] + "/api/chat", data=body, headers={"Content-Type": "application/json"})
with urllib.request.urlopen(req, timeout=900) as r:
    d = json.load(r)
el = round(time.time() - t0, 1)
txt = d.get("message", {}).get("content", "")
hdr = f"<!-- watcher audit call: host={host} {HOSTS[host]} model={model} elapsed={el}s prompt_tokens={d.get('prompt_eval_count')} completion_tokens={d.get('eval_count')} at={time.strftime('%Y-%m-%d %H:%M:%S %Z')} -->\n\n"
open(of, "w", encoding="utf-8").write(hdr + txt + "\n")
rec = {"host": host, "endpoint": HOSTS[host], "model": model, "elapsed_s": el, "prompt_tokens": d.get("prompt_eval_count"), "completion_tokens": d.get("eval_count"), "prompt_file": pf, "output": of, "at": time.strftime('%H:%M:%S')}
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "watcher-ollama-calls.jsonl"), "a") as f:
    f.write(json.dumps(rec) + "\n")
print(json.dumps(rec))
