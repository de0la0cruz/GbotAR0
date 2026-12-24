# GRILL QUESTIONS — 2026-12-02 (00-Olympian · GbotAR0)

Generated 2026-12-02 ~8:05 PM ET by GbotAR0 (GAR-64). Write-forward only. Offline-readable. Most recent first; older blocking items are cross-linked by ID.

**31 items, 54 questions.** Source of truth: `00-Olympus/` on Mac Studio and my computer (verbatim folder name `00-Olympus` on all 4 computers). GitHub copy: `00-Olympian/`.

## How to answer
Reply with the question number and your answer, e.g. "Q9 yes, core 1.4 GiB first". Anything not answered stays on HOLD.

## Device exchanges (live, read-only, 7:59–8:01 PM ET)

| Host | Reach | Free disk | Olympus | Server | Ollama |
|---|---|---|---|---|---|
| Mac Studio | connected | 789 GiB free | ~/Desktop/GbotAR0/00-Olympus present (13 entries) | :8790 HTTP 200 (local); /grill/ HTTP 404 (not served) | qwen2.5-coder:7b (4.7 GB) installed; qwen3-coder:30b still pulling (`ollama pull` PID 18908 since 6:45 PM ET, not yet in `ollama list`; last reading 37% at 7:54 PM ET) |
| Mac Mini | connected | 896 MiB free (917,448 KiB) - below 5 GB floor | ~/Desktop/GbotAR0/00-Olympus present (12 entries, no state/) | not a server host | qwen2.5:7b-instruct, embeddinggemma (no new pulls; paused under floor) |
| MacBook Air | connected | 19 GiB free | ~/Desktop/GbotAR0/00-Olympus present (13 entries) | reached Studio http://STUDIO_TAILSCALE_IP:8790/ over Tailscale: HTTP 200 | qwen2.5-coder:7b, gemma4:12b, qwen3.5:9b |
| Linux box (my computer) | local | 36 GiB free on /workspace | /workspace/GbotAR0/00-Olympus present | :8792 HTTP 200 | none (box egress to Ollama storage blocked) |
| iPhone 12 Pro (Max) | not connected to Grok Bot at 8:00 PM ET; no filesystem/SSH mount | n/a | reads Olympus via Studio Tailscale dashboard http://STUDIO_TAILSCALE_IP:8790/ | client only | n/a |
| iPhone 16 Pro (Max) | not connected to Grok Bot at 8:00 PM ET; no filesystem/SSH mount | n/a | reads Olympus via Studio Tailscale dashboard http://STUDIO_TAILSCALE_IP:8790/ | client only | n/a |

## Regex findings (real counts)

| Source | bytes | approval_gate_P1-P5 | GAR_task_id | HOLD | approve/approval | blocked/blocker | awaiting/pending/waiting | decision/go-ahead/permission | 2FA/code/auth | promise (will/I'll/queued/in-progress) | percent |
|---|---|---|---|---|---|---|---|---|---|---|---|
| WRITE-FORWARD-PROPOSALS.md (Studio, copied read-only) | 4497 | 5 | 2 | 0 | 7 | 0 | 1 | 0 | 0 | 0 | 0 |
| master-task-list.json | 50128 | 0 | 80 | 3 | 25 | 7 | 9 | 0 | 4 | 90 | 3 |
| MASTER-TASK-LIST.md | 27159 | 0 | 4 | 1 | 18 | 4 | 6 | 0 | 4 | 54 | 3 |
| proposal-2026-12-02.md (Cosmos) | 3981 | 0 | 0 | 1 | 4 | 0 | 2 | 0 | 0 | 1 | 0 |
| call-2147a478 relayed notes | 3068 | 2 | 0 | 0 | 1 | 0 | 0 | 3 | 1 | 0 | 0 |
| GbotAR0-STANDING-INSTRUCTION-ARCHIVE-2026-12-02.md (9:00-9:10 AM ET voice turns) | 31830 | 0 | 1 | 0 | 14 | 8 | 5 | 8 | 0 | 14 | 0 |
| SOP-Olympus.md | 5501 | 0 | 4 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 3 |
| **Total** | | 7 | 91 | 5 | 69 | 20 | 23 | 11 | 9 | 159 | 9 |

Distinct gates: P-1, P-2, P-3, P-4, P-5. Distinct GAR IDs: GAR-37, GAR-38, GAR-39, GAR-42, GAR-44, GAR-45, GAR-46, GAR-47, GAR-48, GAR-49, GAR-50, GAR-51, GAR-53, GAR-57, GAR-58, GAR-59, GAR-61, GAR-62.

Graphify base (dumps/olympus-graph.json): 92 nodes, 1838 edges, from 135,002 files in 34 tranches. Escalations: {"blocker": 26863, "awaiting_approval": 128, "hold": 37045, "stall_fail": 15521, "needs_browser": 143, "escalation": 1628}. Tone %: {"positive": 36.9, "frustration": 33.4, "urgency": 10.2, "correction": 13, "warmth": 6.5}.

## The grill (most recent first)

### 1. [OLY-1] Olympian vs Olympus naming (GAR-64, this file)
- **When:** 7:57 PM ET, call-2147a478
- **Edgar's words:** "Add the completed grill to the GitHub tree in a repo/folder called Olympian (O-L-Y-M-P-I-A-N), not Olympus." / "Use whatever the folder is actually named on the Mac Studio and on my computer as the source of truth."
- **Our words / facts:** The host folders stay `00-Olympus` (verbatim on all 4 computers). GitHub gets a new write-forward `00-Olympian/` beside `00-Olympus/`; nothing renamed or deleted.
- **What is waiting:** Whether the host folders should also get an Olympian name.
- **Q1.** Do you want `00-Olympian` to stay GitHub-only, or should I add a `00-Olympian` alias (symlink, no rename) next to `00-Olympus` on Studio, Mini, Air and my computer?
- **Q2.** Should future Olympus files go to `00-Olympian/` on GitHub from now on, or keep both trees in step?
- **Depends on (older/linked):** OLY-2, GAR-63
- **Graphify links:** `agent:GbotAR0`↔`app:GitHub` (w 193); `agent:GbotAR0`↔`host:Mac Studio` (w 162); `agent:GbotAR0`↔`host:Linux box` (w 824); `app:GitHub`↔`host:Mac Studio` (w 110); `app:GitHub`↔`host:Linux box` (w 104); `host:Mac Studio`↔`host:Linux box` (w 205)
- **Next once approved:** If alias: one symlink per host (tiny, Mini-safe) + SOP-Olympus addendum.

### 2. [OLY-2] Studio dashboard does not serve grill/ files
- **When:** 8:00 PM ET live check
- **Edgar's words:** "saved into the Olympus app ... on every host: ... iPhone 12 Pro, and Edgar's iPhone 16 Pro"
- **Our words / facts:** Studio :8790 returns 404 for /grill/. The running server (backend/server.js) has a fixed route list; I did not touch it.
- **What is waiting:** iPhones can only reach the grill through GitHub (private repo, signed-in) or after a server route is added.
- **Q3.** May I add read-only `/api/grill` routes to `backend/server.js` and restart the Studio Olympus server (a few seconds of downtime for the iPhone dashboard)?
- **Depends on (older/linked):** OLY-1, PAGES
- **Graphify links:** `host:Mac Studio`↔`device:iPhone 12 Pro` (w 12); `host:Mac Studio`↔`device:iPhone 16 Pro` (w 15); `device:iPhone 12 Pro`↔`device:iPhone 16 Pro` (w 13)
- **Next once approved:** New dated server file or append routes; restart PID 25514; re-run smoke test 11/11.

### 3. [NOTES] Mac Notes permission card
- **When:** ~7:53 PM ET (girl-name lookup)
- **Edgar's words:** "Edgar asked for a girl name based on the last eight hours of activity"
- **Our words / facts:** "I could not check your Mac Notes app because it needs your permission on the card in chat first." Live check 8:00 PM ET: mac_read_notes = needs_permission on Studio, Mini and Air.
- **What is waiting:** Apple Notes are unread for every lookup.
- **Q4.** Do you grant Grok Bot read access to Apple Notes, and on which Mac (Studio, Mini, Air)?
- **Q5.** Once granted, should I re-run the girl-name lookup (current answer: Vivienne, then Muse) including Notes?
- **Graphify links:** `host:Mac Studio`↔`host:Mac Mini` (w 270); `host:Mac Studio`↔`host:MacBook Air` (w 140); `host:Mac Mini`↔`host:MacBook Air` (w 157)
- **Next once approved:** Re-run lookup over Notes; append result to this file as a dated addendum.

### 4. [OLLAMA-30B] qwen3-coder:30b pull and offline Olympus failover
- **When:** 7:48-7:59 PM ET
- **Edgar's words:** "a full playable context + memory dump for standalone Ollama/Qwen failover"
- **Our words / facts:** Studio: qwen2.5-coder:7b 100% (7:48 PM ET); qwen3-coder:30b ~37% at 7:54 PM ET, still pulling at 7:59 PM ET (PID 18908). Runner auto-picks largest Qwen. Mini paused (896 MiB free). Air has 7b. Box blocked.
- **What is waiting:** Choice of default model and what happens if the 30b pull stalls.
- **Q6.** Keep the 30b pull running to the end (~9:30 PM ET estimate), or stop at 7b?
- **Q7.** When 30b lands, should it become the default for `play-olympus-qwen.sh` on Studio, with 7b on Air as backup?
- **Q8.** Mini stays without a new model until the 5 GB floor is back: agreed?
- **Depends on (older/linked):** MINI-FLOOR
- **Graphify links:** `app:Ollama/Qwen`↔`host:Mac Studio` (w 63); `app:Ollama/Qwen`↔`host:Mac Mini` (w 75); `app:Ollama/Qwen`↔`host:MacBook Air` (w 58); `host:Mac Studio`↔`host:Mac Mini` (w 270); `host:Mac Studio`↔`host:MacBook Air` (w 140); `host:Mac Mini`↔`host:MacBook Air` (w 157)
- **Next once approved:** Verify `ollama list`, run `--ask` test on 30b, record in Olympus context dump (new dated file).

### 5. [PAGES] GitHub Pages enablement
- **When:** ~7:45 PM ET (GAR-63 result)
- **Edgar's words:** "put it on a GitHub website so that I can see it as a UI"
- **Our words / facts:** docs/index.html + docs/olympus-data.json pushed (clean). Pages NOT switched on: de0la0cruz/GbotAR0 is private and docs/ holds ~200 ops/SOP files that would become public on main /docs.
- **What is waiting:** The public UI.
- **Q9.** Publish only the clean Olympus UI on a separate `gh-pages` branch (ops docs stay private)?
- **Q10.** Or enable Pages on `main /docs` and accept those ~200 files going public?
- **Q11.** Note: GitHub Pages from a private repo needs a paid plan; is your account on one, or should the UI live in a new public repo?
- **Depends on (older/linked):** OLY-1, OPEN-SOURCE
- **Graphify links:** `app:GitHub`↔`agent:GbotAR0` (w 193)
- **Next once approved:** Create gh-pages with docs/index.html + olympus-data.json only; secret scan; enable Pages; share URL.

### 6. [ROUTINE-5MIN] 5-minute progress card routine and front-end retry
- **When:** 7:32 PM ET onward
- **Edgar's words:** "5-minute post-it routine and front-end retry downloads" (call-2147a478)
- **Our words / facts:** Cards posted 7:32, 7:40, 7:48, 7:54 PM ET; silence rule skips cards when nothing moved; Mini mirror-export skipped while under the floor.
- **What is waiting:** End time and retry policy.
- **Q12.** Keep the 5-minute card until 1:00 AM ET, stop when Chaucer hits 100%, or change cadence (10 / 15 min)?
- **Q13.** Should failed front-end downloads be auto-retried, and how many times before I tell you?
- **Depends on (older/linked):** P-3, OLLAMA-30B
- **Graphify links:** `agent:GbotAR0`↔`app:Master Task List` (w 103)
- **Next once approved:** Update routine; log the rule in SOP-Olympus addendum.

### 7. [P-5] Chaucer P-5: copy 2 consolidated-only apps into Apps/
- **When:** 7:32 PM ET (WRITE-FORWARD-PROPOSALS.md)
- **Edgar's words:** "write-forward"
- **Our words / facts:** `latest-in-ai` and `the-listening-hall` exist only in CONSOLIDATED-APPS/. Additive `rsync --ignore-existing`.
- **What is waiting:** Apps/ shows 67 not 69.
- **Q14.** Approve P-5 (additive copy, no overwrite)?
- **Depends on (older/linked):** GAR-62
- **Graphify links:** `app:Chaucer`↔`host:Mac Studio` (w 10); `app:Chaucer`↔`app:Latest in AI` (w 3); `host:Mac Studio`↔`app:Latest in AI` (w 50)
- **Next once approved:** Run rsync; re-run completeness check; Apps/ = 69.

### 8. [P-4] Cosmos double-ledger live write (Master Task List + Muse closure)
- **When:** 7:31 PM ET proposal; HOLD
- **Edgar's words:** "every action is two linked entries sharing one actionId" (7:26 PM ET live call); Muse marked done on Edgar's word 7:22 PM ET.
- **Our words / facts:** Proposal seq 3991-3994 hash-verified against tip 3990. Nothing written to the live chain. Ledger is live, so re-propose against current head before sealing.
- **What is waiting:** Live chain write.
- **Q15.** Approve sealing the 4 entries (GAR61-MTL-20261202-1930 and GAR61-MUSE-20261202-1931) one at a time with append_attestation.py?
- **Q16.** Should GAR-62/GAR-63/GAR-64 also get their own double-ledger pairs before sealing?
- **Depends on (older/linked):** GAR-61, MUSE
- **Graphify links:** `app:Cosmos ledger`↔`app:Master Task List` (w 14); `app:Cosmos ledger`↔`agent:Muse AI` (w 29); `app:Cosmos ledger`↔`task:GAR-61` (w 9); `app:Cosmos ledger`↔`host:Mac Studio` (w 39); `app:Master Task List`↔`agent:Muse AI` (w 12); `app:Master Task List`↔`task:GAR-61` (w 58); `app:Master Task List`↔`host:Mac Studio` (w 47); `agent:Muse AI`↔`task:GAR-61` (w 6); `agent:Muse AI`↔`host:Mac Studio` (w 12); `task:GAR-61`↔`host:Mac Studio` (w 6)
- **Next once approved:** Re-run `node cosmos-chain.js propose` at head, seal, verify hash chain, record seqs.

### 9. [P-3] Chaucer CERG-R retrieval from Mac Mini
- **When:** 7:25-7:32 PM ET; still 0% at 8:00 PM ET
- **Edgar's words:** "Chaucer is complete" is the 80% priority; Chaucer target 5+ GB.
- **Our words / facts:** CERG-R on Mini = 20.6 GiB (8,577 files; 19.2 GiB is THIRD PARTY SOUCRE CANON; ~1.4 GiB core). Studio->Mini SSH failed on .119/.77/Tailscale. Tailscale stopped on Mini.
- **What is waiting:** Chaucer stays at 70% and ~1.2-1.3 GB.
- **Q17.** Approve starting Tailscale on the Mini (changes its network state, no files change)?
- **Q18.** Pull core ~1.4 GiB first (exclude third-party canon) or the full 20.6 GiB?
- **Q19.** Older gate: do you also approve adding the Mini public SSH key to the Studio authorized keys (asked ~9:05 AM ET, never answered in the records)?
- **Depends on (older/linked):** SSH-KEY, MINI-FLOOR, GAR-62
- **Graphify links:** `app:CERG-R`↔`app:Chaucer` (w 8); `app:CERG-R`↔`host:Mac Mini` (w 252); `app:CERG-R`↔`host:Mac Studio` (w 27); `app:CERG-R`↔`task:GAR-59` (w 3); `app:Chaucer`↔`host:Mac Mini` (w 8); `app:Chaucer`↔`host:Mac Studio` (w 10); `app:Chaucer`↔`task:GAR-62` (w 2); `app:Chaucer`↔`task:GAR-59` (w 6); `host:Mac Mini`↔`host:Mac Studio` (w 270); `host:Mac Mini`↔`task:GAR-59` (w 3); `host:Mac Studio`↔`task:GAR-62` (w 2); `host:Mac Studio`↔`task:GAR-59` (w 2)
- **Next once approved:** rsync --ignore-existing Mini->Studio; verify counts; Chaucer size re-check vs 5 GB.

### 10. [P-2] Chaucer P-2: truncated 500 MB Downloads zip
- **When:** 7:32 PM ET
- **Edgar's words:** "zero deletions"
- **Our words / facts:** `chaucer-complete-2026-12-01.zip` = exactly 500,000,000 B, no central directory, identical to `chaucer-front-00`. Proposal: move both to Trash (recoverable) OR keep and build a new full zip.
- **What is waiting:** Downloads clutter only.
- **Q20.** Move to Trash, or keep both and build a fresh `chaucer-complete-2026-12-02.zip` from ~/Desktop/Chaucer (additive)?
- **Depends on (older/linked):** P-3
- **Graphify links:** `app:Chaucer`↔`host:Mac Studio` (w 10)
- **Next once approved:** Run chosen command; log in WRITE-FORWARD-PROPOSALS addendum.

### 11. [P-1] Chaucer P-1: incomplete gallery split zips
- **When:** 7:32 PM ET
- **Edgar's words:** "zero deletions"
- **Our words / facts:** Old splits have no final segment; replacement `gallery-complete-2026-12-02.zip` (457,301,728 B, 1,341 files, CRC ok) exists.
- **What is waiting:** Nothing functional; cleanup only.
- **Q21.** Approve moving the 5 dead split files to ~/.Trash/gar62-gallery-splits (recoverable)?
- **Graphify links:** `app:Gallery`↔`app:Chaucer` (w 3); `app:Gallery`↔`host:Mac Studio` (w 86); `app:Chaucer`↔`host:Mac Studio` (w 10)
- **Next once approved:** mv to Trash; verify rebuilt zip still CRC ok.

### 12. [MUSE] Muse box access verification - closed
- **When:** 7:22 PM ET
- **Edgar's words:** Edgar reported it done on the live call (7:22 PM ET).
- **Our words / facts:** Task 5 done; closure only exists as P-4 proposal.
- **What is waiting:** Chain record only.
- **Q22.** Confirm Muse is truly closed (no further login/verification) so P-4 can record it as done?
- **Graphify links:** `agent:Muse AI`↔`host:Mac Mini` (w 20)
- **Next once approved:** Feeds P-4.

### 13. [MINI-FLOOR] Mac Mini disk floor recovery (GAR-37/38/39/49)
- **When:** 7:21 PM ET; 896 MiB at 7:59 PM ET
- **Edgar's words:** "5 GB floor" (standing SOP)
- **Our words / facts:** Mini 896 MiB free of 460 GiB. Candidates: .agng/aen-production-unpark 4.2 GB (GAR-49), 07 Gallery 44 GB to Drive (GAR-37), 04 Workbench 36.17 GiB to Studio (GAR-38), ag-ng-2 quarantine (GAR-39), tmp_pack_* 6.71 GB. Zero deletions until verified + approved.
- **What is waiting:** Mini git writes, Mini Ollama, any CERG-R staging, Codex CLI work on Mini.
- **Q23.** Which first: GAR-49 aen-production-unpark (4.2 GB) or tmp_pack_* (6.71 GB)?
- **Q24.** Approve deleting Mini originals only after the Studio/Drive copy is verified?
- **Q25.** Approve the Mini->Studio SSH key (same gate as P-3) so GAR-38 can stream?
- **Depends on (older/linked):** SSH-KEY, DRIVE-70
- **Graphify links:** `host:Mac Mini`↔`task:GAR-37` (w 30); `host:Mac Mini`↔`task:GAR-38` (w 22); `host:Mac Mini`↔`task:GAR-39` (w 21); `host:Mac Mini`↔`task:GAR-49` (w 22); `host:Mac Mini`↔`app:Google Drive` (w 95); `task:GAR-37`↔`task:GAR-38` (w 19); `task:GAR-37`↔`task:GAR-39` (w 19); `task:GAR-37`↔`task:GAR-49` (w 14); `task:GAR-37`↔`app:Google Drive` (w 25); `task:GAR-38`↔`task:GAR-39` (w 21); `task:GAR-38`↔`task:GAR-49` (w 17); `task:GAR-38`↔`app:Google Drive` (w 21); `task:GAR-39`↔`task:GAR-49` (w 16); `task:GAR-39`↔`app:Google Drive` (w 21); `task:GAR-49`↔`app:Google Drive` (w 20)
- **Next once approved:** Stream/verify, then per-item deletion approval.

### 14. [FEMME] La Femme Francaise Episode 1 publishing
- **When:** 4:42-6:51 PM ET
- **Edgar's words:** (persona Vivienne; French woman voice)
- **Our words / facts:** YouTube live and liked. Spotify waiting on 8-digit email code to edgar.delacruz9@icloud.com. Apple Podcasts skipped (skip-2FA rule).
- **What is waiting:** Spotify and Apple Podcasts listing.
- **Q26.** Can you read me the Spotify 8-digit code (or forward the email) so I can finish Spotify?
- **Q27.** Do you want Apple Podcasts done (needs your 2FA), or keep it skipped?
- **Graphify nodes:** `agent:GbotAR0` (no direct edge between them in the graph)
- **Next once approved:** Finish Spotify listing; receipt per platform.

### 15. [WEEKLY-AI] Weekly AI Updates podcast verification (GAR-45)
- **When:** earlier Dec 2
- **Our words / facts:** Apple 6841965866, Spotify 2WcO2iGvIJS27vUGMrDZpq, YouTube Ep 1. Awaiting your review of receipts.
- **What is waiting:** Close-out.
- **Q28.** Are the three receipts correct so I can mark GAR-45 done?
- **Graphify links:** `task:GAR-45`↔`app:Latest in AI` (w 6)
- **Next once approved:** Mark done.

### 16. [COLLAGE-1001] AGNG 1,001 collage video batch
- **When:** standing
- **Edgar's words:** "1,001 ... 6:10 AM ET start, 10-minute cadence, no daily caps"
- **Our words / facts:** Queued, not started per records. Postmodern Basquiat/Bacon/Warhol feel, no copyrighted work.
- **What is waiting:** Production and posting.
- **Q29.** Start tomorrow 6:10 AM ET (Dec 3) at a 10-minute cadence to midnight ET?
- **Q30.** Which host renders (Studio recommended; Mini is under floor)?
- **Q31.** Do these auto-post, or wait for your approval per batch?
- **Depends on (older/linked):** PILOT, POST-DANIEL, MINI-FLOOR
- **Graphify links:** `agent:GbotAR0`↔`effect:social_post` (w 371); `agent:GbotAR0`↔`host:Mac Studio` (w 162); `effect:social_post`↔`host:Mac Studio` (w 85)
- **Next once approved:** Render first 6 on Studio; show you; then cadence.

### 17. [PILOT] Separate video-generation pilot test (not a collage retry)
- **When:** standing
- **Edgar's words:** "the separate video-generation pilot test (not a collage retry)"
- **Our words / facts:** Blocked pending specific pilot inputs and permissions from you.
- **What is waiting:** Pilot.
- **Q32.** What is the pilot: subject, length, voice, and which tool?
- **Q33.** What permission is needed (account, spend)?
- **Graphify nodes:** `agent:GbotAR0` (no direct edge between them in the graph)
- **Next once approved:** Run one pilot; report.

### 18. [POST-DANIEL] AGNG video-only posting with Daniel voice
- **When:** standing
- **Edgar's words:** "AGNG video-only posting with Daniel voice"
- **Our words / facts:** AGNG posts publish only as videos. Reposting earlier text posts as videos + 1,000 new video posts. Queued.
- **What is waiting:** Posting.
- **Q34.** Approve posting without per-post review, or review first 10?
- **Q35.** Which platforms, in order (8-platform sequential SOP)?
- **Depends on (older/linked):** COLLAGE-1001
- **Graphify links:** `effect:social_post`↔`app:X (Twitter)` (w 800)
- **Next once approved:** First batch + receipts.

### 19. [SPARK] Spark capsule paced posting (Daniel voice)
- **When:** standing
- **Edgar's words:** "Spark capsule paced posting"
- **Our words / facts:** Queued, no execution evidence.
- **What is waiting:** Posting.
- **Q36.** What pace (posts per hour/day) and which platforms?
- **Depends on (older/linked):** POST-DANIEL
- **Graphify nodes:** `effect:social_post` (no direct edge between them in the graph)
- **Next once approved:** Schedule.

### 20. [ENGAGE] AGNG engagement posts to X/Facebook/Instagram via Codex CLI on Mini
- **When:** standing
- **Edgar's words:** "via Codex CLI"
- **Our words / facts:** No-review posts via Codex CLI on the Mac Mini. Mini floor affects this.
- **What is waiting:** Engagement.
- **Q37.** Run on Mini despite 896 MiB free, or move the Codex CLI job to Studio?
- **Q38.** Confirm no-review mode for X, Facebook and Instagram?
- **Depends on (older/linked):** MINI-FLOOR
- **Graphify links:** `host:Mac Mini`↔`app:X (Twitter)` (w 513); `host:Mac Mini`↔`effect:social_post` (w 422); `app:X (Twitter)`↔`effect:social_post` (w 800)
- **Next once approved:** Start on chosen host.

### 21. [ART-SHOP] Art shop edgardelacruz.com (Shopify) + crypto payments (GAR-50)
- **When:** standing
- **Edgar's words:** "apple/yeezy style, $50 pastels"
- **Our words / facts:** Shop pages for review (GAR-50). Crypto option alongside card: queued; payment setup needs your approval.
- **What is waiting:** Store launch and payments.
- **Q39.** Approve the current page updates on edgardelacruz.com?
- **Q40.** Which crypto processor (e.g. Coinbase Commerce, Shopify-supported) and which coins?
- **Q41.** Giclee prints on or off?
- **Graphify links:** `agent:GbotAR0`↔`task:GAR-50` (w 21)
- **Next once approved:** Connect payment provider after approval.

### 22. [OPEN-SOURCE] Open-source GitHub release for peer review (task 29 + 48)
- **When:** standing
- **Edgar's words:** "open-source GitHub release"
- **Our words / facts:** Needs a separate public repo; secret scan clean; AGNG2 (32 tokens / 62 keys, counts only) stays out per SOP-GitArchitecture. Olympus scan counted 12 github_token + 10 private_key_block pattern hits on the box (counts only).
- **What is waiting:** Public release.
- **Q42.** Which code goes public (GbotAR0 apps, Olympus, AGNG)?
- **Q43.** Which license (MIT / Apache-2.0 / AGPL)?
- **Q44.** Approve creating the public repo once the scan is clean?
- **Depends on (older/linked):** PAGES, PAT
- **Graphify links:** `app:GitHub`↔`agent:AGNG2 Maintainer` (w 382); `app:GitHub`↔`sop:SOP-GitArchitecture` (w 80); `agent:AGNG2 Maintainer`↔`sop:SOP-GitArchitecture` (w 89)
- **Next once approved:** Clean export, scan, create repo.

### 23. [PAT] GbotAR0-only GitHub PATs and Studio git sync (GAR-48)
- **When:** earlier Dec 2
- **Our words / facts:** Min-scope PATs (Contents rw, Metadata r), git-ignored mode 600. Studio has an unreviewed local commit that must not be pushed by accident.
- **What is waiting:** Studio direct pushes.
- **Q45.** Review or discard the unreviewed Studio local commit?
- **Q46.** Approve issuing the min-scope GbotAR0 PAT on Studio?
- **Graphify links:** `task:GAR-48`↔`app:GitHub` (w 21); `task:GAR-48`↔`host:Mac Studio` (w 18); `app:GitHub`↔`host:Mac Studio` (w 110)
- **Next once approved:** Studio pushes direct.

### 24. [SSH-KEY] Mini->Studio SSH key authorization (oldest open gate)
- **When:** ~9:05 AM ET (archive turn 21)
- **Edgar's words:** "Do not start until Edgar approves the Mini-to-Studio SSH key authorization currently blocking Jobs A, B, and C."
- **Our words / facts:** "Do you approve adding the Mac Mini's public SSH key to the Mac Studio's authorized keys...?" No approval found in the records.
- **What is waiting:** GAR-37/38/39 streaming, Lane D sweep, and indirectly P-3.
- **Q47.** Approve adding the Mini public key to the Studio authorized_keys?
- **Graphify links:** `host:Mac Mini`↔`host:Mac Studio` (w 270); `host:Mac Mini`↔`task:GAR-38` (w 22); `host:Mac Studio`↔`task:GAR-38` (w 19)
- **Next once approved:** Unblocks P-3 and MINI-FLOOR.

### 25. [DRIVE-70] 70 GB Google Drive budget + Gallery upload (GAR-37) + Fotos-Fam
- **When:** ~9:00 AM ET
- **Edgar's words:** "70 GB Google Drive budget"
- **Our words / facts:** Gallery 44 GB for review; 26 GB headroom; Fotos-Fam audit 0.835 GiB.
- **What is waiting:** Mini space.
- **Q48.** Approve the 44 GB Gallery upload result so Mini deletion can be proposed?
- **Depends on (older/linked):** SSH-KEY
- **Graphify links:** `app:Google Drive`↔`task:GAR-37` (w 25); `app:Google Drive`↔`app:Fotos - Fam` (w 8); `task:GAR-37`↔`app:Fotos - Fam` (w 12)
- **Next once approved:** Verify Drive; propose Mini cleanup.

### 26. [LANE-D] Four-host cleanup sweep Lane D (GAR-44) - HOLD
- **When:** ~9:00 AM ET
- **Edgar's words:** "keep only the skeleton"
- **Our words / facts:** Audit done; held.
- **What is waiting:** Cleanup.
- **Q49.** Release the Lane D hold for Studio, Air and box (Mini later)?
- **Depends on (older/linked):** SSH-KEY, DRIVE-70
- **Graphify links:** `task:GAR-44`↔`host:MacBook Air` (w 14)
- **Next once approved:** Skeleton-only moves to Drive.

### 27. [AGNG2-UPG] ag-ng-2 upgrade / mirror (task 24)
- **When:** standing
- **Our words / facts:** Strictly separate from GbotAR0; needs its own approval.
- **What is waiting:** AGNG2 work.
- **Q50.** Approve starting ag-ng-2 upgrade work in its own repo?
- **Depends on (older/linked):** OPEN-SOURCE
- **Graphify nodes:** `agent:AGNG2 Maintainer` (no direct edge between them in the graph)
- **Next once approved:** Separate lane.

### 28. [TRANSCRIPT-HARDEN] Live transcript feed hardening (task 7, GAR-58)
- **When:** 7:16 PM ET+
- **Our words / facts:** Queued: keep :8788 alive across restarts, auto-ingest saved calls, auth on non-loopback. Note: the 4 call transcripts for this file were NOT on disk (only call-3cf2d267 from Dec 1).
- **What is waiting:** Exact call transcripts.
- **Q51.** Approve auto-saving every voice call transcript into GbotAR0 at call end?
- **Graphify links:** `app:Voice Live Transcript`↔`task:GAR-58` (w 5)
- **Next once approved:** Ingest hook.

### 29. [SOCIAL-QUEUES] Social and content queues (tasks 28, 30-47)
- **When:** standing
- **Our words / facts:** 19 queued items (personal site/blog, Bluesky 2,000, Threads 1,000, Truth Social 5,000, IG->YouTube 50 reels, voice memos, 9 videos, AGNG-Rhizome 100, iCloud lists, AGNG Posting app, GbotL1 CLI, Air catch-up). No execution evidence.
- **What is waiting:** All outward posting.
- **Q52.** Rank these 19 for after Chaucer (P2 tier gets 15% once the 80/20 ends)?
- **Depends on (older/linked):** ALLOC
- **Graphify links:** `effect:social_post`↔`agent:GbotL1` (w 5)
- **Next once approved:** Re-tier in Master Task List.

### 30. [ALLOC] 80/20 Chaucer-first allocation, then priority tiers
- **When:** 7:28 PM ET (t3785u)
- **Edgar's words:** "dedicate agents to them proportionately in the 80/20 rule ... until Chaucer is complete, and then ... allocate it in terms of priority and just be reasonable about it"
- **Our words / facts:** 80% GAR-62 Chaucer / 8% GAR-61 / 8% GAR-63 / 4% routine; after Chaucer: P0 50 / P1 30 / P2 15 / P3 5. Real cap 4-6 workstreams.
- **What is waiting:** Chaucer is blocked by P-3, so 80% of weight is waiting on you.
- **Q53.** While P-3 waits, may the idle 80% move temporarily to the next P0 lane (Mini floor recovery)?
- **Depends on (older/linked):** P-3
- **Graphify links:** `app:Chaucer`↔`task:GAR-62` (w 2); `app:Chaucer`↔`sop:SOP-WorkStealing` (w 2)
- **Next once approved:** Rebalance allocation file (new dated version).

### 31. [GOV] Standing SOPs / modus operandi / per-prompt governance (task 52)
- **When:** ongoing
- **Edgar's words:** "update the app in terms of all pending master task lists"
- **Our words / facts:** 11 MO rules; 10 SOPs + SOP-Olympus; write-forward; newest dated entry wins; zero fabrication.
- **What is waiting:** Nothing blocked.
- **Q54.** Any rule above you want changed or retired?
- **Graphify links:** `sop:SOP-Parallelism`↔`sop:SOP-Sequentialism` (w 133); `sop:SOP-Parallelism`↔`sop:SOP-GitArchitecture` (w 80); `sop:SOP-Parallelism`↔`sop:SOP-Four-Host-Maximization` (w 74); `sop:SOP-Sequentialism`↔`sop:SOP-GitArchitecture` (w 79); `sop:SOP-Sequentialism`↔`sop:SOP-Four-Host-Maximization` (w 73); `sop:SOP-GitArchitecture`↔`sop:SOP-Four-Host-Maximization` (w 64)
- **Next once approved:** Append changes as dated addenda.

## Front end and back end of GbotAR0 (every host)
- Front end: Studio dashboard :8790 (live, Tailscale STUDIO_TAILSCALE_IP for both iPhones and Air), box :8792 (live), GitHub `docs/` UI staged, Pages off (Q-PAGES).
- Back end: `00-Olympus/backend/server.js` (SSE), `apps/master-task-list` (52 tasks), Cosmos proposals, playable Qwen runner. Mini and Air hold mirrors only; iPhones are clients only.

## Honest gaps
- The four call transcripts were not available on disk or through transcript search; see LAST-4-CALLS-TRANSCRIPT for what was reconstructed and from where.
- iPhone 12 Pro / 16 Pro: no filesystem or SSH; "saved on the iPhones" means readable from the Studio dashboard or GitHub, not a file on the phone.
- 30b pull percent after 7:54 PM ET not re-measured (process alive at 7:59 PM ET).
