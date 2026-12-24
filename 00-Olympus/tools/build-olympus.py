#!/usr/bin/env python3
"""00-Olympus builder (GAR-63). Compiles README-adjacent manifest + context/memory dumps from the live GbotAR0 tree.
Read-only on every source. Writes only inside 00-Olympus/ (manifest + dumps). No secrets: runs a secret-pattern scan and aborts on a hit."""
import json, hashlib, os, re, sys, datetime, glob
from zoneinfo import ZoneInfo
O = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # 00-Olympus
G = os.path.dirname(O)                                              # GbotAR0
ET = ZoneInfo('America/Detroit'); now = datetime.datetime.now(ET)
nowET = now.strftime('%Y-%m-%d %-I:%M %p ET')
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
def rj(p, d=None):
    try: return json.load(open(p))
    except Exception: return d
def dsize(d):
    n = s = 0
    for r, _, fs in os.walk(d):
        for f in fs:
            try: s += os.path.getsize(os.path.join(r, f)); n += 1
            except OSError: pass
    return n, s

# Live host facts gathered by the GAR-63 executor via Shell on each host, 2026-12-02 ~7:30-7:35 PM ET.
HOSTS = [
 {"name": "Mac Studio", "machineId": "46e57831-ef46-426d-857d-81572bbb9e31", "hostname": "EdgarsMacStudio", "chip": "Apple M5 Ultra", "ramGiB": 96, "freeDisk": "795 GiB", "node": "v24.18.0", "lan": "STUDIO_LAN_IP", "tailscale": "STUDIO_TAILSCALE_IP", "role": "CANONICAL + live backend hub (0.0.0.0:8790)", "olympusPath": "~/Desktop/GbotAR0/00-Olympus", "desktopEntry": "~/Desktop/Olympus -> GbotAR0/00-Olympus", "ollamaModels": ["qwen2.5:1.5b-instruct", "qwen2.5:0.5b", "gemma4:12b", "mistral:latest", "embeddinggemma:latest"]},
 {"name": "Linux box", "machineId": "box", "hostname": "box", "chip": "8 vCPU, no GPU", "ramGiB": 15, "freeDisk": "see SOP-Four-Host-Maximization", "node": "v22.23.2", "lan": None, "tailscale": None, "role": "CANONICAL + agent backend (127.0.0.1:8792; 8790/8791 held by other box services)", "olympusPath": "/workspace/GbotAR0/00-Olympus", "desktopEntry": "/workspace/Olympus -> GbotAR0/00-Olympus", "ollamaModels": ["qwen2.5:1.5b-instruct", "qwen2.5:0.5b"]},
 {"name": "MacBook Air", "machineId": "9a4a92f7-c8b9-4095-aca1-cbaf0587a54d", "hostname": "AIR_LOCAL_NAME", "chip": "Apple M1", "ramGiB": 8, "freeDisk": "16 GiB", "node": "v26.14.0", "lan": "AIR_LAN_IP", "tailscale": "AIR_TAILSCALE_IP", "role": "MIRROR (full text bundle)", "olympusPath": "~/Desktop/GbotAR0/00-Olympus", "desktopEntry": "~/Desktop/Olympus -> GbotAR0/00-Olympus", "ollamaModels": ["qwen2.5-coder:7b", "gemma4:12b", "qwen3.5:9b"]},
 {"name": "Mac Mini", "machineId": "ec55850d-8914-40e2-afb3-bdf0e8476172", "hostname": "MINI_LOCAL_NAME", "chip": "Apple M4 Pro", "ramGiB": 24, "freeDisk": "~898 MiB (below 5 GB floor)", "node": "v24.21.0", "lan": None, "tailscale": "MINI_TAILSCALE_IP", "role": "MIRROR (lightweight text only, <10 MB)", "olympusPath": "~/Desktop/GbotAR0/00-Olympus", "desktopEntry": "~/Desktop/Olympus -> GbotAR0/00-Olympus", "ollamaModels": ["qwen2.5:7b-instruct", "embeddinggemma:latest"]},
]
DEVICES = [
 {"name": "iPhone 12 Pro (Max)", "kind": "ios", "access": "Safari -> http://STUDIO_LAN_IP:8790/ (home Wi-Fi) or http://STUDIO_TAILSCALE_IP:8790/ (Tailscale)", "grokbotAppMachineIds": ["7bd3858e-d112-4b38-88f9-4ee6841f9e67 (connected)", "35864679-C1D4-4016-BAE1-1C2D8CDEBB56", "75a6b38a-9a59-46ed-af0b-d1f0f34c2833"]},
 {"name": "iPhone 16 Pro (Max)", "kind": "ios", "access": "Safari -> http://STUDIO_LAN_IP:8790/ (home Wi-Fi) or http://STUDIO_TAILSCALE_IP:8790/ (Tailscale)", "grokbotAppMachineIds": ["17A72EB0-0BD8-426B-89A9-76E94FF01164", "4ff9c9a5-c380-4828-b0e1-618038f620e4", "fb3ddb2b-c7ab-4e7a-abf5-413b269be405", "13ad2981-b5c6-4228-8904-28f89990644b"]},
] + [{"name": h["name"], "kind": "desktop" if h["name"] != "Linux box" else "server", "access": h["olympusPath"]} for h in HOSTS]

sops = []
for p in sorted(glob.glob(os.path.join(G, 'SOP-*.md'))) + [os.path.join(O, 'sops', 'SOP-Olympus.md')]:
    t = open(p).read(); sops.append({"name": os.path.basename(p), "path": os.path.relpath(p, G), "sha256": sha(p), "lines": t.count('\n'), "title": t.splitlines()[0].lstrip('# ')})
reg = rj(os.path.join(G, 'apps', 'registry.json'), {"apps": []})
regmap = {a['slug']: a for a in reg.get('apps', [])}
apps = []
for d in sorted(os.listdir(os.path.join(G, 'apps'))):
    p = os.path.join(G, 'apps', d)
    if not os.path.isdir(p): continue
    m = rj(os.path.join(p, 'app.manifest.json'), {}) or {}
    n, s = dsize(p)
    ag = m.get('agent') if isinstance(m.get('agent'), dict) else {}
    apps.append({"slug": d, "path": f"apps/{d}/", "title": m.get('title') or d, "agent": ag.get('name') or regmap.get(d, {}).get('agent'), "registered": d in regmap, "files": n, "bytes": s, "role": (m.get('role') or '')[:300], "linkType": "in-tree sub-app (referenced, not copied)"})
mtl_p = os.path.join(G, 'apps', 'master-task-list', 'master-task-list.json'); mtl = rj(mtl_p, {}) or {}
tasks = [{"id": t.get('id'), "title": t.get('title'), "status": t.get('status'), "owner": t.get('owner'), "lane": t.get('priorityLane'), "refs": t.get('refs'), "last_updated": t.get('last_updated'), "notes": (t.get('notes') or '')[:500]} for t in mtl.get('tasks', [])]
cosmos = rj(os.path.join(G, 'apps', 'master-task-list', 'cosmos-ledger-proposals', 'proposal-2026-12-02.json'), {}) or {}
cschema = rj(os.path.join(G, 'apps', 'master-task-list', 'cosmos-ledger-proposals', 'double-ledger-schema.json'), {}) or {}
alloc = rj(os.path.join(O, 'allocation', 'agent-allocation.json'))
analysis = rj(os.path.join(O, 'dumps', 'olympus-analysis.json'), {}) or {}
arch = open(os.path.join(G, 'GbotAR0-STANDING-INSTRUCTION-ARCHIVE-2026-12-02.md')).read()
sec_voice = arch[arch.find('### Edgar'):arch.find('## 0 ·')].strip()
sec_rules = arch[arch.find('## 0 ·'):arch.find('## 1 ·')].strip()
chaucer = {"task": "GAR-62 (write-forward completion, in flight) / GAR-59 (audit, done)", "host": "Mac Studio", "path": "~/Desktop/Chaucer/", "readOnlyFromOlympus": True,
  "snapshotAtET": "2026-12-02 ~7:33 PM ET", "sizeKiB": 1299232, "appsDirEntries": 101,
  "topLevel": ["Apps", "BACKEND-CONNECTION.json", "CONSOLIDATED-APPS", "CONSOLIDATED-APPS.zip", "CONTEXT.txt", "Cosmos Organism", "GIT-TREE.md", "Gallery", "Hourly Updates", "INSTRUCTIONS.md", "REGEX-REGISTRY.md", "REGEX-runtime", "SOP-CONSOLIDATED.md", "TOTAL-ARCHIVE-INDEX.md", "WRITE-FORWARD-PROPOSALS.md", "documents", "graph", "mcp-bridge", "ollama-qwen-sync", "total-archive", "the-replica.html", "conversation-archive.html", "transcript.txt"],
  "auditVerdict": next((t['notes'] for t in tasks if t['id'] == 1), None)}
backend = {"server": "backend/server.js", "dashboard": "backend/dashboard.html", "studio": {"bind": "0.0.0.0", "port": 8790, "lanUrl": "http://STUDIO_LAN_IP:8790/", "tailscaleUrl": "http://STUDIO_TAILSCALE_IP:8790/"}, "box": {"bind": "127.0.0.1", "port": "8790 or next free (8790/8791 already held by other box services)"},
  "endpoints": ["GET /", "GET /api/state", "GET /api/events (SSE)", "POST /api/event", "GET /api/context-dump", "GET /api/memory-dump", "GET /api/sop", "GET /api/graph", "GET /api/analysis", "GET /api/allocation", "GET /healthz"],
  "eventsLog": "state/events.ndjson (append-only, per host, not committed)", "pagesUrl": "https://de0la0cruz.github.io/GbotAR0/"}
consolidated = [{"name": "GbotAR0 sub-apps", "count": len(apps), "path": "apps/"}, {"name": "Chaucer", "path": "Mac Studio ~/Desktop/Chaucer/ (read-only link)", "task": "GAR-62"},
  {"name": "Master Task List", "path": "apps/master-task-list/ (read-only link)", "task": "GAR-61"}, {"name": "Voice Live Transcript", "path": "apps/voice-live-transcript/", "task": "GAR-58", "url": "Linux box http://127.0.0.1:8788/"},
  {"name": "Cosmos double-ledger rules", "path": "apps/master-task-list/cosmos-ledger-proposals/ (read-only link)", "status": cosmos.get('status')}]
manifest = {"schema": "olympus.manifest/v1", "title": "00-Olympus · GbotAR0 Pantheon Annex", "task": "GAR-63", "generatedAtET": nowET, "timezone": "America/Detroit", "writeForwardOnly": True,
  "hub": "https://github.com/de0la0cruz/GbotAR0.git", "treePath": "00-Olympus/", "pages": backend["pagesUrl"],
  "consolidated": consolidated, "apps": apps, "sops": [{k: s[k] for k in ('name', 'path', 'sha256')} for s in sops],
  "topology": {"hosts": HOSTS, "devices": DEVICES}, "backend": backend,
  "links": {"readOnly": ["apps/master-task-list/ (GAR-61 writer)", "Mac Studio ~/Desktop/Chaucer/ (GAR-62 writer)"], "external": [{"name": "AGNG2", "github": "https://github.com/de0la0cruz/agng-corpus-architect.git", "linkType": "manifest-only per SOP-GitArchitecture; never merged"}]},
  "files": {"readme": "README.md", "sop": "sops/SOP-Olympus.md", "contextDump": "dumps/olympus-context-dump.json", "memoryDump": "dumps/olympus-memory-dump.md", "graph": "dumps/olympus-graph.json", "analysis": "dumps/olympus-analysis.json", "graphHtml": "dumps/olympus-graph.html", "graphMermaid": "dumps/olympus-graph.mmd", "allocation": "allocation/agent-allocation.json", "runner": "playable-ollama-qwen/play-olympus-qwen.sh", "analyzer": "analyzer/tranched-graphify.js", "parity": "SHA256SUMS"}}
ctx = {"meta": {"schema": "olympus.context-dump/v1", "generatedAt": now.isoformat(), "generatedAtET": nowET, "generator": "00-Olympus/tools/build-olympus.py", "sources": [os.path.relpath(p, G) for p in [mtl_p]] + [s['path'] for s in sops] + ["apps/*/app.manifest.json", "apps/registry.json", "GbotAR0-STANDING-INSTRUCTION-ARCHIVE-2026-12-02.md", "live Shell checks on 4 hosts"], "privacy": "no secrets, tokens, keys or key paths; AGNG2 quarantine documented by counts only"},
  "standingRules": ["Write-forward only; zero deletions without post-verification approval.", "Newest dated instruction wins.", "GbotAR0 and AGNG2 are separate repos; never merge histories (SOP-GitArchitecture).", "Mac Mini 5 GB free-disk floor: no bulky files on the Mini.", "Real concurrency cap 4-6 active workstreams; no fabricated agent counts.", "Cosmos chain writes are proposal-gated: HOLD until Edgar approves.", "70 GB Google Drive budget.", "Chaucer-first 80/20 allocation until GAR-62 completes."],
  "topology": manifest["topology"], "apps": apps, "consolidated": consolidated, "sops": sops,
  "masterTaskList": {"source": "apps/master-task-list/master-task-list.json (read-only snapshot; GAR-61 is the writer)", "updatedAt": mtl.get('updatedAt'), "counts": {s: sum(1 for t in tasks if t['status'] == s) for s in sorted({t['status'] for t in tasks})}, "reapportionment": mtl.get('reapportionment'), "tasks": tasks},
  "chaucer": chaucer, "cosmosDoubleLedger": {"proposal": cosmos, "schema": cschema}, "allocation": alloc, "backend": backend,
  "analysisSummary": analysis.get('summary'), "voiceLiveTranscript": {"path": "apps/voice-live-transcript/", "url": "http://127.0.0.1:8788/ (Linux box)", "task": "GAR-58"}}
open(os.path.join(O, 'olympus.manifest.json'), 'w').write(json.dumps(manifest, indent=1, ensure_ascii=False))
open(os.path.join(O, 'dumps', 'olympus-context-dump.json'), 'w').write(json.dumps(ctx, indent=1, ensure_ascii=False))
L = [f"# 00-Olympus memory dump", f"Generated {nowET} by tools/build-olympus.py from the live GbotAR0 tree. Read by local Qwen during outages.", "",
     "## Who and how", sec_voice, "", sec_rules, "", "## Standing rules (current)"] + [f"- {r}" for r in ctx['standingRules']] + ["", "## SOPs"] + [f"- **{s['name']}** — {s['title']} (`{s['sha256'][:12]}`)" for s in sops] + \
    ["", "## Topology"] + [f"- **{h['name']}** ({h['chip']}, {h['ramGiB']} GiB): {h['role']}; Olympus at `{h['olympusPath']}`; LAN {h['lan'] or '-'}; Tailscale {h['tailscale'] or '-'}; Ollama: {', '.join(h['ollamaModels']) or 'none'}" for h in HOSTS] + \
    [f"- **{d['name']}**: {d['access']}" for d in DEVICES[:2]] + ["", "## Apps in GbotAR0"] + [f"- `{a['path']}` — {a['title']} ({a['files']} files)" for a in apps] + \
    ["", f"## Master task list snapshot ({mtl.get('updatedAt')}) — open items"] + [f"- {t['id']}. [{t['status']}] {t['title']} {' '.join(t['refs'] or [])}" for t in tasks if t['status'] != 'done'] + \
    ["", "## Chaucer", f"- {chaucer['path']} on Mac Studio, {chaucer['sizeKiB']} KiB, {chaucer['appsDirEntries']} entries in Apps/ (snapshot {chaucer['snapshotAtET']}). Being completed by GAR-62; Olympus only reads it.", f"- Audit: {chaucer['auditVerdict']}",
     "", "## Cosmos double-ledger", f"- {cosmos.get('status')}", "", "## Allocation"] + [f"- {l['lane']} ({l['task']}): {l['sharePct']}%" for l in (alloc or {}).get('lanes', [])] + [f"- Transition: {(alloc or {}).get('transitionRule', {}).get('then')}", "",
     "## Backend", f"- Studio LAN {backend['studio']['lanUrl']} · Tailscale {backend['studio']['tailscaleUrl']} · Pages {backend['pagesUrl']}", f"- Endpoints: {', '.join(backend['endpoints'])}", ""]
open(os.path.join(O, 'dumps', 'olympus-memory-dump.md'), 'w').write('\n'.join(L))
# secret scan over everything we ship
SEC = re.compile(r'gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|\bsk-[A-Za-z0-9_-]{24,}|xox[abp]-[A-Za-z0-9-]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----')
hits = []
for r, ds, fs in os.walk(O):
    if '/state' in r + '/' and r.startswith(os.path.join(O, 'state')): continue
    for f in fs:
        p = os.path.join(r, f)
        try:
            if SEC.search(open(p, errors='ignore').read()) and not p.endswith(('tranched-graphify.js', 'build-olympus.py')): hits.append(p)
        except Exception: pass
if hits: print('SECRET SCAN HIT — aborting:', hits); sys.exit(3)
print('built', nowET, 'apps', len(apps), 'sops', len(sops), 'tasks', len(tasks), 'secret-scan clean')
