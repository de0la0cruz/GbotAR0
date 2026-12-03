# SOP-Olympus (Effective 2026-12-02)

**Authority.** Standing rule from Edgar de la Cruz, given 2026-12-02 (t3782u, t3785u, t3787u). Sibling of SOP-GitArchitecture, SOP-Four-Host-Maximization, SOP-Parallelism, SOP-Sequentialism, SOP-WorkStealing. Where an older entry conflicts, the newest dated entry wins. Operating mode: **write-forward only, zero deletions.**

## 1. What Olympus is

`00-Olympus · GbotAR0 Pantheon Annex` is the top-level annex inside the GbotAR0 app (`GbotAR0/00-Olympus/`). The `00-` prefix makes it sort first in the tree. It **consolidates by reference**: it inventories and links every GbotAR0 sub-app, Chaucer, the Master Task List, Voice Live Transcript, and the Cosmos double-ledger rules. It does **not** move, copy over, or rewrite those apps. Apps that other lanes are writing (GAR-61 `apps/master-task-list/`, GAR-62 `~/Desktop/Chaucer/`) are only ever read.

## 2. Where it lives (4 hosts)

| Host | Olympus path | Desktop entry | Role |
|---|---|---|---|
| Mac Studio | `~/Desktop/GbotAR0/00-Olympus` | `~/Desktop/Olympus` (symlink) | CANONICAL + live backend on `0.0.0.0:8790` |
| Linux box | `/workspace/GbotAR0/00-Olympus` | `/workspace/Olympus` (symlink) | CANONICAL + live backend on `127.0.0.1` (port 8790 or next free) |
| MacBook Air | `~/Desktop/GbotAR0/00-Olympus` | `~/Desktop/Olympus` (symlink) | MIRROR (full text bundle) |
| Mac Mini | `~/Desktop/GbotAR0/00-Olympus` (lightweight) | `~/Desktop/Olympus` (symlink) | MIRROR, text only, under 10 MB total |

GitHub: `de0la0cruz/GbotAR0` `main` → `00-Olympus/` (source) and `docs/` (GitHub Pages dashboard).

Mac Mini rule: the Mini is below Edgar's 5 GB free-disk floor. Only lightweight Olympus text, code, config, manifest, backend, and dump files go there. Never archives, models, media, or caches.

## 3. Real-time connection on all 6 devices

- **Backend:** `backend/server.js` (zero dependencies, Node 16+). Endpoints: `GET /` live dashboard, `GET /api/state`, `GET /api/events` (SSE, no buffering), `POST /api/event` (append to `state/events.ndjson`, broadcast to every client, relay to peers), `GET /api/context-dump`, `GET /api/memory-dump`, `GET /api/sop`, `GET /api/graph`, `GET /api/analysis`, `GET /api/allocation`, `GET /healthz`.
- **Mac Studio is the hub.** iPhone 12 Pro, iPhone 16 Pro, MacBook Air, Mac Mini, and any desktop browser open `http://<Studio LAN IP>:8790/` at home or `http://<Studio Tailscale IP>:8790/` anywhere on Tailscale. Every open screen gets every event live over SSE, and anyone can post a quick event or command from the dashboard.
- **Linux box** runs its own copy on loopback for agents. Peer relay (`OLYMPUS_PEERS=http://host:port,…`) forwards each new event once. Event ids are de-duplicated, so relays never loop.
- **GitHub Pages** (`https://de0la0cruz.github.io/GbotAR0/`) shows the latest snapshot. Its "Live backend" field saves the Studio URL. Safari blocks `http://` streams inside an `https://` page (mixed content), so on Pages the field links straight to the live Studio dashboard.
- Events are **append-only**. `state/` is runtime data. It is per-host and is never committed.

## 4. Context dump, memory dump, and outage play

- `dumps/olympus-context-dump.json` is a structured, real-data snapshot of topology, apps, SOP hashes, standing rules, master task list (read-only snapshot), Chaucer status, Cosmos rules, allocation, and backend endpoints.
- `dumps/olympus-memory-dump.md` is the human/model-readable memory: Edgar's operating style, standing rules, SOP summaries, and open tasks.
- Neither dump may contain secrets, tokens, keys, or private-key paths. A secret-pattern scan runs before every commit. A hit halts the commit.
- **Outage play:** `sh playable-ollama-qwen/play-olympus-qwen.sh` loads SOP-Olympus, the memory dump, and the context dump into the best local Qwen model. Preference order: `qwen3-coder:30b`, `qwen2.5-coder:7b`, `qwen2.5:7b-instruct`, `qwen3.5:9b`, then smaller Qwen models. If Ollama has no Qwen model, it uses the local Qwen Code CLI (`qwen`). No cloud is needed. `--dry-run` verifies the prompt pack, `--check` lists models, and `--ask "…"` runs a one-shot question.

## 5. Tranched reading + graphify

`analyzer/tranched-graphify.js` reads every text log, transcript, sub-agent artifact, and SOP in tranches. It only reads. It writes `dumps/olympus-graph.json`, `dumps/olympus-analysis.json`, `dumps/olympus-graph.mmd`, and `dumps/olympus-graph.html`. Matched text is never stored: it records only counts, paths, and fixed-vocabulary entity labels. Secret patterns are counted, never captured. Re-run it after big sessions. Each run writes new outputs and leaves the sources untouched.

## 6. Allocation (Chaucer-first 80/20)

`allocation/agent-allocation.json` gives 80% of scheduling weight to Chaucer (GAR-62) and 20% to the rest of the open master task list, until GAR-62 hits 100% or is closed. After that, allocation becomes priority-based (P0 50 / P1 30 / P2 15 / P3 5). Only real lanes are listed. The cap stays at 4–6 active workstreams.

## 7. Change rules

1. Write-forward only. Add new dated files or append. Never delete, and never overwrite another lane's file.
2. Git: commit by explicit path, with no force-push and no AGNG2 history (SOP-GitArchitecture).
3. Mirrors are verified by SHA-256 parity of `SHA256SUMS` (which excludes `state/`).
4. Before a mirror lands on the Mac Mini, check its free disk. Abort if the bundle is over 10 MB.

*End of SOP-Olympus. Effective 2026-12-02.*
