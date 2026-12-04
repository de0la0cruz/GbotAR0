#!/usr/bin/env python3
"""ollama_status.py — read-only, offline status play for this app folder (added 2026-12-04, write-forward).

Gives local Ollama a real command to run in apps that only had docs or a plan-only run.exe.
It reads this folder and prints a JSON status: docs present, play/task counts from playcard.json /
TASKS.json / *.json task lists, SHA256SUMS verification (if present), file counts, and the newest file.
It never writes, never uses the network, and never opens files whose names look like secrets.

  python3 scripts/ollama_status.py            JSON status, exit 0 (exit 1 only with --strict and a checksum mismatch)
  python3 scripts/ollama_status.py --strict   also fail on SHA256SUMS mismatches
"""
import datetime, hashlib, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECRET = re.compile(r"(^\.env|\.dev\.vars|credential|secret|token|\.pem$|\.key$|id_rsa|keychain|password|cookie)", re.I)
DOCS = ["README.md", "README.txt", "SOP.md", "PLAYBOOK.md", "INSTRUCTIONS.md", "INSTRUCTION.md", "REFERENCE.md",
        "PLAY-CARD.md", "PLAY_CARD.md", "PLAY.txt", "PLAY.html", "playcard.json", "app.manifest.json", "TASKS.json",
        "MODUS-OPERANDI.md", "MODUS_OPERANDI.md", "ollama-plays.json"]
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv"}

def count_plays(path):
    try: d = json.load(open(path, encoding="utf-8"))
    except Exception: return None
    if isinstance(d, list): return len(d)
    n = 0
    for k in ("plays", "bot_commands", "owner_commands", "tasks", "items", "top50", "commands"):
        v = d.get(k) if isinstance(d, dict) else None
        if isinstance(v, (list, dict)): n += len(v)
    return n

def verify_sums(path):
    ok = bad = missing = 0
    base = os.path.dirname(path)
    for line in open(path, encoding="utf-8", errors="replace"):
        m = re.match(r"^([0-9a-fA-F]{64})\s+\*?(.+)$", line.strip())
        if not m: continue
        f = os.path.join(base, m.group(2))
        if SECRET.search(os.path.basename(f)): continue
        if not os.path.isfile(f): missing += 1; continue
        h = hashlib.sha256()
        with open(f, "rb") as fh:
            for b in iter(lambda: fh.read(1 << 20), b""): h.update(b)
        ok, bad = (ok + 1, bad) if h.hexdigest().lower() == m.group(1).lower() else (ok, bad + 1)
    return {"file": os.path.relpath(path, ROOT), "ok": ok, "mismatch": bad, "missing": missing}

def main(argv):
    strict = "--strict" in argv
    files = 0; by_ext = {}; newest = (0, "")
    for root, dirs, fs in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith("._")]
        for f in fs:
            if f.startswith("._") or SECRET.search(f): continue
            p = os.path.join(root, f)
            try: st = os.lstat(p)
            except OSError: continue
            files += 1
            e = os.path.splitext(f)[1].lower() or "(none)"; by_ext[e] = by_ext.get(e, 0) + 1
            if st.st_mtime > newest[0]: newest = (st.st_mtime, os.path.relpath(p, ROOT))
            if files >= 50000: break
    sums = [verify_sums(os.path.join(ROOT, s)) for s in ("SHA256SUMS", "SHA256SUMS.txt") if os.path.isfile(os.path.join(ROOT, s))]
    plays = {d: count_plays(os.path.join(ROOT, d)) for d in DOCS if d.endswith(".json") and os.path.isfile(os.path.join(ROOT, d))}
    for f in sorted(os.listdir(ROOT)):
        if f.endswith(".json") and f not in plays and not SECRET.search(f) and os.path.isfile(os.path.join(ROOT, f)):
            c = count_plays(os.path.join(ROOT, f))
            if c: plays[f] = c
    out = {"app": os.path.basename(ROOT), "play": "ollama_status (read-only)",
           "checked_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
           "docs_present": [d for d in DOCS if os.path.exists(os.path.join(ROOT, d))],
           "plays_or_tasks": plays, "files": files,
           "top_extensions": dict(sorted(by_ext.items(), key=lambda x: -x[1])[:8]),
           "newest_file": newest[1],
           "newest_mtime": datetime.datetime.fromtimestamp(newest[0]).astimezone().isoformat(timespec="seconds") if newest[0] else None,
           "sha256sums": sums}
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 1 if strict and any(s["mismatch"] for s in sums) else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
