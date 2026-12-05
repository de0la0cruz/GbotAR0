# Reapportionment / Priority Allocation

Updated 2026-12-04 5:36 PM ET. **Real concurrency cap (SOP-Parallelism): 4-6 active workstreams across the four hosts.** 45 agents is an aspirational pool only; 1,000 parallel agents is not possible. No hundreds or thousands of running processes exist or are claimed. Realistic ceiling across all four hosts is about 15-20 lightweight parallel jobs, but only 4-6 active workstreams at once.

## Priority lanes
| Lane | Priority | Tasks | Allocated slots | Gate |
|---|---|---|---:|---|
| (a) Chaucer CERG-R retrieval from Mini | P0 | 1, 2, 3 | 1 | Edgar approval before copy; Mini originals untouched |
| (b) Cosmos blockchain wiring | P0 | 4 | 1 | Proposal-only; HOLD until Edgar approves any chain write |
| (c) Muse access verification | P0 | 5 | 0 | Already done; closure recorded as proposal |
| (d) Live transcript feed hardening | P0 | 6, 7 | 1 | none |
| (e) Mini 5 GB disk cleanup for Ollama/Qwen | P0 | 8, 9 | 1 | No deletion without verified copy + Edgar approval |
| (f) AGNG video pipelines | P0 | 10, 11, 12, 13 | 2 | Pilot blocked on inputs; posting per SOP and approvals |

Total allocated slots: **6** of 4-6.

## Tasks by tier

### P0-a — Top lane (a)
- 1. Chaucer completeness audit (Mac Studio, read-only) (done, slots 0)
- 2. Chaucer CERG-R(ASe)LDLOMLAN source retrieval from Mac Mini (2.25 GB) (awaiting-approval, slots 1)
- 3. Chaucer audit under write-forward constraint (done, slots 0)

### P0-b — Top lane (b)
- 4. Cosmos blockchain double-ledger write (proposal-gated) (awaiting-approval, slots 1)

### P0-c — Top lane (c)
- 5. Muse box access verification (done, slots 0)

### P0-d — Top lane (d)
- 6. Bidirectional live voice-transcript feed (done, slots 0)
- 7. Live transcript feed hardening (queued, slots 1)

### P0-e — Top lane (e)
- 8. Mac Mini disk cleanup to restore 5 GB free-disk floor (blocked, slots 1)
- 9. Ollama / Qwen Code CLI setup across all four hosts (in-progress, slots 0)

### P0-f — Top lane (f)
- 10. AGNG collage video batch (1,001 videos) (queued, slots 1)
- 11. AGNG pilot test video (blocked, slots 1)
- 12. Spark capsule videos (Daniel voice, paced rate) (queued, slots 0)
- 13. AGNG engagement posts (queued, slots 0)

### P1 — Active workstreams and items for review
- 14. La Femme Française Episode 1 publishing (for-review, slots 0)
- 15. Chaucer Ollama/Qwen sync and local MCP bridge (done, slots 0)
- 16. Weekly AI Updates podcast verification (for-review, slots 0)
- 17. GbotAR0-only GitHub PATs and Studio git sync (in-progress, slots 0)
- 18. Mini offload: 07 Gallery (44 GB aphorisms real extras) to Google Drive (for-review, slots 0)
- 19. Mini offload: 04 Workbench (36.17 GiB) to Studio archive (in-progress, slots 0)
- 20. Mini offload: stale ag-ng-2 folder quarantine with audit log (in-progress, slots 0)
- 21. Mini offload: .agng/aen-production-unpark 4.2 GB (in-progress, slots 0)
- 22. 70 GB Google Drive offload budget and Fotos - Fam media audit (in-progress, slots 0)
- 23. GbotAR0 four-host modular sub-apps and GbotS1/GbotQ1 sync (in-progress, slots 0)
- 24. ag-ng-2 upgrade / mirror (queued, slots 0)
- 25. Four-host cleanup sweep (Lane D) execution (held, slots 0)
- 56. Actionable emails 2026-12-04 (queued, slots 0)
- 57. Apply lane 01: biotech priority (2 named roles + one careers site) (in-progress, slots 0)
- 58. Apply lane 02: 28 Tier-A AI-trainer continuations (bio/chem/clinical/data) (in-progress, slots 0)
- 61. Apply lane 05: finish in-progress applications (in-progress, slots 0)
- 62. Apply lane 06: annotation-platform account for healthcare-ops project (in-progress, slots 0)

### P2 — Queued products, sites and social queues
- 26. Art shop crypto payments alongside card checkout (queued, slots 0)
- 27. Shopify art shop on edgardelacruz.com (for-review, slots 0)
- 28. Personal website and Seth Godin-style blog on edgar.cruz.com (queued, slots 0)
- 29. Open-source application on GitHub for peer review and feedback (queued, slots 0)
- 30. Bluesky: 2,000 posts + mutuals rebuild (queued, slots 0)
- 31. Threads: 1,000 posts (queued, slots 0)
- 32. Truth Social: 5,000 posts + 500 follows (queued, slots 0)
- 33. Instagram-to-YouTube: 50 reels (queued, slots 0)
- 34. Poetic voice memos queue (queued, slots 0)
- 35. Michigan marijuana video (queued, slots 0)
- 36. Silence Is My Purity (queued, slots 0)
- 37. Joyful Latin dance video (queued, slots 0)
- 38. Never-arrive spy film (queued, slots 0)
- 39. The Last Second (queued, slots 0)
- 40. Russian apology video (queued, slots 0)
- 41. AI rap video (queued, slots 0)
- 42. Pornotheology-is-dead (queued, slots 0)
- 43. AGNG-Rhizome 100 videos (queued, slots 0)
- 44. Per-platform post lists to iCloud (queued, slots 0)
- 45. AGNG Posting app (queued, slots 0)
- 46. GbotL1 APPLY CLI updates (queued, slots 0)
- 47. MacBook Air catch-up (queued, slots 0)
- 48. Open-source readiness checklist (license, secret scan, AGNG2 separation) (queued, slots 0)
- 59. Apply lane 03: 50 Tier-B AI-trainer continuations (fit-only) (in-progress, slots 0)
- 60. Apply lane 04: scholarships with eligibility gate (in-progress, slots 0)
- 63. Apply lane 07: Indeed non-financial search + apply (up to 100/day) (in-progress, slots 0)
- 65. Apply lane 09: LinkedIn + Indeed live profile checks (report-only) (in-progress, slots 0)
- 67. Apply lane 11: quiz tracker non-quiz items (in-progress, slots 0)
- 68. Apply lane 12: actionable-email follow-ups needing a browser (in-progress, slots 0)
- 69. Apply podcast rule across every show (Apple direct video upload, YouTube/Spotify/Apple sync) (queued, slots 0)
- 71. Create the 'What Is Atheology: 333 Rhizomes' Apple show (French), direct video upload (queued, slots 0)
- 72. Les Plis Vaginaux de la Relativite: keep YouTube, Spotify and Apple in sync (in-progress, slots 0)
- 73. chaucer-podcast-video-posting: replace old RSS setup with Apple direct video upload rule (queued, slots 0)

### P3 — Governance and this app
- 49. Create master-task-list app (GAR-61) (done, slots 0)
- 50. Link master task list as Git tree under GbotAR0 repo (done, slots 0)
- 51. Isolated rooms: ai-activity/ and edgar-messages/ + swear-word counter (done, slots 0)
- 52. Per-prompt governance: update git tree, master task list, SOPs and MO on every prompt (in-progress, slots 0)
- 53. ElevenLabs Chrome narration policy and Capp0 import validation (in-progress, slots 0)
- 54. Move all apps, bots, Git trees, and folders into Edgar's AI Applications (queued, slots 0)
- 55. Adopt Edgar AI Apps website modus operandi v2 (edgardaiappswebsite): group facets, /topology, authoritative registry, heartbeat resume stamp, edgaraiapps.com, Access next (queued, slots 0)
- 64. Apply lane 08: remote acting and voice-acting auditions (free only) (in-progress, slots 0)
- 66. Apply lane 10: grants for AI/biotech individuals (non-loan, no fees) (in-progress, slots 0)
- 70. Audit apps, series and video sets that have video but no podcast; list candidates (for-review, slots 0)

_Part of the [Master Task List](MASTER-TASK-LIST.md)._
