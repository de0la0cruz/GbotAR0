# Slice 02 — Mac Studio read-only audit (3-week sweep, Nov 27 – Dec 18, 2026)

Worker 2 of 9 · host: Edgar's Mac Studio (Edgars-Mac-Studio.local) · audited Fri Dec 18, 2026 ~9:42–9:55 AM ET
Scope: read-only. No iCloud Drive / Mobile Documents / Desktop recursion, no process touched, nothing deleted. Data volume at audit time: **91 GiB free (95% used)**.

## 1. Git repos under ~ (maxdepth 2–3, excluding Desktop & Library)

- **Depth ≤ 2:** no git repos directly at `~/X/.git`. All repos sit one level deeper (`~/X/Y/.git`), so depth 3 was included.
- Many copies are scratch/transfer clones of the same hub repo (GbotAR0). The fullest local GbotAR0 history is `~/.grokbot-scratch/gbotar0-safe-20261204` (history back to 2026-09-12, commits through Dec 16 09:14). `~/relay-work/GbotAR0` (working clone, main, 5 uncommitted files) only starts Dec 14.

| Repo (path) | Remote | Commits since Nov 27 | Active days | Notes |
|---|---|---|---|---|
| ~/.grokbot-scratch/gbotar0-safe-20261204 | de0la0cruz/GbotAR0 | 31,088 total; ~198 substantive | Dec 2–16 | rest are git-mesh parity receipts, auto-sync, ledger double-entries |
| ~/relay-work/GbotAR0 | de0la0cruz/GbotAR0 | 12 (11 substantive) | Dec 14–16 | LLM Master Skill, model-mesh bridge, 80/20 SOP |
| ~/relay-work/llama-host-session-20261208 | de0la0cruz/llama-host-session-20261208 | 3 | Dec 8, 9, 15 | last: Dec 15 20:10 switch host model to llama2:7b-chat-q4_K_M (Studio only) — later deleted per Edgar |
| ~/agng2-device/agng2-{worker,maintainer,cloud-bridge,cloud-web,web} | de0la0cruz/agng2-* | 8 / 13 / 6 / 6 / 7 | Dec 3–4 | AGNG2 public extracts, Ollama play test harness, device-branch sync pilot, Cosmos double-ledger |
| ~/agng2-public-push/*, ~/gar-agng2-transfer/* | local bundles | 1–2 each | Dec 3 | transfer copies of the AGNG2 extracts |
| ~/.grokbot-scratch/{gar-clone,gar-ollamaplays,gbotar0-podcastrule,push-mesh-v2,eaa-push}, ~/scratch/GbotAR0-* | de0la0cruz/GbotAR0 | clones frozen Dec 4 | Dec 2–4 | push/merge scratch copies |
| ~/.grokbot-scratch/{ab-clone,ab-ff,agents-backlog-push} | de0la0cruz/agents-backlog | 2–5 | Dec 4 | agents-backlog roster/heartbeat/dispatcher app |
| ~/.grokbot-scratch/push-latest-in-ai | de0la0cruz/latest-in-ai | 12 | Dec 3–4 | Latest in AI (GbotL1) v1.0.0 MO/SOP, ElevenLabs voice rule |
| ~/.grokbot-scratch/pornotheologist-safe-4952063, ~/scratch/gbotx1-pornotheologist | pornotheologist / gbotx1-pornotheologist | 15 / 1 | Dec 3–5 | video-podcast SOP, GM-066 captions/publish log, draft records |
| ~/.grokbot-scratch/push-Chaucer | de0la0cruz/chaucer-archive | 0 | — | |
| ~/Projects/anti-god-essays | de0la0cruz/anti-god-essays | 0 | — | |
| ~/.codex/memories | (local) | 1 | Dec 18 | "Initialize Codex git baseline" |

- Nov 27 – Dec 1: no commits in any of these repos (first in-window commits are Dec 2 09:15).
- **Not covered:** repos inside iCloud Drive / Desktop (e.g. "Edgar's AI Applications", possibly Chaucer / Fotos-Fam trees) — excluded by the safety rule, so production/video commits living there are not in this slice.

### Substantive GbotAR0 commits by day (receipts/auto-sync removed)
| Day | Count | Themes |
|---|---|---|
| Dec 2 | 40 | Standing Git-Tree Update Rule, GbotQ1 Queue Manager, GbotS1 Status Monitor, Fotos-Fam sub-app, Olympus/Pantheon |
| Dec 3 | 49 | Rhizome control room, RHIZOME-BRIDGE mirror sync (9 bot apps + Fotos-Fam), voice-memo bot manifest, AGNG2 mesh, context-memory-bridge |
| Dec 4 | 49 | AGNG2 device-sync, agents-backlog, mesh router v2, Ollama status plays on 22 hub sub-apps, **podcast SOP (Apple direct upload, video-first)**, podcast candidate list, canonical Applications path SOP |
| Dec 5 | 17 | Claude parallel lanes L1–L6, Cosmos task events, prompt items 01–07 drafts |
| Dec 6 | 2 | item 01 Drive upload progress (33–36/45 parts) |
| Dec 7 | 5 | item 01 safety audit, upload 39/45 |
| Dec 8 | 4 | item 01 upload 47/47 verified; Fotos-Fam mirror v2.3.3; claude-backend-bridge 7B play |
| Dec 9 | 4 | Cosmos ledger +50, posting protocol ruling, per-app memory compile, Tailscale DELACRUZ identity rule, item 01 all 68 parts verified |
| Dec 10 | 7 | bridge merges, secret redaction, relay MCP setup |
| Dec 11 | 5 | lane handoffs, daycycle posted-links inventory (12h posting rate) |
| Dec 12–14 | 0 substantive (Dec 14: 1 auto-sync) | |
| Dec 15 | 1 | Relay 80/20 delegation to Studio Q4 7B, bin/q7 |
| Dec 16 | 10 | LLM Master Skill, model-mesh bridge tools, llm-coord loop, mesh restart SOP, master SOP |
| Dec 17–18 | 0 | |

Keyword hits in substantive subjects: app 62, bridge 32, mesh 18, ollama 10, memo 6, podcast 5, fotos 4, website 5, dashboard 3, chaucer 3, video 2, youtube 1, spotify 1.

## 2. ~/relay-work/ and ~/.local/share/codex-ollama-terminals/

**~/relay-work/** (top level, mtime ET)
- GbotAR0/ — Dec 16 08:33 (working hub clone)
- LLM-Master-Skill.md — Dec 16 08:58; LLM-Master-Skill.md.new-8020 — Dec 16 09:09
- SOP-relay-options-recommended-first.md — Dec 16 10:17
- boot/ — Dec 16 08:30 (launchd + bin for mesh boot)
- llm-coord/ — Dec 16 08:32 (coordination loop; **PAUSE file present**, Dec 16 08:32)
- llm-dashboard/ — Dec 16 08:33 (steering dashboard, running)
- llm-master-review/ — Dec 16 08:57
- master-sop-20261216.bundle, relay-bridge.bundle — Dec 16
- llama-host-session-20261208/ — Dec 15 20:10; q7-inputs/ — Dec 15 20:08
- mirror/ — Dec 16 12:05; relay-chat/ — Dec 16 11:23
- gbotar0-pkg-20261217/ — Dec 17 14:51 (consolidated GbotAR0 tar.gz + manifest, compare/merge reports; ~3.4 GiB per earlier audit)
- memsum/ — Dec 18 07:57 (combined memory summary 2026-12-16, 70B reading, chunks/clean/front sections — memory-summary production)

**~/.local/share/codex-ollama-terminals/** (Codex ↔ Ollama terminal consoles, all Dec 15–18)
- Dec 15: router.py, server.py, panes.py, river_terminal.py, river_ui/, local_dashboard.py, relay.py, guest.py, owner-related base, "River Fallen.md", sessions.json, results/
- Dec 16: owner-ui/, pre-fix-20261216-140018/, .owner-middle, public-before-pair/
- Dec 17: owner.py (09:52), engine70.py (09:56), mac_folders.py + test, pre-multifolder-20261217/, owner.err.log
- Dec 18: install_public_gpt.py / pre-public-pair-20261218 (08:34), guest.py (08:42), public_pair.py + pair tests (08:43), "Public console.md" (08:45), publish/ (09:01), **gpt-oss-models/ (09:09, the 12.85 GiB gpt-oss download)**, public-gpt.err.log (09:13), pair-checks/ (09:15), endpoint.json (09:40), relay.err.log (09:40), pair-health.json (09:49)

## 3. Currently running services (ps / launchctl, read-only)

- **Ollama:** main `ollama serve` (up ~1 d 22 h) on 127.0.0.1:11434; second `/usr/local/bin/ollama serve` (pair gpt-oss, 127.0.0.1:18771, up ~1 h 16 m); llama-server holding **llama3.3:70b-32k** loaded (kept loaded, far-future expiry). Installed models: llama3.3:70b, llama3.3:70b-32k, llama3.3:70b-omb-64k, papa-sancho-abuelito-edgar:latest and :20261209. No 7B present.
- **Codex:** Codex/ChatGPT app + codex app-server / exec-server / code-mode-host (session up ~1 d), Codex computer-use services, tmux `-L codex-ollama` session "Connect local Ollama to Astra (2)" (up ~2 d).
- **Codex-Ollama terminal stack:** local_dashboard.py (18765), relay.py (+ ssh tunnel, up ~5.7 h), guest.py (18769), owner.py (18770), pair gpt-oss server.
- **Dashboards / loops:** llm-dashboard (8797, also on Tailscale 100.82.160.85), llm-coord (running but PAUSE file present), desktop-dedup dashboard_loop.sh + watcher/upload_until_verified.sh, ollama-mirror, ollama-witness, agng2 Studio ollama-bridge (11435), post-bridge, GbotAR0 discerner (8795), **voice-memo review dashboard** (`~/Movies/Voice Memos - 2026-12-15/ollama-studio/app.py`, up ~1 d 20 h).
- **Voice memo work:** tmux `-L river-vm` session "review" in `~/Movies/Voice Memos - 2026-12-15/continuation/ollama-screening-01a279ab` (up ~2 d); a zsh job in `~/Movies/Voice Memos - 2026-12-15` started ~27 min before audit.
- **quarantine_duplicates.py:** running **14 h 32 m at ~99% CPU** with `caffeinate -i`, cwd under the Desktop "duplicate-scan" folder (not entered).
- **Bridges:** 8+ openmaus-mcp-bridge node servers (from the Desktop AI Applications folder), firebase MCP.
- **LaunchAgents (non-Apple), notable:** running — ollama-mirror, ollama-witness, codex-ollama-{terminals,guest,relay,owner}, voice-memo-review-dashboard, llm-coord, llm-dashboard, ollama-bridge, discerner, post-bridge, agng2.device-sync, desktopdedup.{dashboard,watcher}, pair-gpt-oss. Loaded but not running / last exit nonzero — life-in-video-watch (127), botrepos.autocommit5m (127), gitmesh.sync (127), fotosfam.daemon (78), cerg-largest-local.journal (78), emr.actions5m (78), gbotar0.autocommit5m (1), ollama-backend (1), icloud.sync (2), ollama.actionmirror (2), ollama-third-party-relay (2). Idle (exit 0, not running): mastertasklist.autocommit5m, autocommit.all, cosmos.rt, agng2.{play-daily,app-heartbeat}, aiapps.heartbeat, ollama-warm, ollama-logterm, ollama-app-env, desktopdedup.{semantic,canceledcleanup}.
- Recently modified LaunchAgent plists: pair-gpt-oss (Dec 18 08:34), ollama-warm/logterm/app-env/llm-dashboard/llm-coord (Dec 16), codex-ollama-* and voice-memo-review-dashboard (Dec 15), post-bridge + ollama backend/witness/relays (Dec 12), life-in-video-watch (Dec 11), desktopdedup (Dec 7–8).

## Priority-tier mapping (Edgar's 4 tiers)
1. **Productions (video/series):** voice-memo review dashboard + river-vm screening session + active Voice Memos 2026-12-15 job; podcast SOP / candidate list (Dec 4); GbotX1 video-podcast SOP & GM-066 (Dec 4); voice-memo bot manifest (Dec 3); posted-links inventory (Dec 11); life-in-video-watch agent (currently exit 127); Pornotheology draft records (Dec 5); memsum memory-summary work (Dec 16–18).
2. **Applications:** AGNG2 device apps & sync, agents-backlog, Fotos-Fam mirror app, GbotAR0 hub sub-apps, model-mesh bridge / LLM Master Skill / llm-coord / llm-dashboard, Codex-Ollama terminal consoles & public pair console (Dec 15–18), gpt-oss pair.
3. **Miscellaneous:** desktop dedup / quarantine_duplicates, git-mesh receipts & auto-sync, Studio disk/recovery, Drive uploads (item 01), tailscale/mesh infra.
4. **Jobs & meetings:** none surfaced in this slice (email/job items intentionally excluded).

## Caveats
- Git counts include all branches; scratch clones duplicate hub history, so use the safe-clone substantive counts, not raw totals.
- Desktop/iCloud trees were not scanned; other slices should cover production repos there.
