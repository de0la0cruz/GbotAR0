# GbotAR0 Master Task List

Schema 1.1.0 · updated 2026-12-03 9:34 PM ET · write-forward only (no undo, zero deletions) · Git tree: `apps/master-task-list/` in `de0la0cruz/GbotAR0` `main`.

Sections: **1. Numbered Master Task List** (below) · **2. Modus Operandi** → [modus-operandi.md](modus-operandi.md) · **3. SOPs** → [sops.md](sops.md) · **Reapportionment** → [reapportionment.md](reapportionment.md) · Isolated rooms: [ai-activity/](ai-activity/ai-activity-summary.md), [edgar-messages/](edgar-messages/README.md), [swear-word counter](edgar-messages/SWEAR-WORD-COUNTER.md) · Cosmos: [proposals](cosmos-ledger-proposals/proposal-2026-12-02.md) (proposal-only).

## Gleaning window
- **8-hour window:** 2026-12-02 11:14 AM ET - present (generated 7:30 PM ET)
- **Longest bound (winner):** last 1,000 combined (Edgar + GbotAR0) messages in the box store: 2026-09-12 7:10 PM ET to 2026-09-14 7:50 PM ET, about 48.7 h; longer than the last-1,000-actions window (audit.jsonl, 2026-09-13 6:22 PM ET to 2026-09-14 7:50 PM ET, about 25.5 h) and the 8-hour window (about 8.3 h)
- **Messages gleaned (observed):** 1,000 combined in the winning window (173 Edgar + 827 GbotAR0) plus 2 saved Edgar messages in the 8h window; box store snapshot total 9,510 messages (2,192 Edgar)
- **Actions gleaned (observed):** 1,000 audit.jsonl actions in the winning action window (998 shell_command, 2 mcp_tool_call; 553 box, 445 user_machine, 2 other); audit.jsonl total 14,519 events, 0 inside the Dec 2 window; 9 hub commits, 38/25/52/32 GbotAR0 files changed on box/Studio/Mini/Air in 480 min
- **Caveats:** The box chat store and audit log end on 2026-09-14, so the Dec 2 window is covered from git commits, file mtimes, saved transcripts (GbotQ1 dump, standing archive, voice-call file) and in-session records, not from the store. Live-call audio is not on disk until the call ends. Muse box was not scanned by this build; Muse staging files on the Mini were hashed only.

## 1. Numbered Master Task List
55 tasks · 46 flagged parallel · 8 done.

| # | Task | Status | Owner | Dependencies | Parallel | Lane | Slots | Last updated (ET) |
|---:|---|---|---|---|---|---|---:|---|
| 1 | [Chaucer completeness audit (Mac Studio, read-only)](tasks/001-chaucer-completeness-audit-mac-studio-read-only.md) | done | GbotAR0 | — | yes | P0-a | 0 | 2026-12-02 7:30 PM ET |
| 2 | [Chaucer CERG-R(ASe)LDLOMLAN source retrieval from Mac Mini (2.25 GB)](tasks/002-chaucer-cerg-r-ase-ldlomlan-source-retrieval-from-mac-mini-2.md) | awaiting-approval | GbotAR0 | 1 | yes | P0-a | 1 | 2026-12-02 7:30 PM ET |
| 3 | [Chaucer audit under write-forward constraint](tasks/003-chaucer-audit-under-write-forward-constraint.md) | done | GbotAR0 | 1 | yes | P0-a | 0 | 2026-12-02 7:30 PM ET |
| 4 | [Cosmos blockchain double-ledger write (proposal-gated)](tasks/004-cosmos-blockchain-double-ledger-write-proposal-gated.md) | awaiting-approval | GbotAR0 | 49 | yes | P0-b | 1 | 2026-12-02 7:30 PM ET |
| 5 | [Muse box access verification](tasks/005-muse-box-access-verification.md) | done | GbotAR0 | — | yes | P0-c | 0 | 2026-12-02 7:30 PM ET |
| 6 | [Bidirectional live voice-transcript feed](tasks/006-bidirectional-live-voice-transcript-feed.md) | done | GbotAR0 | — | yes | P0-d | 0 | 2026-12-02 7:30 PM ET |
| 7 | [Live transcript feed hardening](tasks/007-live-transcript-feed-hardening.md) | queued | GbotAR0 | 6 | yes | P0-d | 1 | 2026-12-02 7:30 PM ET |
| 8 | [Mac Mini disk cleanup to restore 5 GB free-disk floor](tasks/008-mac-mini-disk-cleanup-to-restore-5-gb-free-disk-floor.md) | blocked | GbotAR0 | — | no | P0-e | 1 | 2026-12-02 7:30 PM ET |
| 9 | [Ollama / Qwen Code CLI setup across all four hosts](tasks/009-ollama-qwen-code-cli-setup-across-all-four-hosts.md) | in-progress | GbotAR0 | 8 | no | P0-e | 0 | 2026-12-02 7:30 PM ET |
| 10 | [AGNG collage video batch (1,001 videos)](tasks/010-agng-collage-video-batch-1-001-videos.md) | queued | GbotAR0 | — | yes | P0-f | 1 | 2026-12-02 7:30 PM ET |
| 11 | [AGNG pilot test video](tasks/011-agng-pilot-test-video.md) | blocked | GbotAR0 | — | yes | P0-f | 1 | 2026-12-02 7:30 PM ET |
| 12 | [Spark capsule videos (Daniel voice, paced rate)](tasks/012-spark-capsule-videos-daniel-voice-paced-rate.md) | queued | GbotAR0 | — | yes | P0-f | 0 | 2026-12-02 7:30 PM ET |
| 13 | [AGNG engagement posts](tasks/013-agng-engagement-posts.md) | queued | GbotAR0 | — | yes | P0-f | 0 | 2026-12-02 7:30 PM ET |
| 14 | [La Femme Française Episode 1 publishing](tasks/014-la-femme-fran-aise-episode-1-publishing.md) | for-review | GbotAR0 | — | yes | P1 | 0 | 2026-12-02 7:30 PM ET |
| 15 | [Chaucer Ollama/Qwen sync and local MCP bridge](tasks/015-chaucer-ollama-qwen-sync-and-local-mcp-bridge.md) | done | GbotAR0 | — | yes | P1 | 0 | 2026-12-02 7:30 PM ET |
| 16 | [Weekly AI Updates podcast verification](tasks/016-weekly-ai-updates-podcast-verification.md) | for-review | GbotAR0 | — | yes | P1 | 0 | 2026-12-02 7:30 PM ET |
| 17 | [GbotAR0-only GitHub PATs and Studio git sync](tasks/017-gbotar0-only-github-pats-and-studio-git-sync.md) | in-progress | GbotAR0 | — | yes | P1 | 0 | 2026-12-02 7:30 PM ET |
| 18 | [Mini offload: 07 Gallery (44 GB aphorisms real extras) to Google Drive](tasks/018-mini-offload-07-gallery-44-gb-aphorisms-real-extras-to-googl.md) | for-review | GbotAR0 | — | yes | P1 | 0 | 2026-12-02 7:30 PM ET |
| 19 | [Mini offload: 04 Workbench (36.17 GiB) to Studio archive](tasks/019-mini-offload-04-workbench-36-17-gib-to-studio-archive.md) | in-progress | GbotAR0 | 8 | no | P1 | 0 | 2026-12-02 7:30 PM ET |
| 20 | [Mini offload: stale ag-ng-2 folder quarantine with audit log](tasks/020-mini-offload-stale-ag-ng-2-folder-quarantine-with-audit-log.md) | in-progress | GbotAR0 | 8 | no | P1 | 0 | 2026-12-02 7:30 PM ET |
| 21 | [Mini offload: .agng/aen-production-unpark 4.2 GB](tasks/021-mini-offload-agng-aen-production-unpark-4-2-gb.md) | in-progress | GbotAR0 | 8 | no | P1 | 0 | 2026-12-02 7:30 PM ET |
| 22 | [70 GB Google Drive offload budget and Fotos - Fam media audit](tasks/022-70-gb-google-drive-offload-budget-and-fotos-fam-media-audit.md) | in-progress | GbotAR0 | 18 | yes | P1 | 0 | 2026-12-02 7:30 PM ET |
| 23 | [GbotAR0 four-host modular sub-apps and GbotS1/GbotQ1 sync](tasks/023-gbotar0-four-host-modular-sub-apps-and-gbots1-gbotq1-sync.md) | in-progress | GbotAR0 | — | yes | P1 | 0 | 2026-12-02 7:30 PM ET |
| 24 | [ag-ng-2 upgrade / mirror](tasks/024-ag-ng-2-upgrade-mirror.md) | queued | GbotAR0 | — | yes | P1 | 0 | 2026-12-02 7:30 PM ET |
| 25 | [Four-host cleanup sweep (Lane D) execution](tasks/025-four-host-cleanup-sweep-lane-d-execution.md) | held | GbotAR0 | 22 | no | P1 | 0 | 2026-12-02 7:30 PM ET |
| 26 | [Art shop crypto payments alongside card checkout](tasks/026-art-shop-crypto-payments-alongside-card-checkout.md) | queued | GbotAR0 | 27 | yes | P2 | 0 | 2026-12-02 7:30 PM ET |
| 27 | [Shopify art shop on edgardelacruz.com](tasks/027-shopify-art-shop-on-edgardelacruz-com.md) | for-review | GbotAR0 | — | yes | P2 | 0 | 2026-12-02 7:30 PM ET |
| 28 | [Personal website and Seth Godin-style blog on edgar.cruz.com](tasks/028-personal-website-and-seth-godin-style-blog-on-edgar-cruz-com.md) | queued | GbotAR0 | — | yes | P2 | 0 | 2026-12-02 7:30 PM ET |
| 29 | [Open-source application on GitHub for peer review and feedback](tasks/029-open-source-application-on-github-for-peer-review-and-feedba.md) | queued | GbotAR0 | 48 | yes | P2 | 0 | 2026-12-02 7:30 PM ET |
| 30 | [Bluesky: 2,000 posts + mutuals rebuild](tasks/030-bluesky-2-000-posts-mutuals-rebuild.md) | queued | GbotAR0 | — | yes | P2 | 0 | 2026-12-02 7:30 PM ET |
| 31 | [Threads: 1,000 posts](tasks/031-threads-1-000-posts.md) | queued | GbotAR0 | — | yes | P2 | 0 | 2026-12-02 7:30 PM ET |
| 32 | [Truth Social: 5,000 posts + 500 follows](tasks/032-truth-social-5-000-posts-500-follows.md) | queued | GbotAR0 | — | yes | P2 | 0 | 2026-12-02 7:30 PM ET |
| 33 | [Instagram-to-YouTube: 50 reels](tasks/033-instagram-to-youtube-50-reels.md) | queued | GbotAR0 | — | yes | P2 | 0 | 2026-12-02 7:30 PM ET |
| 34 | [Poetic voice memos queue](tasks/034-poetic-voice-memos-queue.md) | queued | GbotAR0 | — | yes | P2 | 0 | 2026-12-02 7:30 PM ET |
| 35 | [Michigan marijuana video](tasks/035-michigan-marijuana-video.md) | queued | GbotAR0 | — | yes | P2 | 0 | 2026-12-02 7:30 PM ET |
| 36 | [Silence Is My Purity](tasks/036-silence-is-my-purity.md) | queued | GbotAR0 | — | yes | P2 | 0 | 2026-12-02 7:30 PM ET |
| 37 | [Joyful Latin dance video](tasks/037-joyful-latin-dance-video.md) | queued | GbotAR0 | — | yes | P2 | 0 | 2026-12-02 7:30 PM ET |
| 38 | [Never-arrive spy film](tasks/038-never-arrive-spy-film.md) | queued | GbotAR0 | — | yes | P2 | 0 | 2026-12-02 7:30 PM ET |
| 39 | [The Last Second](tasks/039-the-last-second.md) | queued | GbotAR0 | — | yes | P2 | 0 | 2026-12-02 7:30 PM ET |
| 40 | [Russian apology video](tasks/040-russian-apology-video.md) | queued | GbotAR0 | — | yes | P2 | 0 | 2026-12-02 7:30 PM ET |
| 41 | [AI rap video](tasks/041-ai-rap-video.md) | queued | GbotAR0 | — | yes | P2 | 0 | 2026-12-02 7:30 PM ET |
| 42 | [Pornotheology-is-dead](tasks/042-pornotheology-is-dead.md) | queued | GbotAR0 | — | yes | P2 | 0 | 2026-12-02 7:30 PM ET |
| 43 | [AGNG-Rhizome 100 videos](tasks/043-agng-rhizome-100-videos.md) | queued | GbotAR0 | — | yes | P2 | 0 | 2026-12-02 7:30 PM ET |
| 44 | [Per-platform post lists to iCloud](tasks/044-per-platform-post-lists-to-icloud.md) | queued | GbotAR0 | — | yes | P2 | 0 | 2026-12-02 7:30 PM ET |
| 45 | [AGNG Posting app](tasks/045-agng-posting-app.md) | queued | GbotAR0 | — | yes | P2 | 0 | 2026-12-02 7:30 PM ET |
| 46 | [GbotL1 APPLY CLI updates](tasks/046-gbotl1-apply-cli-updates.md) | queued | GbotL1 | — | yes | P2 | 0 | 2026-12-02 7:30 PM ET |
| 47 | [MacBook Air catch-up](tasks/047-macbook-air-catch-up.md) | queued | GbotAR0 | — | yes | P2 | 0 | 2026-12-02 7:30 PM ET |
| 48 | [Open-source readiness checklist (license, secret scan, AGNG2 separation)](tasks/048-open-source-readiness-checklist-license-secret-scan-agng2-se.md) | queued | GbotAR0 | — | yes | P2 | 0 | 2026-12-02 7:30 PM ET |
| 49 | [Create master-task-list app (GAR-61)](tasks/049-create-master-task-list-app-gar-61.md) | done | GbotAR0 | — | yes | P3 | 0 | 2026-12-02 7:30 PM ET |
| 50 | [Link master task list as Git tree under GbotAR0 repo](tasks/050-link-master-task-list-as-git-tree-under-gbotar0-repo.md) | done | GbotAR0 | 49 | yes | P3 | 0 | 2026-12-02 7:30 PM ET |
| 51 | [Isolated rooms: ai-activity/ and edgar-messages/ + swear-word counter](tasks/051-isolated-rooms-ai-activity-and-edgar-messages-swear-word-cou.md) | done | GbotAR0 | 49 | yes | P3 | 0 | 2026-12-02 7:30 PM ET |
| 52 | [Per-prompt governance: update git tree, master task list, SOPs and MO on every prompt](tasks/052-per-prompt-governance-update-git-tree-master-task-list-sops-.md) | in-progress | GbotAR0 | 50 | no | P3 | 0 | 2026-12-02 7:30 PM ET |
| 53 | [ElevenLabs Chrome narration policy and Capp0 import validation](tasks/053-elevenlabs-chrome-narration-policy-and-capp0-import-validati.md) | in-progress | Capp0 policy sidecar | — | yes | P3 | 0 | 2026-12-04T00:59:21.472Z |
| 54 | [Move all apps, bots, Git trees, and folders into Edgar's AI Applications](tasks/054-move-all-apps-bots-git-trees-and-folders-into-edgar-s-ai-app.md) | queued | GbotAR0 | — | no | P3 | 0 | 2026-12-03 9:11 PM ET |
| 55 | [Adopt Edgar AI Apps website modus operandi v2 (edgardaiappswebsite): group facets, /topology, authoritative registry, heartbeat resume stamp, edgaraiapps.com, Access next](tasks/055-adopt-edgar-ai-apps-website-modus-operandi-v2-edgardaiappswe.md) | queued | GbotAR0 | — | no | P3 | 0 | 2026-12-03 9:34 PM ET |

### Verified notes
- **1. Chaucer completeness audit (Mac Studio, read-only)** — Verdict FAIL. Combined 1.57 GB (1,572.8 MB) / ~0.9 GB unique vs 5+ GB expected. 67 of ~70 apps present in Chaucer/Apps (63 in Chaucer Studio, 60 in CONSOLIDATED-APPS). Blockchain (Cosmos) and REGEX are ledger/design docs only. The 2.25 GB CERG-R(ASe)LDLOMLAN SOURCE (9,307 entries) is missing from Studio and lives on the Mac Mini. Both gallery split zips lack the final gallery.zip segment; the 500,000,000-byte ~/Downloads/chaucer-complete-2026-12-01.zip is truncated (no central directory). Documents and total-archive split zips pass CRC. Swarm of 50/1,000 agents was never needed or spawned.
- **2. Chaucer CERG-R(ASe)LDLOMLAN source retrieval from Mac Mini (2.25 GB)** — Top priority lane (a). Source lives at ~/Desktop/openai-codex-execution-prompt-ag-ng-2/CERG-R(ASe)LDLOMLAN SOURCE on the Mini. Studio has ~800 GB free; the Mini has 911 MiB free, so copy is read-from-Mini, write-to-Studio only, Mini originals untouched. Needs Edgar approval before any copy (AGNG2 tree is separate and quarantined).
- **3. Chaucer audit under write-forward constraint** — Single read-only pass completed with FAIL verdict. Zero files modified, extracted or deleted. Write-forward locked in for follow-ups: agents may only read, analyze and report; any needed write is emitted as a proposal for Edgar approval.
- **4. Cosmos blockchain double-ledger write (proposal-gated)** — Priority lane (b). Proposal-only: cosmos-ledger-proposals/proposal-2026-12-02.json (+ .md, double-ledger-schema.json) holds two-fold action+documentation entries for the Master Task List snapshot and the Muse closure. NOTHING has been written to the live chain (Studio cosmos-ledger.jsonl tip seq 3990 at 7:10 PM ET). HOLD stays until Edgar approves. Chain appends stay with the deterministic append_attestation.py, never a model.
- **5. Muse box access verification** — Priority lane (c). Marked done per Edgar live-call update at 7:22 PM ET (earlier in-progress). Closure is recorded as a proposal-only double-ledger entry. Muse staging files exist on the Mini under GbotAR0/muse/ (FROM_MUSE.txt, state/HOME.json, box-staging/); their SHA-256 digests are in the closure proposal. Login details were reported by the parent agent and were not re-tested by this build.
- **6. Bidirectional live voice-transcript feed** — apps/voice-live-transcript/. Live on box port 8788 (SSE, POST /api/stream/delta), 38/38 smoke tests on box and Studio, synced to 4 hosts, pushed e4dc38f. Limit: Grok Bot native voice screen cannot be patched from here (product feedback only); live-call audio is not on disk until the call ends.
- **7. Live transcript feed hardening** — Priority lane (d). Follow-ups: keep the 8788 service running across box restarts, auto-ingest saved voice-calls/*.json at call end, swear/recap hooks, authentication on non-loopback binds. Not started.
- **8. Mac Mini disk cleanup to restore 5 GB free-disk floor** — Priority lane (e). Mini had 911 MiB free of 460 GiB (95% used) at 7:21 PM ET; floor is 5 GB and git writes halt under 1 GiB. Unblocks qwen2.5-coder:7b (4.7 GB) + qwen CLI + Mini git writes. Candidates: .agng/aen-production-unpark 4.2 GB after zip verification; tmp_pack_* 6.71 GB after approval. Zero deletions until verified copy and Edgar approval.
- **9. Ollama / Qwen Code CLI setup across all four hosts** — Partial. ~/.qwen/settings.json synced to 4 hosts. qwen2.5-coder:7b ready on Air (4.7 GB; also gemma4:12b, qwen3.5:9b). Studio: qwen2.5-coder:7b downloading (27%, ~44 min at last check) alongside qwen3-coder:30b (10%, ~3.5 h). Mini: skipped, 921 MiB free (download would fail and break the 5 GB floor). Box: blocked by network egress to Ollama storage. GbotS1 pushed its own Qwen client 7:22 PM ET (e0283c0, 1d40a29); GAR-57 stood down at GbotS1 request.
- **10. AGNG collage video batch (1,001 videos)** — Priority lane (f). 1,001 videos, no daily caps, 6:10 AM-midnight ET, 10-minute cadence, postmodern Basquiat/Bacon/Warhol feel without any copyrighted work. No execution evidence found in the gleaned window; not started per available records.
- **11. AGNG pilot test video** — Priority lane (f). Blocked pending specific pilot inputs and permissions from Edgar.
- **12. Spark capsule videos (Daniel voice, paced rate)** — Daniel voice at a paced rate. Queued; no execution evidence in the gleaned window.
- **13. AGNG engagement posts** — No-review posts to X, Facebook and Instagram via Codex CLI on the Mac Mini. Mini disk floor (task mini_disk) affects Mini-side work. AGNG posts publish only as videos per social-posting app.
- **14. La Femme Française Episode 1 publishing** — YouTube live and liked. Spotify waiting on an 8-digit email code sent to edgar.delacruz9@icloud.com. Apple Podcasts skipped per skip-2FA rule.
- **15. Chaucer Ollama/Qwen sync and local MCP bridge** — 9/9 files with matching SHA-256 on all four hosts; MCP stdio + HTTP (127.0.0.1) + manifest smoke tests passed. Five tools: chaucer_list_hosts, chaucer_status, chaucer_ollama_chat, chaucer_qwen_generate, chaucer_sync_manifest. End-to-end chat waits on Qwen downloads.
- **16. Weekly AI Updates podcast verification** — Apple 6841965866, Spotify 2WcO2iGvIJS27vUGMrDZpq, YouTube Ep 1. Awaiting Edgar review of per-platform receipts.
- **17. GbotAR0-only GitHub PATs and Studio git sync** — Minimum-scope PATs for GbotAR0 only (Contents read/write, Metadata read), stored git-ignored mode 600, never in tracked paths. Studio has an unreviewed local commit that must not be pushed accidentally; pushes use the GitHub connector with explicit paths. AGNG2 tokens/keys (32/62, counts only) stay quarantined in AGNG2.
- **18. Mini offload: 07 Gallery (44 GB aphorisms real extras) to Google Drive** — Edgar review, then Mini deletion approval only after Drive verification. Counts inside the 70 GB Drive budget (44 GB + 26 GB headroom).
- **19. Mini offload: 04 Workbench (36.17 GiB) to Studio archive** — Stream Mini to Studio with gzip -t / tar -tzf integrity check, then Mini cleanup approval.
- **20. Mini offload: stale ag-ng-2 folder quarantine with audit log** — AGNG2 quarantine of stale ag-ng-2 folders with full audit log; active .git and SOURCE untouched.
- **21. Mini offload: .agng/aen-production-unpark 4.2 GB** — Zip to Studio then Drive, zero delete; Drive upload verification before any cleanup gate.
- **22. 70 GB Google Drive offload budget and Fotos - Fam media audit** — Every landing must fit the 70 GB budget; confirm headroom after each large upload. Fotos - Fam read-only media audit: 0.835 GiB (apps/fotos-fam/MEDIA-AUDIT-2026-12-02.md).
- **23. GbotAR0 four-host modular sub-apps and GbotS1/GbotQ1 sync** — apps/registry.json lists 8 apps (now 9 with master-task-list). SOP-GitArchitecture and 5-SOP byte-identical sync done; GbotS1 and GbotQ1 sub-apps hold transcripts and queue state.
- **24. ag-ng-2 upgrade / mirror** — Kept strictly separate from GbotAR0 (rhizomic manifest link only, no shared history). Upgrade/mirror work needs its own approval.
- **25. Four-host cleanup sweep (Lane D) execution** — Audit done. Keep skeleton only; media/caches/backups to Drive within 70 GB; no deletions until verified.
- **26. Art shop crypto payments alongside card checkout** — Add crypto payment option next to card checkout. Payment/purchase setup needs Edgar approval.
- **27. Shopify art shop on edgardelacruz.com** — Original pastels at $50 plus optional giclee prints; clean apple.com / yeezy.com style. Page updates awaiting Edgar review.
- **28. Personal website and Seth Godin-style blog on edgar.cruz.com** — Public professional info plus AGNG Civilization OS posts drawn from the iCloud Canon.
- **29. Open-source application on GitHub for peer review and feedback** — Publish an open-source app for peer review. Creating a separate public repo needs Edgar approval; no secrets, AGNG2 stays out.
- **30. Bluesky: 2,000 posts + mutuals rebuild** — Queued crossposting target. No execution evidence in the gleaned window; status not independently verified.
- **31. Threads: 1,000 posts** — Queued crossposting target. No execution evidence in the gleaned window; status not independently verified.
- **32. Truth Social: 5,000 posts + 500 follows** — Queued crossposting target. No execution evidence in the gleaned window; status not independently verified.
- **33. Instagram-to-YouTube: 50 reels** — Queued crossposting batch. No execution evidence in the gleaned window; status not independently verified.
- **34. Poetic voice memos queue** — Queued; voice-memo pipeline under social-posting app. No execution evidence in the gleaned window; status not independently verified.
- **35. Michigan marijuana video** — Queued content item. No execution evidence in the gleaned window; status not independently verified.
- **36. Silence Is My Purity** — Queued content item. No execution evidence in the gleaned window; status not independently verified.
- **37. Joyful Latin dance video** — Queued content item. No execution evidence in the gleaned window; status not independently verified.
- **38. Never-arrive spy film** — Queued content item. No execution evidence in the gleaned window; status not independently verified.
- **39. The Last Second** — Queued content item. No execution evidence in the gleaned window; status not independently verified.
- **40. Russian apology video** — Queued content item. No execution evidence in the gleaned window; status not independently verified.
- **41. AI rap video** — Queued content item. No execution evidence in the gleaned window; status not independently verified.
- **42. Pornotheology-is-dead** — Queued content item; pornotheologist sub-app exists. No execution evidence in the gleaned window; status not independently verified.
- **43. AGNG-Rhizome 100 videos** — Queued batch of 100 videos. No execution evidence in the gleaned window; status not independently verified.
- **44. Per-platform post lists to iCloud** — Queued; one list per platform saved to iCloud. No execution evidence in the gleaned window; status not independently verified.
- **45. AGNG Posting app** — Queued; 8-platform sequential posting and rundown SOP applies. No execution evidence in the gleaned window; status not independently verified.
- **46. GbotL1 APPLY CLI updates** — Owner GbotL1 (latest-in-ai). No execution evidence in the gleaned window; status not independently verified.
- **47. MacBook Air catch-up** — Queued; Air is a light mirror (8 GB RAM). No execution evidence in the gleaned window; status not independently verified.
- **48. Open-source readiness checklist (license, secret scan, AGNG2 separation)** — Pre-flight for task "Open-source application": secret-pattern scan clean, no AGNG2 files, license choice by Edgar.
- **49. Create master-task-list app (GAR-61)** — Built Dec 2 7:30 PM ET: per-task versioned files, JSON store, append-task.js, MO, SOPs, reapportionment, ai-activity/, edgar-messages/ with swear-word counter, Cosmos double-ledger proposals.
- **50. Link master task list as Git tree under GbotAR0 repo** — apps/master-task-list/ is a path-scoped tree in de0la0cruz/GbotAR0 main, registered in apps/registry.json. Marked done in the same commit that pushes it; the hub commit SHA is in the GAR-61 report.
- **51. Isolated rooms: ai-activity/ and edgar-messages/ + swear-word counter** — Gleaning bound winner: last 1,000 combined messages (box store, 2026-09-12 7:10 PM ET to 2026-09-14 7:50 PM ET). Headline swear tally: 0 hits across 175 Edgar messages scanned (extended: 1 hit, word 'shit', in 2,192 snapshot messages).
- **52. Per-prompt governance: update git tree, master task list, SOPs and MO on every prompt** — Ongoing. Every prompt or significant action updates the git tree, this list, SOPs and MO; commit by explicit path with a summary; push without force after verification. Use append-task.js --add/--update --commit.
- **53. ElevenLabs Chrome narration policy and Capp0 import validation** — Mini Capp0 policy/config, Chrome specification UI and metadata/hash validation implemented and fixture-tested. Mini hub/Chaucer/four bot trees receive guidance only. Existing approved French Anna + Richie cuts preserved. Creator tier user-reported; quota unknown. Browser generation, safe planned app relaunch, remote host rollout and remaining renderer enforcement belong to integration; no publication, browser action, provider call or service restart by sidecar. [2026-12-04T00:59:21.472Z] Creator plan VERIFIED_UI from owner direct Chrome observation at approximately 2026-12-04T00:55Z; 131000 total / 121721 remaining credits are a refresh-before-each-generation snapshot. Existing-account evidence adopted locally, with no browser use or generation by sidecar. Studio bound SSH timed out; Air LAN host key not known, Tailscale existing authentication rejected; no admitted Mini-to-box shell was identified. Remote byte adoption remains blocked. AGNG2 receives isolated operations SOP/MO supplements; untracked existing SOP/MO, navigation pointer and publishing retained.
- **54. Move all apps, bots, Git trees, and folders into Edgar's AI Applications** — Requested by Edgar 2026-12-03 9:10 PM ET (t3868u). Consolidate everything into ~/Desktop/Edgar's AI Applications (canonical on Studio + box, mirrored to Mini, Air, iCloud). Write-forward, zero deletions; keep the 173 pointer links valid; not started yet.
- **55. Adopt Edgar AI Apps website modus operandi v2 (edgardaiappswebsite): group facets, /topology, authoritative registry, heartbeat resume stamp, edgaraiapps.com, Access next** — Edgar t3882u approved SITE-SCHEMATIC v2 (additive, zero deletions). Built + tested locally 28/28 on box and Studio (edgardaiappswebsite 4be1ad8). SOP: SOP-EdgarAIAppsWebsite-ModusOperandi.md (repo root). Remaining: verify iCloud Cloudflare account 08b8873b6ed5b7cd18453ed2d2abb796, buy edgaraiapps.com there (owner), wrangler login as edgar.delacruz9@icloud.com or API token, uncomment route, ./run.exe --deploy, repoint heartbeats, Cloudflare Access on / and /topology.

## 2. Modus Operandi
- **Write-forward only, no undo.** Move forward; never destroy the path behind. No overwrites of unrelated files; changes append.
- **Zero deletions until verified and approved.** Nothing is deleted until the forward copy is verified and Edgar explicitly approves cleanup. Originals stay until proof lands.
- **Four-host topology and maximization.** Studio (heavy, canonical), Mini (source/live, tight disk), Air (light), Linux box (coordination, canonical for cloud). Use all four; no host idles; one writer per path.
- **Per-prompt governance.** Every prompt or significant action updates the git tree, master task list, SOPs and modus operandi; commit by explicit path; push without force after verification.
- **Rhizomic separation of GbotAR0 and AGNG2.** Separate repos, histories and working dirs; AGNG2 referenced by URL/path only (EXTERNAL-REPOS.md). AGNG2 quarantined secrets (32 tokens / 62 keys, counts only) never touched from GbotAR0.
- **Native MCP first, browser fallback.** Route to a host with a native app/MCP; otherwise Chrome/Safari on the signed-in host; otherwise ask Edgar. Never bypass sign-in or copy session tokens.
- **Zero fabrication.** Never invent GREEN or LIVE. Report only observed counts, hashes and statuses; say what was not verified.
- **Real concurrency cap.** 4-6 active workstreams; 45 is aspirational; 1,000 is not possible. Parallel only on disjoint paths/hosts/read-only work; sequential for shared paths and verification gates.
- **Approval gates for outward actions.** Posting, purchases, payments, public repos, chain writes and deletions need Edgar explicit approval. Proposals are emitted instead.
- **Isolation of rooms.** AI activity (ai-activity/) and Edgar messages (edgar-messages/) are stored separately; no secrets or verbatim private text in the repo.
- **Double-ledger Cosmos recording.** Every action in and out is two linked entries (action + documentation) sharing one actionId; written only after Edgar approval.
- **ElevenLabs Chrome narration v1.** All new video/podcast narration uses natural synthetic ElevenLabs voices through Chrome; French/English as requested, both female and male for duets. Creator tier user-reported pending UI verification; quota unknown. No local/unapproved substitution or API engine. Preserve approved cuts (French Anna + Richie), browser ownership and existing publication evidence. Record production metadata and distinguish specification from generation; local guidance does not prove remote adoption.
- **ElevenLabs Creator evidence update.** Creator is VERIFIED_UI based on owner direct UI observation, not sidecar browser inspection. Approximately 2026-12-04T00:55Z: total 131000, remaining 121721 credits; snapshot requires refresh before each generation. No new terms/signup, generation, credit use, upgrade, API or clone in the reported sign-in. Remote host adoption stays unverified until trusted transport and exact bytes verify.
- **Edgar AI Apps website v2 (rhizomic control room).** Cloudflare Workers Free + Agents SDK; HostStatusAgent x4, AppRegistryAgent main + 5 group facets, JobQueueAgent one-pen; /topology (/rhizome) and /group/{facet} are projections with no new storage; build-registry.py → registry.json authoritative on every deploy and every /api/registry call (AGNG2 name + pointer flag only); heartbeat stamps state/LAST_EDGE.json for resume-after-sleep without double-claiming (launchd Macs, systemd/nohup box); domain locked to edgaraiapps.com, single folder edgardaiappswebsite/; Cloudflare Access on / and /topology after the domain; UI inline in the Worker for v1. Deploy target is the iCloud Cloudflare account 08b8873b6ed5b7cd18453ed2d2abb796.

Full text: [modus-operandi.md](modus-operandi.md)

## 3. SOPs
- **SOP-Parallelism** (SOP-Parallelism.md (repo root)) — When work may run concurrently: disjoint target paths, different hosts, read-only vs write-safe. Real cap 4-6 active workstreams.
- **SOP-Sequentialism** (SOP-Sequentialism.md (repo root)) — When work must run in order: same path written, verification gate between steps, delete-after-upload dependency. Gate every handoff.
- **SOP-WorkStealing** (SOP-WorkStealing.md (repo root)) — Idle agents may steal tail tasks after verifying target-path disjointness; never exceeds the 4-6 cap.
- **SOP-Four-Host-Maximization** (SOP-Four-Host-Maximization.md (repo root)) — Use Studio, Mini, Air and box together as one mirrored GbotAR0 folder; canonical = Studio + box; mirrors read-mostly.
- **SOP-GitArchitecture** (SOP-GitArchitecture.md (repo root)) — GbotAR0 and AGNG2 are separate repos; clean linear history, no force-push; secret scan before every commit; GbotAR0-only minimum-scope PATs; halt git writes if Mini has under 1 GiB free.
- **SOP-NativeMCP-BrowserFallback** (SOP-NativeMCP-BrowserFallback.md (repo root)) — Native MCP/app first, signed-in Chrome/Safari fallback second, ask Edgar third; log the route used in the task receipt.
- **70 GB Google Drive offload budget** (GbotAR0-STANDING-INSTRUCTION-ARCHIVE-2026-12-02.md §0) — All Drive landings fit 70 GB; confirm headroom after each large upload; no source deletion until Drive verification.
- **5 GB Mac Mini free-disk floor** (SOP-GitArchitecture.md + archive §0) — Keep at least 5 GB free on the Mini; halt git writes under 1 GiB; tiny text/JSON only on the Mini until cleaned.
- **8-platform sequential social posting and rundown** (apps/social-posting/README.md) — Post across platforms sequentially with a receipt per platform; AGNG posts publish only as videos; posting needs explicit approval.
- **Voice-call live transcript and recap** (apps/voice-live-transcript/README.md) — Stream user and assistant deltas live; saved call files ingest at call end; recap posted to chat after the call ends.
- **ElevenLabs Chrome narration v1** (SOP-ElevenLabs-Voice-Standard.md (repo root)) — WRITE_FORWARD v1 details in docs/NARRATION_POLICY.v1.md; required voice/model/language/script/audio hash, consent/disclosure and quota metadata; no API, silent fallback or rerender of approved assets.
- **SOP-EdgarAIAppsWebsite-ModusOperandi** (SOP-EdgarAIAppsWebsite-ModusOperandi.md (repo root)) — Website modus operandi v2: DO topology with group facets, projection-only views, authoritative registry bundle, heartbeat resume stamp, one domain (edgaraiapps.com), one folder, Access next, iCloud account deploy target, tests before deploy.

Full text: [sops.md](sops.md)
