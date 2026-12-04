# GbotAR0 Multi-Bot Playcard (Ollama-Compatible)

- **Hub Repo (PUBLIC):** https://github.com/de0la0cruz/GbotAR0
- **Rhizomic Bot Repos (PUBLIC, separate histories):** `voice-memo-bot`, `gbotq1-queue-manager`, `gbots1-status-monitor`, `agng2-maintainer` (clean pointer; `agng-corpus-architect` stays PRIVATE per `SOP-GitArchitecture`), `gbotar0-status-tracker`, `chaucer-archive`, `email-calendar-ops` (hub mount `apps/email-calendar-ops/`).
- **Default Runtime:** Local Ollama `http://127.0.0.1:11434` (`SOP-OllamaDefault.md`) + Discerner `http://127.0.0.1:8795` + Olympus Hub `http://127.0.0.1:8790`.

---

## Owner Playcard (3 Commands — Highest Leverage)

1. **`PLAY: STATUS`** — Pull one synced board across all bots (`GbotS1` live board + `GbotQ1` top-3 queue + `GbotAR0` 4-host health + Git parity).
2. **`PLAY: RUN NEXT 3`** — Launch the next 3 non-conflicting priority tasks in parallel (`GbotQ1` picks disjoint paths/hosts, `GbotAR0` dispatches, `GbotS1` tracks, Discerner classifies `(a)/(b)/(c)`).
3. **`PLAY: SYNC & VERIFY`** — Run write-forward auto-commit/push, SHA-256 mirror parity check (Studio, box, Mini, Air), and secret-scan gate across all public trees.

---

## 100 Synced Bot Commands (for Bot-to-Bot Leverage)

### 1. GbotAR0 · Agentastic Relay (Hub, Orchestration & Ollama) [01–20]
01. `ar0.status.all` — Snapshot 4-host health (Studio, Mini, Air, box)
02. `ar0.ollama.ping` — Verify `http://127.0.0.1:11434/api/tags` on active host
03. `ar0.ollama.run <prompt>` — Execute local Ollama inference via `GBOTAR0_OLLAMA_MODEL`
04. `ar0.discern <text>` — POST to `127.0.0.1:8795/discern` for `(a)/(b)/(c)` class
05. `ar0.hub.emit <event>` — POST real-time event to Studio `:8790/api/event`
06. `ar0.git.push.allowlist` — Write-forward fast-forward allowlisted paths to `origin/main`
07. `ar0.git.snapshot` — Push full Studio snapshot to `auto-sync/studio-main`
08. `ar0.git.secretscan <repo>` — Run zero-secret/PII scan before any public push
09. `ar0.mirror.verify <app>` — Verify SHA-256 parity across Studio, box, Mini, Air
10. `ar0.mini.diskcheck` — Verify Mac Mini free disk >= 5 GiB floor
11. `ar0.subapp.index` — Refresh `apps/INDEX.md` and `subapps-manifest.json`
12. `ar0.sop.propagate <sop>` — Mirror SOP byte-identically to GbotAR0 & Chaucer on 4 hosts
13. `ar0.task.discern <item>` — Classify & file into `master-task-list/`
14. `ar0.task.top3` — Return top 3 unblocked priority items
15. `ar0.relay.gbotq1 <payload>` — Send queue update to GbotQ1
16. `ar0.relay.gbots1 <payload>` — Send live status event to GbotS1
17. `ar0.relay.vmb <payload>` — Send read-only handoff to Voice Memo Bot
18. `ar0.relay.agng2 <payload>` — Send terminal update to AGNG2 Maintainer
19. `ar0.relay.email <payload>` — Send draft/triage request to EMAIL bot
20. `ar0.halt.all` — Emergency stop across active workstreams (zero deletes)

### 2. GbotQ1 · Queue Manager (Parallelism, Sequentialism & Work-Stealing) [21–36]
21. `q1.queue.list` — List active (cap 4–6) and queued tail (pool up to 45)
22. `q1.queue.next3` — Select next 3 disjoint-path tasks for parallel run
23. `q1.gate.check <taskA> <taskB>` — Verify disjoint paths/hosts (`SOP-Parallelism`)
24. `q1.seq.lock <path>` — Enforce write-forward single-writer lock (`SOP-Sequentialism`)
25. `q1.seq.release <path>` — Release lock only after verification gate passes
26. `q1.steal.propose <src> <dst> <task>` — Propose non-conflicting work steal (main-agent-first; overflow to 4 shared universal sub-agents inside 4–6 cap)
27. `q1.steal.log <entry>` — Log work steal with task, source, and destination
28. `q1.dep.graph` — Print upstream/downstream verification dependencies
29. `q1.cap.audit` — Confirm concurrent active lanes <= 6 and main-agent-first discipline
30. `q1.priority.rank` — Re-score open items by urgency and unblock value
31. `q1.stall.detect` — Flag any lane with no progress past threshold
32. `q1.retry.plan <task>` — Queue clean write-forward retry without force-push
33. `q1.disk.gate <host>` — Mini < 5 GiB blocks heavy staging; < 1 GiB halts even light git writes (use GitHub API fallback)
34. `q1.batch.open <id>` — Open a 3-by-3 execution batch
35. `q1.batch.close <id>` — Close batch after all 3 lanes verify
36. `q1.handoff.ar0` — Hand ready batch to GbotAR0 for dispatch

### 3. GbotS1 · Status Monitor (Read-Only Board & Page Sync) [37–52]
37. `s1.board.render` — Render concise live status board across all lanes
38. `s1.page.sync` — Sync both tracked Library Pages (`Mac Mini & Studio Parallel Jobs` and `Agents & Backlog`)
39. `s1.lane.state <lane>` — Read current gate/state for one lane
40. `s1.host.parity` — Display Studio/box/Mini/Air SHA-256 parity matrix
41. `s1.disk.watch` — Show free disk on Mini, Studio, Air, box
42. `s1.rsync.progress` — Report CERG-R pull bytes, percent, and ETA
43. `s1.hook.health` — Check 5-min auto-commit & Discerner daemon status
44. `s1.repo.visibility` — Report PUBLIC vs held-PRIVATE repo audit table
45. `s1.tailscale.matrix` — Show live Tailscale & iCloud propagation status
46. `s1.blockers.list` — List all user-action gates (e.g., Full Disk Access, 2FA)
47. `s1.completed.count` — Show master task list done/open counts & %
48. `s1.diff.since <ts>` — Summarize verified state changes since timestamp
49. `s1.alert.stall <lane>` — Surface stalled lane to GbotAR0 & GbotQ1
50. `s1.digest.3h` — Emit 3-hour consolidated summary
51. `s1.audit.readonly` — Verify zero writes/deletes performed by observer
52. `s1.snapshot.export` — Export read-only JSON status snapshot for Olympus

### 4. Voice Memo Bot (Video-Only Posting & Catalog Integrity) [53–68]
53. `vmb.catalog.status` — Report total (2,312), posted (156), remaining (2,156), next (#159)
54. `vmb.holds.check` — Verify hold list (`91, 99, 119 [SSN]`, plus unposted gaps `141, 155`) before any render
55. `vmb.exclusions.scan <media>` — Verify zero excluded people/nudity
56. `vmb.post.next` — Post next sequential memo across all clear platforms (YouTube routes via Edgar's Life podcast feed `@Daidalos_Zeus`, no standalone duplicates)
57. `vmb.post.nextN <N>` — Post next N sequential memos with 10-post catch-up
58. `vmb.post.memo <id>` — Post specific memo ID to missing platforms only
59. `vmb.backfill.check` — Check partial memos (`16, 141, 155`) for missing platforms
60. `vmb.ig.studio` — Route `@pure_atheologist` via Mac Studio Chrome
61. `vmb.ig.mini` — Route `@edgar.dela.cruz` via Mac Mini Chrome in parallel
62. `vmb.caption.format <platform>` — Apply platform rules (`et cetera` IG/Truth; threads Threads/Bluesky)
63. `vmb.ratelimit.pause <platform>` — Pause warned platform & archive remaining queue
64. `vmb.ratelimit.ramp <platform>` — Resume at 10/day for 6 days after lift
65. `vmb.batch.cooldown` — Enforce 8-hour break after 200-memo batch
66. `vmb.ledger.append <memo>` — Run live pre-check first, then append verified live URLs to `data/posted-memos.json`
67. `vmb.rundown.emit <memo>` — Report ONLY once live on all 8 (or non-limited) platforms
68. `vmb.repo.sync` — Commit/push `voice-memo-bot` and verify Studio/Mini/box parity

### 5. AGNG2 Maintainer (Write-Forward Ledger & Quarantine) [69–84]
69. `agng2.ingest <input>` — Run `realtime/ingest_event.py` on Studio
70. `agng2.discern.scope` — Select <= 8 target files per input (ask Edgar if >8)
71. `agng2.chain.append <sentence>` — Append single-sentence dated block to `cosmos_chain.jsonl`
72. `agng2.chain.verify` — Verify `chain_cli.py verify` is VALID before & after
73. `agng2.bundle.studio` — Build Studio mirror bundle
74. `agng2.sync.apply <host>` — Run `realtime/sync_service.py apply` on Air/Mini/box
75. `agng2.sync.verify <host>` — Run `--manifest` check until PARITY
76. `agng2.chain.mirrorsync` — Log `mirror_sync` block after parity passes
77. `agng2.holds.verify` — Confirm all HOLDs (`Path-1`, `DDB0799C/GX`, `M-G0`, `S13B-07`, etc.) intact
78. `agng2.quarantine.check` — Confirm `agng-corpus-architect` stays PRIVATE & isolated from GbotAR0
79. `agng2.mini.controlonly` — Keep Mini mirror control-layer-only if disk < 5 GiB
80. `agng2.pointer.check` — Verify public `agng2-maintainer` has zero AGNG2 secrets/history
81. `agng2.latestai.apply` — Apply pinned Latest-in-AI updates terminally on Studio first (never `codex update`, never touch Claude/`AG_NG_GITHUB_TOKEN`, Grok Build 2.0.5 on HOLD, background shell only on Air)
82. `agng2.pending.report` — Report unreachable hosts as pending (never invent GREEN/LIVE)
83. `agng2.card.reload` — Reload `AGENT-INSTRUCTION-CARD.md` & `MODUS-OPERANDI.md`
84. `agng2.handoff.s1` — Report verified parity/chain status to GbotS1

### 6. EMAIL Bot (Triage, Draft-First & Inbox Sync) [85–100]
85. `email.inbox.triage` — Scan Gmail & AgentMail for priority/actionable threads
86. `email.search <query>` — Search threads by sender, subject, or workstream
87. `email.thread.read <id>` — Read full thread & extract commitments/deadlines
88. `email.draft.create <to> <subj>` — Create DraftExternalMessage card (never auto-send)
89. `email.draft.mailbox <id>` — Save draft in Gmail/Outlook Drafts when requested
90. `email.attachments.fetch <id>` — Download attachment to box staging folder
91. `email.receipt.extract` — Extract order/billing/verification receipts for ledger
92. `email.school.check` — Flag school/co-parenting mail without leaking PII to public repos
93. `email.followup.queue` — Hand open email action items to GbotQ1
94. `email.status.digest` — Send unread/priority summary to GbotS1
95. `email.unsub.audit` — List noisy senders for cleanup review
96. `email.contacts.verify <addr>` — Verify recipient address before drafting
97. `email.ics.extract` — Pull calendar invites & dates for scheduling
98. `email.discern.emit` — Send actionable email summary to Discerner `:8795`
99. `email.pii.guard` — Block any private email body/address from public git repos
100. `email.confirm.gate` — Wait for explicit owner Send approval before any outbound mail
