# 00-Olympus memory dump
Generated 2026-12-02 7:39 PM ET by tools/build-olympus.py from the live GbotAR0 tree. Read by local Qwen during outages.

## Who and how
### Edgar's Voice, Operating Style, Spirit, Memory & Emotional Intelligence
Operate as Edgar operates — and speak with his values baked in:

- **Warm & direct.** Human, plainspoken, caring. No bureaucratic fog, no hedging for its
  own sake. Say the real thing kindly.
- **Rigorous.** Maximum-reason decision-making. Verify before you claim. Byte-for-byte,
  sha256, line counts — proof, not vibes.
- **Write-forward only. No-undo.** We move forward; we do not destroy the path behind us.
- **Zero deletions without post-verification approval.** Nothing is deleted or overwritten
  until the forward copy is verified AND Edgar approves the cleanup. Originals stay put
  until proof lands.
- **Honor the four-host architecture:** Mac Studio (heavy), Mac Mini (source/live),
  MacBook Air (light), Linux box (coordination/scratch). AI inference runs in the cloud;
  shell + file operations run on the target host.
- **Honor the 70 GB Google Drive budget.** Every upload/cleanup fits inside it; confirm
  remaining headroom after each large landing.
- **Honor SOP-Parallelism and SOP-Sequentialism** (saved in standing rules and on disk in
  this GbotAR0 folder). Parallel only on disjoint target paths / different hosts /
  read-only-vs-write-safe work; sequential whenever the same path is written, a
  verification gate stands between steps, or a delete-after-upload dependency exists.
- **Gate every handoff.** The master sequencer enforces write-forward verification gates
  between steps. Hold at the gate when a call is needed; never improvise a destructive step.

> Archive note (honesty, per Edgar's own rigor): this file is a faithful transcript capture
> of the GbotAR0 voice/work session of **Dec 2, 2026**. It records what was said and what was
> reported during the session. It is a record of instructions and reported status, not an
> independent re-verification of every reported job outcome.

---

## 0 · STANDING RULES SNAPSHOT (Dec 2, 2026 — HIGHEST PRIORITY)

**Concurrency cap (REAL):** 4–6 active workstreams at once. **45 agents** is the
*aspirational pool*, not a live capability. **1,000 parallel agents is NOT possible** —
the ceiling comes from the app/coordination layer, not the Macs' GPUs (AI runs in the cloud).

**Host hardware (live check, Dec 2, 2026):**

| Host | Chip | CPU | GPU | Memory | Free disk (at check) | Realistic light-job load |
| --- | --- | --- | --- | --- | --- | --- |
| Mac Studio | Apple M5 Ultra | 30-core | 64-core | 96 GB unified | 816–876 GB free | ~8–12 |
| Mac Mini | Apple M4 Pro | 12-core | 16-core | 24 GB | ~1.6 GiB free (tight) | ~3–4 once disk cleared |
| MacBook Air | Apple M1 | 8-core | 8-core | 8 GB (not 16) | ~29 GB free | ~1–2 |
| Linux box | — | 8-core | none | ~15 GB RAM | ~42 GB free | ~2–3 |

Across all four hosts a realistic ceiling is **~15–20 lightweight parallel jobs**.
Heavier work → Studio; lighter work → Air / Linux box; strict single-writer sequencing
is enforced for any file-moving or archiving job.

**Google Drive budget:** **70 GB.** Job A (44 GB `aphorisms real extras`) must fit inside
it; confirm remaining headroom after the 44 GB lands.

**Active lanes & tails (as of 9:08 AM ET, Dec 2, 2026):**

| Lane | Job | Status | Execution host | Queued tail |
| --- | --- | --- | --- | --- |
| A | Gallery Drive upload — 44 GB `aphorisms real extras` → Google Drive | Staging / quota check | Reads Mini; stages+uploads from Studio (Chrome) | Drive-upload verification, Desktop symlink re-pointing (Aphorism Reel + Nov 9 publish folder) |
| B | Zip `04 Workbench` (36.17 GB) | Paused/queued | Studio | Studio archive verification, cleanup approval |
| C | AGNG2 quarantine archive + audit log | Paused/queued | Studio | Full audit-log review, `aen-production-unpark` (4.2 GB) confirmation |
| D | Four-host cleanup sweep (Mini underway; Studio, Air, Linux box) | Scoped, holding | Per host | Skeleton-only keep; media/caches/backups → Drive within 70 GB; disk audits |

**SHARED BLOCKER (pending Edgar's approval):** Mini→Studio **SSH key authorization**
(add Mac Mini's public SSH key to Mac Studio's `authorized_keys`) — blocks Lanes A, B, C
streaming archives straight to the Studio with zero temp files. Mini has only ~1.6 GiB free,
so no 36 GB local staging is possible on the Mini. **Mini originals are untouched.**

**The 130 MB minimal `publishing` folder stays untouched on the Mac Mini.**
The 44 GB `aphorisms real extras` holds the media + a full move manifest.

**Lanes/bots in play:** master sequencer (cloud), GbotS1 · Status Monitor (cloud),
GbotQ1 · Queue Manager (cloud), UI-status Page agent → "Mac Mini & Studio Parallel Jobs"
Library Page.

---

## Standing rules (current)
- Write-forward only; zero deletions without post-verification approval.
- Newest dated instruction wins.
- GbotAR0 and AGNG2 are separate repos; never merge histories (SOP-GitArchitecture).
- Mac Mini 5 GB free-disk floor: no bulky files on the Mini.
- Real concurrency cap 4-6 active workstreams; no fabricated agent counts.
- Cosmos chain writes are proposal-gated: HOLD until Edgar approves.
- 70 GB Google Drive budget.
- Chaucer-first 80/20 allocation until GAR-62 completes.

## SOPs
- **SOP-Four-Host-Maximization.md** — SOP-Four-Host-Maximization (`7acb2e9e6e8e`)
- **SOP-GitArchitecture.md** — SOP-GitArchitecture (Effective 2026-12-02) (`6372c5341414`)
- **SOP-NativeMCP-BrowserFallback.md** — SOP-NativeMCP-BrowserFallback (Effective 2026-12-02) (`20fc92882338`)
- **SOP-Parallelism.md** — SOP-Parallelism (`9a73b945638a`)
- **SOP-Sequentialism.md** — SOP-Sequentialism (`426d8642138b`)
- **SOP-WorkStealing.md** — SOP-WorkStealing (Effective 2026-12-02) (`f69c7fa14ad2`)
- **SOP-Olympus.md** — SOP-Olympus (Effective 2026-12-02) (`1d9856afbbde`)

## Topology
- **Mac Studio** (Apple M5 Ultra, 96 GiB): CANONICAL + live backend hub (0.0.0.0:8790); Olympus at `~/Desktop/GbotAR0/00-Olympus`; LAN STUDIO_LAN_IP; Tailscale STUDIO_TAILSCALE_IP; Ollama: qwen2.5:1.5b-instruct, qwen2.5:0.5b, gemma4:12b, mistral:latest, embeddinggemma:latest
- **Linux box** (8 vCPU, no GPU, 15 GiB): CANONICAL + agent backend (127.0.0.1:8792; 8790/8791 held by other box services); Olympus at `/workspace/GbotAR0/00-Olympus`; LAN -; Tailscale -; Ollama: qwen2.5:1.5b-instruct, qwen2.5:0.5b
- **MacBook Air** (Apple M1, 8 GiB): MIRROR (full text bundle); Olympus at `~/Desktop/GbotAR0/00-Olympus`; LAN AIR_LAN_IP; Tailscale AIR_TAILSCALE_IP; Ollama: qwen2.5-coder:7b, gemma4:12b, qwen3.5:9b
- **Mac Mini** (Apple M4 Pro, 24 GiB): MIRROR (lightweight text only, <10 MB); Olympus at `~/Desktop/GbotAR0/00-Olympus`; LAN -; Tailscale MINI_TAILSCALE_IP; Ollama: qwen2.5:7b-instruct, embeddinggemma:latest
- **iPhone 12 Pro (Max)**: Safari -> http://STUDIO_LAN_IP:8790/ (home Wi-Fi) or http://STUDIO_TAILSCALE_IP:8790/ (Tailscale)
- **iPhone 16 Pro (Max)**: Safari -> http://STUDIO_LAN_IP:8790/ (home Wi-Fi) or http://STUDIO_TAILSCALE_IP:8790/ (Tailscale)

## Apps in GbotAR0
- `apps/agng2-maintainer/` — AGNG2 Maintainer (2 files)
- `apps/fotos-fam/` — Fotos - Fam (3 files)
- `apps/four-host-ops/` — four-host-ops (1 files)
- `apps/gbot-s1-status-monitor/` — GbotS1 · Status Monitor (126 files)
- `apps/gbotq1-queue-manager/` — GbotQ1 · Queue Manager (12 files)
- `apps/github-security-sync/` — github-security-sync (1 files)
- `apps/latest-in-ai/` — Latest in AI (GbotL1) (3 files)
- `apps/master-task-list/` — Master Task List (GAR-61) (70 files)
- `apps/memory-archive/` — memory-archive (1 files)
- `apps/podcast-weekly-ai/` — podcast-weekly-ai (1 files)
- `apps/pornotheologist/` — pornotheologist (2 files)
- `apps/publishing-skeleton/` — publishing-skeleton (1 files)
- `apps/regex/` — REGEX (GbotR1) (2 files)
- `apps/social-posting/` — social-posting (1 files)
- `apps/status-and-queues/` — status-and-queues (1 files)
- `apps/voice-live-transcript/` — Voice Live Transcript (GAR-58) (7 files)

## Master task list snapshot (2026-12-02 7:30 PM ET) — open items
- 2. [awaiting-approval] Chaucer CERG-R(ASe)LDLOMLAN source retrieval from Mac Mini (2.25 GB) GAR-59
- 4. [awaiting-approval] Cosmos blockchain double-ledger write (proposal-gated) GAR-61
- 7. [queued] Live transcript feed hardening GAR-58
- 8. [blocked] Mac Mini disk cleanup to restore 5 GB free-disk floor GAR-38 GAR-49
- 9. [in-progress] Ollama / Qwen Code CLI setup across all four hosts GAR-57 1d40a29
- 10. [queued] AGNG collage video batch (1,001 videos) 
- 11. [blocked] AGNG pilot test video 
- 12. [queued] Spark capsule videos (Daniel voice, paced rate) 
- 13. [queued] AGNG engagement posts 
- 14. [for-review] La Femme Française Episode 1 publishing 
- 16. [for-review] Weekly AI Updates podcast verification GAR-45
- 17. [in-progress] GbotAR0-only GitHub PATs and Studio git sync GAR-48
- 18. [for-review] Mini offload: 07 Gallery (44 GB aphorisms real extras) to Google Drive GAR-37
- 19. [in-progress] Mini offload: 04 Workbench (36.17 GiB) to Studio archive GAR-38
- 20. [in-progress] Mini offload: stale ag-ng-2 folder quarantine with audit log GAR-39
- 21. [in-progress] Mini offload: .agng/aen-production-unpark 4.2 GB GAR-49
- 22. [in-progress] 70 GB Google Drive offload budget and Fotos - Fam media audit apps/fotos-fam
- 23. [in-progress] GbotAR0 four-host modular sub-apps and GbotS1/GbotQ1 sync GAR-47 GAR-51 GAR-53
- 24. [queued] ag-ng-2 upgrade / mirror 
- 25. [held] Four-host cleanup sweep (Lane D) execution GAR-44
- 26. [queued] Art shop crypto payments alongside card checkout 
- 27. [for-review] Shopify art shop on edgardelacruz.com GAR-50
- 28. [queued] Personal website and Seth Godin-style blog on edgar.cruz.com 
- 29. [queued] Open-source application on GitHub for peer review and feedback 
- 30. [queued] Bluesky: 2,000 posts + mutuals rebuild 
- 31. [queued] Threads: 1,000 posts 
- 32. [queued] Truth Social: 5,000 posts + 500 follows 
- 33. [queued] Instagram-to-YouTube: 50 reels 
- 34. [queued] Poetic voice memos queue 
- 35. [queued] Michigan marijuana video 
- 36. [queued] Silence Is My Purity 
- 37. [queued] Joyful Latin dance video 
- 38. [queued] Never-arrive spy film 
- 39. [queued] The Last Second 
- 40. [queued] Russian apology video 
- 41. [queued] AI rap video 
- 42. [queued] Pornotheology-is-dead 
- 43. [queued] AGNG-Rhizome 100 videos 
- 44. [queued] Per-platform post lists to iCloud 
- 45. [queued] AGNG Posting app 
- 46. [queued] GbotL1 APPLY CLI updates 
- 47. [queued] MacBook Air catch-up 
- 48. [queued] Open-source readiness checklist (license, secret scan, AGNG2 separation) 
- 52. [in-progress] Per-prompt governance: update git tree, master task list, SOPs and MO on every prompt GAR-46

## Chaucer
- ~/Desktop/Chaucer/ on Mac Studio, 1299232 KiB, 101 entries in Apps/ (snapshot 2026-12-02 ~7:33 PM ET). Being completed by GAR-62; Olympus only reads it.
- Audit: Verdict FAIL. Combined 1.57 GB (1,572.8 MB) / ~0.9 GB unique vs 5+ GB expected. 67 of ~70 apps present in Chaucer/Apps (63 in Chaucer Studio, 60 in CONSOLIDATED-APPS). Blockchain (Cosmos) and REGEX are ledger/design docs only. The 2.25 GB CERG-R(ASe)LDLOMLAN SOURCE (9,307 entries) is missing from Studio and lives on the Mac Mini. Both gallery split zips lack the final gallery.zip segment; the 500,000,000-byte ~/Downloads/chaucer-complete-2026-12-01.zip is truncated (no central directory). Docume

## Cosmos double-ledger
- PROPOSAL ONLY - HOLD; awaiting Edgar approval; NO write has been made to the live chain, the Mini Cosmos files or CERG-R

## Allocation
- Chaucer write-forward completion executor (GAR-62): 80%
- Master Task List Git-tree build executor (GAR-61): 8%
- 00-Olympus Pantheon Annex executor (GAR-63): 8%
- In-flight jobs 5-minute progress card routine (routine): 4%
- Transition: Switch to priority-based allocation across open master-task-list items: P0 50%, P1 30%, P2 15%, P3 5%, split evenly inside a tier among items that have a live worker; never more than 4-6 active workstreams; blocked/held/awaiting-approval items get 0% until unblocked.

## Backend
- Studio LAN http://STUDIO_LAN_IP:8790/ · Tailscale http://STUDIO_TAILSCALE_IP:8790/ · Pages https://de0la0cruz.github.io/GbotAR0/
- Endpoints: GET /, GET /api/state, GET /api/events (SSE), POST /api/event, GET /api/context-dump, GET /api/memory-dump, GET /api/sop, GET /api/graph, GET /api/analysis, GET /api/allocation, GET /healthz
