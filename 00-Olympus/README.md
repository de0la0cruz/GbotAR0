# ⚡ 00-Olympus · GbotAR0 Pantheon Annex (GAR-63)

This is the top-level annex of the GbotAR0 app. The `00-` prefix keeps it at the top of the tree. It consolidates **by reference**. It inventories and links every GbotAR0 sub-app, Chaucer, the Master Task List, Voice Live Transcript, and the Cosmos double-ledger rules. It also runs a real-time backend that every desktop and both iPhones can watch live. Write-forward only: it deletes nothing and never overwrites another lane's files.

| What | Where |
|---|---|
| Inventory of everything consolidated | `olympus.manifest.json` |
| Standing SOP | `sops/SOP-Olympus.md` |
| Real-time backend + dashboard | `backend/server.js`, `backend/dashboard.html` |
| Context and memory dumps | `dumps/olympus-context-dump.json`, `dumps/olympus-memory-dump.md` |
| Tranched regex + graphify | `analyzer/tranched-graphify.js` → `dumps/olympus-graph.{json,html,mmd}`, `dumps/olympus-analysis.json` |
| Chaucer-first 80/20 allocation | `allocation/agent-allocation.{json,md}` |
| Offline Ollama/Qwen play | `playable-ollama-qwen/play-olympus-qwen.sh` |
| Rebuild manifest and dumps | `python3 tools/build-olympus.py` |
| Mirror parity | `SHA256SUMS` (excludes runtime `state/`) |
| Two-way repo mesh: cross-repo discerner + link map | `tools/mesh-router.py`, `tools/mesh-links.json` (runs from the Studio 5-minute hook; `git-mesh-sync.sh` pushes) |

## Open it live
- **Mac Studio, iPhone 12 Pro, or iPhone 16 Pro on home Wi-Fi:** `http://STUDIO_LAN_IP:8790/`
- **Anywhere on Tailscale:** `http://STUDIO_TAILSCALE_IP:8790/`
- **Static snapshot (GitHub Pages, once enabled):** `https://de0la0cruz.github.io/GbotAR0/`

## Run
```sh
OLYMPUS_BIND=0.0.0.0 OLYMPUS_HOST_ID=mac-studio node backend/server.js      # Studio hub
OLYMPUS_HOST_ID=linux-box node backend/server.js                            # loopback copy
curl -s -XPOST localhost:8790/api/event -H 'content-type: application/json' -d '{"type":"note","text":"hello","source":"cli"}'
sh playable-ollama-qwen/play-olympus-qwen.sh --dry-run   # verify the outage prompt pack
sh playable-ollama-qwen/play-olympus-qwen.sh             # run Olympus on local Qwen
```

## Rules
These rules come from SOP-GitArchitecture and SOP-Olympus:
- No secrets ever. A secret scan runs before every commit. The 5-minute auto-sync loop also leaves out files whose new
  lines add an email address or phone number (personal-data gate, 2026-12-06).
- AGNG2 is linked by manifest only and is never merged.
- `apps/master-task-list/` (GAR-61) and Studio `~/Desktop/Chaucer/` (GAR-62) are **read only** from here.
- The Mac Mini gets text only, under 10 MB.
