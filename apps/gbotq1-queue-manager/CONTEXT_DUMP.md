# GbotQ1 · CONTEXT DUMP (recency-weighted — newest dated entry wins)

Captured 2026-12-02 (America/Detroit). Authoritative companion: `../../GbotAR0-STANDING-INSTRUCTION-ARCHIVE-2026-12-02.md` (31,830 B, SHA-256 verified by GbotAR0 at 9:17 AM ET). This file adds the GbotQ1 view. Sources are tagged: [chat] = quoted in `transcripts/`, [brief] = task brief for this dump (not in chat), [hub] = existing files in the GbotAR0 root. No secrets, tokens, keys, or AGNG2 content appear here.

## A. Newest first — decision log

| Time (ET) | Entry | Src |
|---|---|---|
| ~9:2x | Edgar [t7u]: build a git tree for this chat, add it as an app under GbotAR0, append to the GbotAR0 git tree, update with all chat context and transcripts, complete dump. GbotQ1 acknowledged. This folder is the result. | chat |
| 9:21 | GbotAR0 update: 4 completed (GAR-47, 46, 43, 44), 3 For-Review awaiting Edgar (GAR-45, 37, 50), 5 active (GAR-38, 39, 49, 51, 48), Item 13 ongoing multi-platform podcast posting. `SOP-NativeMCP-BrowserFallback`, `SOP-GitArchitecture` and `EXTERNAL-REPOS.md` exist in hub root (file mtimes 9:21). | brief + hub |
| 9:19 | GbotAR0 3-stage mandate: Stage 1 done (12-item Master Task List); Stage 2 GAR-51 SOP-GitArchitecture + 5-SOP byte-identical 4-host sync; Stage 3 five active slots; continuous refill + work-stealing. GbotQ1 posted board. | chat |
| 9:17 | Mini→Studio SSH verified live. GAR-40 and GAR-42 complete. Lanes A/B/C streaming with zero Mini deletions. GAR-43/49/50 launched. | chat |
| 9:14 | SOP-WorkStealing added; Steal #1 (GAR-48 inventory → Lane B idle capacity). | chat |
| 9:13 | 7 active slots; head-of-tail GAR-48, GAR-43, Lane B, governance tail. | chat |
| 9:11 | Lane E podcast + standing git-tree rule added. | chat |
| 9:09 | Lane D 4-host cleanup sweep; 70 GB Drive budget; SSH key blocker. | chat |
| 9:05 | GbotQ1 initialized with Lanes A–C and tails. GbotQ1 stayed silent (no reply requested). | chat |

## B. Edgar's operating style (from the standing archive, [hub])
Warm and direct; rigorous (sha256, byte counts, proof not vibes); write-forward only, no undo; **zero deletions without post-verification approval**; gate every handoff; honest status (a faithful record is not an independent re-verification).

## C. Hosts
| Host | Role | Notes |
|---|---|---|
| Mac Studio (`46e57831-ef46-426d-857d-81572bbb9e31`) | CANONICAL; heavy archiving, staging, Chrome checks | M5 Ultra, 96 GiB, ~816 GiB free [hub] |
| Linux box (`/workspace/GbotAR0`) | CANONICAL; scripts, SOP mirror, git, docs | 8 vCPU, ~42 GiB free [hub]. Not itself a git repo as of this dump. |
| Mac Mini (`ec55850d-8914-40e2-afb3-bdf0e8476172`) | MIRROR; RSS, live panes, offload source; holds the GbotAR0 git working tree and `origin` remote | M4 Pro, 24 GiB; ~1.6–1.8 GiB free, **below the 5 GB floor** |
| MacBook Air (`9a4a92f7-c8b9-4095-aca1-cbaf0587a54d`) | MIRROR; light work, backup | M1, 8 GiB, 29 GiB free |
| iPhone 12 Pro Max (`7bd3858e-…`) | mobile; connected | |
| iPhone 16 Pro Max (`4ff9c9a5-…`) | Edgar's message [t7u] came from this one | currently listed disconnected |

## D. Constraints in force
1. 4–6 real active workstreams; 45 is aspirational; 1,000 parallel agents is not possible [hub].
2. **Mini free-disk floor: 5 GB.** Mini is below it. Never stage or buffer on the Mini; check `df -h` before any git write; halt under 1 GiB.
3. Zero deletions until verified and approved. The 5.09 GiB `.git/objects/pack/tmp_pack_*` leftover on the Mini is reported, not deleted.
4. 70 GB Google Drive budget across all hosts.
5. No force-push, no history rewrite; commit by explicit path; secret scan before commit.
6. AGNG2 is quarantined: 32 leaked tokens and 62 private keys stay inside AGNG2 (counts only here).
7. No media in git (44 GB `aphorisms real extras`, 130 MB publishing skeleton referenced by pointer only).
8. Podcast posts are video-only; posting requires Edgar's explicit approval.
9. SSH key from Mini→Studio is verified live (key path named in chat; the key itself is never stored here).

## E. Lane map (GAR ids)
GAR-37 Lane A gallery upload · GAR-38 Lane B workbench zip · GAR-39 Lane C AGNG2 quarantine · GAR-40 publishing split (done) · GAR-41 SOP files to disk · GAR-42 chat archive (done) · GAR-43 four-host replication (done per 9:21) · GAR-44 Lane D disk audit (done per 9:21) · GAR-45 Lane E podcast · GAR-46 git-tree rule + init (done per 9:21) · GAR-47 four-host SOP + sub-apps (done per 9:21) · GAR-48 GbotAR0-only GitHub PAT/auth/sync · GAR-49 `aen-production-unpark` zip→Drive · GAR-50 site pages · GAR-51 SOP-GitArchitecture + 5-SOP sync.

## F. Existing hub sub-apps (under `apps/`) [hub]
status-and-queues · four-host-ops · social-posting · publishing-skeleton · github-security-sync · memory-archive · podcast-weekly-ai · **gbotq1-queue-manager (this)**. Convention: one directory per app, README.md of Purpose/Lane/Hosts/Governance, tracked directly in the hub repo (not nested repos).

## G. Completeness limits
- 16 chat messages captured. GbotAR0 9:20/9:21 relays and GbotQ1's replies to them were not in the context supplied; they are summarized from the brief.
- The transcript tool could not read the main GbotQ1 chat by agent id; it returned the dumping subagent's own run. Hence reconstruction from the supplied parent conversation.
- Timestamps marked `~` are approximate.

## H. Ollama Qwen integration (appended 2026-12-02 ~19:30 ET)
- Edgar [t18u]: "Correct. Connect to Ollama QN on every host, Air, Mini, Studio, your cloud. It should already be installed and all." [t19u]: "Do this inside the folder in the git tree." ("Ollama QN" read as Ollama + Qwen; "your cloud" = the Linux box; "Correct." also approved appending the 9:32-9:39 AM call exchanges to `transcripts/`.)
- Audit result: Ollama was already installed and running on all four hosts. Qwen was present on Air (`qwen2.5-coder:7b`, `qwen3.5:9b`) and Mini (`qwen2.5:7b-instruct`); absent on Studio and box (see `ollama/hosts.json` for what was installed afterwards and live ping results).
- Box: `ollama pull` blocked by sandbox egress policy (blob host resolves to non-public address); Qwen2.5-1.5B-Instruct q4_k_m imported from the official Hugging Face GGUF repo instead. Studio network is slow (~1.5 MB/s).
- Mini free disk was ~912 MiB (< 1 GiB halt floor in section D.2), so no Mini git write or model pull was done; the commit was made through the GitHub API instead of the Mini worktree.
- Files added: `ollama/README.md`, `ollama/hosts.json`, `ollama/connect_qwen.py`. Transcript extended to 42 messages. LAN access to Ollama (port 11434) is closed on all hosts (loopback binding); not changed.
### 2026-12-03 19:42 EST — Standing ElevenLabs Voice SOP (Videos & Podcasts)
- Edgar directed all bots (`@everyone`) that moving forward, all generated voices for videos and podcasts use **ElevenLabs AI** (**Creator** subscription, via signed-in Chrome) with **male or female** voices in **French or English** as specified.
- Integrated into `GbotQ1` memory, `SOPS.md`, `QUEUE_STATE.md`, and `manifest.json` inside `apps/gbotq1-queue-manager/`; serialized per Chrome session (`SOP-Sequentialism`) and parallelizable across disjoint hosts (`SOP-Parallelism`).

### 2026-12-03 21:27 EST — New application-structure modus operandi (Cloudflare edge control room)
- Edgar (Master Team 2) adopted the Cloudflare Durable Objects + Agents SDK schematic with additive improvements (group facets, `/topology`, registry as single source of truth, `LAST_EDGE.json` heartbeat stamps, one domain/folder, Access later) and asked every bot to add it to the master task list, MO, SOPs, memory, and next commands after the ~180-app rhizome `.md` list. Recorded in `SOPS.md` (SOP-EdgeControlRoom) and `QUEUE_STATE.md`.
