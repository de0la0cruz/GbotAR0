# GbotQ1 · Queue & Tail Board — as of Dec 2, 2026, 9:21 AM ET (America/Detroit)

Sources: GbotAR0 relays through 9:19 AM ET (quoted in `transcripts/`), plus the GbotAR0 9:20 and 9:21 AM ET updates **as summarized in the dump task brief** (not independently verified, not in the transcript).

**Capacity:** 4–6 real concurrent workstreams (45 aspirational pool). Zero deletions until verified. Single writer per path.
**Google Drive budget:** 70 GB across all four hosts (44 GB Lane A + 26 GB headroom).
**Mac Mini free disk:** below the 5 GB floor (about 1.8 GiB per the Git-Tree Rule); halt git writes if under 1 GiB.

## Completed (4 per 9:20/9:21 update, plus earlier completions)
| ID | Item |
|---|---|
| GAR-47 | Four-Host Maximization SOP + modular themed sub-apps + Apps Directory Page |
| GAR-46 | Standing Git-Tree rule appended to SOPs + GbotAR0 git tree init/push |
| GAR-43 | Priority 3 four-host GbotAR0 replication |
| GAR-44 | Lane D 4-host disk audit / cleanup sweep (audit) |
| GAR-40 | (9:17) Publishing split + both Desktop symlinks re-pointed and verified |
| GAR-42 | (9:17) Recency-weighted chat archive, SHA-256 verified, 31,830 B |

## For Review — awaiting Edgar (3)
| ID | Item | Gate |
|---|---|---|
| GAR-45 | Lane E · Podcast Weekly AI Updates verification (Apple 6841965866, Spotify 2WcO2iGvIJS27vUGMrDZpq, YouTube Ep 1) | Edgar review of per-platform receipts |
| GAR-37 | Lane A · Gallery 44 GB `aphorisms real extras` Drive upload | Edgar review; then Mini deletion approval (only after Drive verification) |
| GAR-50 | `edgardelacruz.com` + AGNG site pages update | Edgar review |

## Active (5)
| ID | Lane / item | Tail |
|---|---|---|
| GAR-38 | Lane B · stream `04 Workbench` 36.17 GiB Mini → Studio archive | `gzip -t` / `tar -tzf` integrity + retrieval path → Mini cleanup approval |
| GAR-39 | Lane C · AGNG2 quarantine of stale `ag-ng-2` folders + full audit log (active `.git` and `SOURCE` untouched) | audit log posted to chat + archive verify → Mini cleanup approval |
| GAR-49 | `.agng/aen-production-unpark` 4.2 GB zip → Studio → Drive (zero delete) | Drive upload verification before any cleanup gate |
| GAR-51 | Stage 2 · SOP-GitArchitecture.md + 5-SOP byte-identical sync across Mini, Studio, Air, Box | cross-host byte-identity verification |
| GAR-48 | GbotAR0-only GitHub PATs (minimum scope), Studio GitHub sign-in check, Mini repo sync (2 remote commits pulled before 62 local changes pushed) | verify clean sync with zero AGNG2 history bleed |

## Ongoing
- **Item 13:** multi-platform podcast posting (Apple Podcasts Connect, Spotify for Creators, YouTube Podcasts, RSS host), video-only, per SOP-NativeMCP-BrowserFallback. Receipts per platform. Posting needs Edgar's explicit approval.
- **Per-prompt governance tail:** every prompt or significant action updates the git tree, master task list, SOPs, and modus operandi; commit by explicit path with summary message; push (no force) after verification.
- **Open 6th slot / work-stealing:** refill from the 12-item Master Task List under SOP-WorkStealing.

## Steal Log
| # | Time | Task | Source | Destination | Pre-steal check |
|---|---|---|---|---|---|
| 1 | 2026-12-02 9:14 AM ET | GitHub Security Rotation Inventory (read-only inventory of 32 leaked tokens and 62 private keys, counts only; plus Studio GitHub sign-in check) | GbotAR0 head-of-tail queue (GAR-48) | Lane B idle capacity (Workbench waiting on SSH at the time) | Passed: disjoint from `04 Workbench`, read-only, no write-lock conflict |

Note: GbotAR0's 9:19 AM mandate later narrowed GAR-48 to **GbotAR0-only** PATs; the 32/62 secrets stay in AGNG2 and are never touched from GbotAR0 (SOP-GitArchitecture). That newer rule supersedes the inventory scope in Steal #1.
Held sequentially at the time: Mini 2-commit pull / 62-change push, behind the active GbotAR0 git-tree write.

## Timeline of board syncs in this chat
9:05 init (Lanes A–C) → 9:09 +Lane D, docs pipeline, SSH blocker → 9:11 +Lane E, git-tree tail → 9:13 7 active slots + head-of-tail → 9:14 SOP-WorkStealing + Steal #1 → 9:17 SSH live, GAR-40/42 done, GAR-43/49/50 launched → 9:19 3-stage mandate, SOP-GitArchitecture → 9:20/9:21 (per brief) 4 completed, 3 for review, 5 active.
## ElevenLabs Voice Integration Gate (2026-12-03 19:42 EST)
- **Standing Media Voice Rule:** All new video & podcast voiceovers route through **ElevenLabs AI (Creator subscription, signed-in Chrome)** using **male/female** voices in **French or English** as specified.
- **Scheduling Rule:** One active Chrome voice-render lock per host (`SOP-Sequentialism`); disjoint hosts may render in parallel (`SOP-Parallelism`) within the 4–6 active workstream cap.

## Edge Control Room Queue (2026-12-03 21:27 EST)
- **Gate 0 (prerequisite):** comprehensive `.md` list of the rhizome structure of all ~180 apps (feeds `build-registry.py`).
- **Parallel slice A:** `build-registry.py` on Studio → `src/registry.json` (AGNG2 pointer-only).
- **Parallel slice B:** Durable Object scaffolding (`HostStatusAgent`, `AppRegistryAgent` + group facets) and inline control room + `/topology`.
- **Parallel slice C:** heartbeat clients (launchd on Studio/Mini/Air, systemd on box) writing `state/LAST_EDGE.json`.
- **Sequential chain after A–C:** domain purchase (needs Edgar) → deploy → `x-edgar-key` secret → 4 heartbeats → verify → (later) Cloudflare Access.
- **Next GbotQ1 commands after the rhizome list:** `q1.discern` the list into the slices above → `q1.next` promote slice A/B/C up to the 4–6 cap → hold the deploy chain until the domain is confirmed.

## Edge Control Room Queue — revised (2026-12-03 21:29 EST, GbotAR0 leading)
- **Wave 1 (parallel, 6 lanes):** registry-entry.json + rhizome section from AGNG2 Maintainer, Voice Memo Bot, EMAIL, GbotQ1, GbotS1, and the Master Team 1/3 lanes (REGEX, Fotos - Fam, Co-Parenting Aide, Latest in AI, pornotheologist) promoted as slots free. Own folders only.
- **Wave 2 (single writer, GbotAR0):** merge sections into the 180-app `.md`, rerun `build-registry.py`, push pending commits (REGEX 7975a57, Latest in AI 5289b37, GbotQ1 folder, others).
- **Gate:** Edgar reviews the `.md`.
- **Wave 3 (sequential):** group facets + `/topology` → domain route (edgaraiapps.com) → end-to-end verify → Cloudflare Access.
- Worker already deployed at edgar-ai-apps.edgaraiapps.workers.dev with heartbeats from 4 hosts; not LIVE until the domain is attached and verified.

## Owner Priority Order (Edgar, 2026-12-03 21:50 EST)
1. **P1:** Copy every app's files verbatim into `Edgar's AI Applications/` on all hosts and iCloud. Before that, GbotAR0 finishes on my computer, then the three Macs (the `claude-backend.json` files stay in git and are committed on a schedule). The AGNG2 Maintainer's RCA of the bridge-hook rewrite glitch runs in parallel, because it only reads.
2. **P2:** The website: merge the 180-app `.md` → `build-registry.py` → group facets and `/topology` → edgaraiapps.com → end-to-end check → Access. GbotS1 shows a sleeping host as "asleep".
3. **P3:** Posting comes back up. Voice Memo Bot gets the Studio Chrome, and the Aphorisms reels run on my computer. The Mini's packs for memo 159 and up are copied to the Studio. Bluesky resumes from its last memo. Memos 141–145 run alongside at low priority.
- **Paused:** DataAnnotation, until P1 and P2 are done.
- **No scheduling:** Dec 11–13 and Dec 24–27.

## Private Apps Hold Queue (Edgar, 21:53)
Status: QUEUED, held until Cloudflare Access is in place and verified. Do not forget, do not publish.
- PRIV-01 Co-Parenting Aide app: owner-only, Access-gated private side of the site.
- PRIV-02 Fotos - Fam app: Access-gated.
- PRIV-03 AGNG2: Access-gated.
- PRIV-04..33 private-app-01..30: Access-gated.
Rules: pointer-only in the public registry (slug + "private" flag only; no paths, names, case details, or media). Work on them can continue in the git work tree. Promotion gate: Wave 3 Access verified (owner-only policy) -> then private facets go up, one at a time, write-forward.

### Amendment (21:53, per Co-Parenting Aide / Edgar)
PRIV-01 Co-Parenting Aide is Access-only: completely absent from the public registry and /topology, not even by slug or name. It overrides the "pointer-only" rule above for PRIV-01.
