# Critical Path — live audit, Fri Dec 18, 2026, ~10:12 AM ET

Baseline: `/workspace/GbotAR0/MASTER_TASK_LIST_2026-11-27_to_2026-12-18.md` (70 items: 18 Done, 4 Running, 35 Waiting, 13 Queued → **18/70 = 26% Done**).
Live checks run 10:08–10:12 AM ET on Box VM, Mac Mini and Mac Studio (read-only). Percentages come only from real counts; where no countable denominator exists, the item shows 0% (waiting/queued) with its stage.

## Tier roll-up (from the master list)
- P1 Productions: 2/18 Done = 11%
- P2 Applications: 8/20 Done = 40%
- P3 Miscellaneous: 5/22 Done = 23%
- P4 Jobs & Meetings: 2/10 Done = 20%

## A. Live right now / active blockers
1. **500-Page Combined Memory Summary — Box forward pass (S001–S025, Grok TUI)** — **16/25 = 64%** — **Box VM**. S016 finished 10:10:55 AM ET; ~3.8 min/section → ETA ≈ 10:45 AM ET. Next gate: S025 done.
2. **500-Page Combined Memory Summary — Mini backward pass (S050–S026, gemma4:12b)** — **6/25 = 24%** — **Mac Mini**. S050–S045 done (S045 at 10:07:48 AM ET); S044 in progress (3/9 windows at 10:11 AM ET); ~9.6 min/section → ETA ≈ 1:10 PM ET. 30 of 37 window outputs so far ended with `done_reason "length"` → review at assembly. Next gate: S026 done.
3. **500-Page Combined Memory Summary — overall sections** — **22/50 = 44%** (16 forward + 6 backward) — **Box VM + Mac Mini**. Gate: sync Mini outputs into box `mini-out/` (only S050 of 6 is staged there now), then `assemble.py` → `COMBINED-500P-SUMMARY-2026-12-18.md` (refuses unless all 50 sections exist).
4. **Studio duplicate quarantine (`quarantine_duplicates.py`, PID 92871)** — **14 finished parts** (part-015 still `.zip.inprogress`, 4.13 GB, growing slowly; no total part count known → no % computable) — **Mac Studio**. Running ~14 h 52 m at ~83–98% CPU. Gate: Edgar's keep-running decision; keep parts until Drive copies are SHA-256 verified.
5. **Studio disk headroom** — n/a (free space, not a task) — **Mac Studio**. Free space fell during this audit: 82 GiB (10:08) → 76 GiB (10:10) → **69 GiB (10:11 AM ET)**; the 9:32 AM audit reported 91 GiB. Cause not identified (no local snapshots). Watch item.
6. **Coordination loop `llm-coord`** — **0% (paused)** — **Mac Studio** (+ Mini/Air/Box workers). `state/status.json`: "paused (remove ~/relay-work/llm-coord/PAUSE to resume)", cycle 0, queue done_total 0. `box_server` 100.82.160.85:8795 — resolve the port 8795 clash with the Discerner before any resume. Gate: Edgar's go.

## B. Priority 1 — Productions
7. **P1-01 Off-Studio 500-Page Combined Memory Summary Pass** — **22/50 = 44%** — **Box VM + Mac Mini** (Studio 70B source done). See items 1–3.
8. **P1-17 Studio 70B Reading of Combined Memory Bundle** — **786/786 = 100%** — **Mac Studio** (box mirror). Done 7:57 AM ET.
9. **P1-16 Michigan Snow Selfie Edits** — **3/3 = 100%** — **Box VM**. Done Dec 17.
10. **P1-02 Voice-Memo Video Pipeline & Multi-Platform Posting** — **0% of the resume (waiting)**; memo 264 rebuilt and live on YouTube — **Studio, Mini, Box**. 265+ waiting on Studio Photos access and Edgar's resume; Spotify needs the Spotify for Creators passkey sign-in. Gate: Edgar's resume + Studio Photos/Spotify sign-in.
11. **P1-03 Voice-Memo Podcast Shows & RSS (YouTube / Spotify / Apple)** — **207 video episodes in the live Apple-only feed** (no fixed total → no %); Apple submission has no receipt — **Studio, Box**. Gate: Edgar's Apple Podcasts sign-in.
12. **P1-06 Edgar's Life in Video** — **0 episodes rendered (0%)** — **Studio, Box** (GbotF1). Plan + first chunk list await review; Studio `life-in-video-watch` LaunchAgent last exit 127.
13. **P1-04 Weekly AI Updates Podcast Ep 1** — **3/3 platforms live (Apple, Spotify, YouTube)**; feed enclosure decision open — **Box, Studio**. Gate: MP4 vs MP3 enclosure decision + receipt review.
14. **P1-05 La Femme Française** — **YouTube live; Spotify + Apple pending (no % computed)** — **Box, Studio**. Gate: Spotify 8-digit code (Apple skipped per skip-2FA rule).
15. **P1-07 AGNG-Rhizome 100 Videos** — **25/100 = 25% published on Apple (eps 100–076)** — **Studio, Box**. 075–001 staged; pilot ep 075 review pending; parked behind voice-memo posting.
16. **P1-08 Silence Is My Purity** — built; **3 Bluesky posts recorded**; other platforms unverified — **Box**. Queued.
17. **P1-09 Joyful Latin Dance** — built; **1 Bluesky post recorded**; others unverified — **Box**. Queued.
18. **P1-10 Never-Arrive Spy Film "MISIÓN: LLEGAR"** — built; review page published; social posting unverified — **Box**. Queued.
19. **P1-11 The Last Second** — built; Bluesky upload rejected Nov 24 (daily limit); others unverified — **Box**. Queued.
20. **P1-12 Russian Apology Video (DM to STZ)** — 10-min film posted on Bluesky; **10-s DM cut not sent** — **Box**. Queued.
21. **P1-13 Edgar's AI Rap Video** — built; no posting record — **Box**. Queued.
22. **P1-14 Pornotheology-is-Dead Art Video** — `final.mp4` ready, "Not posted"; GM-066 rebuild awaiting review — **Box**. Queued.
23. **P1-15 Michigan Legal Video** — built (3 takes); no posting record — **Box**. Queued.
24. **P1-18 Other Creative Video Builds** — REG-15 French 001 re-rendered, awaiting Edgar's review — **Box, Studio**. Queued.

## C. Priority 2 — Applications
25. **P2-03 Live LLM Steering Dashboard (:8797)** — running; HTTP 200 on :8797 — **Mac Studio + Box proxy**. Tests/commit wait on loop resume.
26. **P2-14 Cosmos Double-Ledger** — box copy 95 entries, chain VALID (last append Dec 9); post-Dec 9 sync unverified — **Studio + all hosts**.
27. **P2-04 Always-On Local LLM Coordination Loop** — **0% (paused)** — **Studio, Box**. Gate: Edgar's go + port 8795 check.
28. **P2-05 Local Model Mesh, Mini MCP Bridge & Boot Automation** — mesh run 3: **6/6 host models answered**; waiting on Edgar's decisions — **Studio, Mini, Air, Box**.
29. **P2-01 Mac Studio Chaucer App** — box `main` ahead 4; cross-host merge paused — **Studio, Mini, Box**.
30. **P2-06 edgardaiappswebsite Owner Control Room** — GitHub Pages 200; Cloudflare/domain live not verified — **Box, Cloudflare**. Gate: Edgar (push + domain account).
31. **P2-07 edgardelacruz.com & AGNG Pages** — domain resolves; HTTPS not verified — **Box**. Gate: Porkbun DNS/hosting check.
32. **P2-08 master-task-list App & 2-Branch Git Tree** — branch ahead of origin (not pushed) — **All 4 hosts**. Gate: Studio Full Disk Access + visibility decision.
33. **P2-10 Live Discerner Agent (:8795)** — Studio :8795 HTTP 200; Mini discerner running — **All 4 hosts**. Port clash risk with loop.
34. **P2-11 Ollama Studio Voice-Memo Podcast App & Podcast-Posting App** — built, awaiting review; review dashboard (:18768) HTTP 200 — **Studio, Box**.
35. **P2-15 ag-ng-2 Control Layer & 4-Host Parity** — 4 local AGNG2 commits unpushed (Studio gh auth expired) — **All 4 hosts**.
36. **P2-02 GbotAR0 Consolidated Package & Hub Apps** — **100% (Done)** — Box, Studio, Mini.
37. **P2-09 gbotar0-status-tracker & 44 Chaucer Branches** — **100% (Done)** — Box.
38. **P2-12 Studio Voice-Memo Project Git App & Posted Counts Dashboard** — **100% (Done)** — Studio, Box.
39. **P2-13 AGNG Posting App on Studio with Box Mirror** — **100% (Done)** — Studio, Box.
40. **P2-16 Tailnet Device-to-Device Connect App Folders** — **100% (Done)** — Box.
41. **P2-17 Rhizomic Architecture Schematic & AI Applications Consolidation** — **100% (Done)**; schematic still "DRAFT FOR EDGAR'S VERIFICATION" — All hosts + iCloud.
42. **P2-18 Public Peer-Review Bot Repos, Pages, Master Teams** — **6/7 = 86% peer-review repos created**; item marked Done — Studio, Box, GitHub.
43. **P2-19 Codex-Ollama Terminals Public GPT Pair / Owner UI** — **100% (Done)**, running — Studio.
44. **P2-20 Latest in AI App** — Dec 15 report delivered; apply gaps queued — Box.

## D. Priority 3 — Miscellaneous
45. **P3-19 GbotAR0 JSON Export & Studio Duplicate Quarantine** — 14 finished parts, part-015 in progress — **Studio, Box**. See item 4.
46. **P3-02 Mac Mini Mirror Export & Box Disk Cleanup Review** — no usable non-iCloud GbotAR0 copy on Mini; box 4.5 GiB free, 16.32 GiB reclaimable itemized, 0 deleted — **Mini, Box**. Gate: Edgar's direction.
47. **P3-08 Social Growth & Crossposting Backlog** — **Bluesky mutuals 891/1000 = 89%**; IG Reels → YouTube **6/50 = 12%**; X→Bluesky phase 1 498/500 — **Box, Studio, Mini**. Queued/paused.
48. **P3-21 LaunchAgent Health** — Studio 11 agents with nonzero last exit; Mini `aen-attest` exit 127 — **Studio, Mini**. Gate: Edgar's direction.
49. **P3-05 Full Disk Access & gitmesh / auto-commit** — Studio gitmesh exit 127 — **Studio, Mini**.
50. **P3-04 Mac Mini Disk Recovery & Studio Offload Archives** — completion unverified; Mini 40 GiB free — **Mini, Studio, Drive**.
51. **P3-16 Studio Chrome Apple Events JS & ElevenLabs / Spotify sign-ins** — waiting — Studio.
52. **P3-07 Starlink & Tailscale DELACRUZ Mesh** — two v4 dishes merge undecided — Box, Studio, Mini.
53. **P3-06 Git LFS Rhizome Design** — design only; billing decision — Studio, GitHub.
54. **P3-15 Exposed Secrets Rotation & OpenAI Key Audit** — rotation confirmations not evidenced — All.
55. **P3-20 Family SOP Messages Sends** — Dec 18 sends await Edgar's OK — Studio, Mini.
56. **P3-22 Voice-Memo Footage Exclusion & Privacy Screening** — review commit held for approval — Studio, Box.
57. **P3-09 Pen Pals / P3-10 Thot rename / P3-13 80/20 7B (deleted) / P3-17 anti-god-essays syncs** — waiting — various.
58. **P3-14 Frontier CLI / Latest-in-AI Waves** — queued, routines paused — Box.
59. **Done:** P3-01 Studio Disk Audit, P3-03 Box Disk Quarantine & Offloads, P3-11 Night Closeout, P3-12 Centralized Monitoring SOP, P3-18 Per-App Memory/SOP files — **100%**.
60. **Box disk** — 4.5 GiB free (97%) on /workspace — watch item for assembly output.

## E. Priority 4 — Jobs & Meetings
61. **P4-01 Job Quizzes & Assessment Prep** — Medix + System One done; Turing, DataAnnotation, Experis waiting on Edgar — Studio, Box.
62. **P4-03 Chaucer Email & Calendar App** — Lisa York set for Jan 13; 3 Indeed drafts awaiting go-ahead — Studio.
63. **P4-04 Dec 9 & Dec 16 Call Transcripts / Handovers** — 44/44 routines paused pending authorization — All.
64. **P4-06 Dec 2 Hearing Outcome Follow-Through** — sections B–C unchecked — Studio, iCloud.
65. **P4-07 IOP Enrollment / Charlie Health Exhibit** — enrollment not confirmed — Studio, iCloud.
66. **P4-08 Holly King Reschedule / P4-09 Finance Events → January (11 events)** — blocked on Studio Calendar permission — Studio.
67. **P4-10 Co-Parenting Aide Lane Holds** — footage-exclusion commit on hold — Box.
68. **Done:** P4-02 Resume Integration, P4-05 Dec 2 Court Hearing Prep — **100%**.

## Inspiration from Other Apps on iCloud
Non-recursive listings only (Mac Studio and Mac Mini via the device shell).
- **iCloud Drive top level (Studio):** numbered root folders 00–13 (Start Here … Root Sorted 2026-12-14), plus `Edgar's AI Apps`, `Edgar's AI Applications`, `AGNG2`, `Chaucer`, `Co-Parenting Aide`, `Fotos - Fam`, `GbotAR0`, `Latest in AI`, `Muse AI`, `REGEX SOURCE`, `Rhizome 26 through 100`, `VOICE MEMOS CANON SOURCE`, `Voice Transcripts`, `How to Deal with Edgar`, `SOP-CONSOLIDATED.md`, `LLM-Master-Skill.md`, `PENDING-TO-POST-2026-12-15.md`, `Two Starlinks - Studio network plan.pdf`, `Studio Storage Recovery 2026-12-17`, `Studio Cloud Offload Audit`.
- **`Edgar's AI Apps`:** AGNG2, Book on Edgar, Latest in AI, Trauer, What a System Owes a Life, gamut-video, live-roster, mini-handoffs, muse-agent-mcp-bridge (running on Mini), ollama-essays-S13, _audit; docs STRUCTURE.md, LOCATION-MASTER-2026-12-14.md, NESTED-REPOS.md, ICLOUD-APP-POINTERS, SOP-TOKEN-REFRESH-UPSTREAM.
- **`Edgar's AI Applications`:** 00-schematics-and-audit, 01-core-hubs, 02-independent-bot-apps, 03-extraneous-desktop-and-icloud-apps, 04-centralized-archive-bin, Chaucer, apps/, edgardaiappswebsite, ollama-parallel-agents, run.exe, MANIFEST*.json.
  - apps/01-core-hubs: agng2-box-frontier, chaucer, chaucer-studio, gbotar0
  - apps/02-independent-bot-apps: 16 bot apps (agng2-maintainer, rhizombics podcast, context-memory-bridge, email-calendar-ops, fotos-fam, queue manager, status monitor, latest-in-ai, master teams 1–3, pornotheologist, regex-bot, voice-memo-bot …)
  - apps/03-extraneous…: 44 entries (agng-posting, agng-rhizome-production, edgars-life-feed, french-woman-podcast, master-task-list, olympus, obsidian-vault, muse-ai, …)
- **Caveat:** the small iCloud docs (README.md, STRUCTURE.md, LOCATION-MASTER, SOP-CONSOLIDATED) are `dataless` cloud-only placeholders on the Studio, so they were not read (reading would trigger a download). Inspiration content came from the box mirrors: `/workspace/edgars-ai-applications/` (README, POINTER, 00-schematics RHIZOMIC-SCHEMATIC, WEBSITE-UI-ARCHITECTURE), `/workspace/RHIZOME-ARCHITECTURE-SCHEMATIC.md`, `/workspace/GbotAR0/apps/*`.

### Patterns worth adopting
1. **Numbered container layout (00–04 groups + 00–13 root folders)** — group the critical path the same way (live / P1 / P2 / P3 / P4) with one index file per group.
2. **One launcher for every app (`run.exe --list / --run <app>`)** in Edgar's AI Applications — a single status command that prints each critical-path item's % and host.
3. **Per-app ledger + manifest + registry** (each `apps/*` has `ledger/cosmos_chain.jsonl`, `app.manifest.json`, `registry.json`) — log every % change as an append-only ledger line with host and ET time.
4. **Board split into Completed / For Review — awaiting Edgar / Active** (GbotQ1 `QUEUE_STATE.md`) — surface Edgar's gates in one "awaiting Edgar" block.
5. **Honest status vocabulary** (`master-critical-tasks.json`: VALID, running, queued, held, blocked-on-Edgar; never GREEN/LIVE unverified) and the website plan's idea that Macs report status to one URL instead of apps you must open — fits a live critical-path page.
