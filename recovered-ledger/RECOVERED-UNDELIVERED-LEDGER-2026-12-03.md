# Recovered Undelivered Ledger — 2026-12-03 (GAR-77)

Generated 2026-12-03 08:44 ET (America/Detroit). Write-forward only. Every row is a real item from a verified source with exact path and timestamp; nothing invented. Machine twin: `RECOVERED-UNDELIVERED-LEDGER-2026-12-03.json`.

## Counts

| Category | Count |
|---|---|
| **Total recovered items** | **1076** |
| Prompts from Edgar | 42 (Dec 3: 9 · Dec 2 call-4 asks: 9 · Dec 2 grill quotes: 24) |
| Call transcripts (missing / partial / unanswered) | 8 |
| GbotAR0 messages (router-spool cards, no confirmed delivery) | 1026 (no receipt: 711 · receipt shows not delivered: 315) |

Router spool scanned: 1532 unique cards (Studio `state/router/outbox`), 506 have a delivered/observed receipt and are excluded. Card age: 2026-09-03T20:18:55Z to 2026-11-08T12:43:47Z UTC.

Definitions and caveats: see JSON `definitions`. The 1,026 legacy cards are an **upper bound**: many are Sept 2026 inter-lane cards from before the Sept 15 delivery-honesty repair. They are listed so nothing is lost; recommended disposition is triage (hold-skip), not re-send.

## Prompts (newest first)

| ID | When (ET) | Precision | Speaker | Verbatim / condensed text | Status | Source |
|---|---|---|---|---|---|---|
| U-P-001 | 2026-12-03 ~08:36 ET | approx (parent steering message timestamp 8:36 AM) | Edgar (live call, relayed by parent steering) | ADDITIONAL INSTRUCTION FROM EDGAR ON LIVE CALL: classify every Dec 3 item (a) task / (b) SOP-MO update / (c) reference schema; mark verified completed items done (Voice Memo Bot + Streams A/B/D/E/F, GAR-71, GAR-76, GAR-79, GAR-80, GAR-66, GAR-67, GAR-68); order remaining open items by priority with exact counts (total, done, open, newly recovered). | acted-on: implemented in master-task-list/ (this deliverable) | parent-agent delegation context for GAR-77 (relayed; not on disk; not independently verifiable) |
| U-P-002 | 2026-12-03 ~08:29 ET | approx (delegation timestamp 8:29 AM) | Edgar (live voice call voice:call-305d435e-fa81-40b3-9f0d-1e532bd41afd) | Backtrack and recover every undelivered prompt from Edgar, every message from GbotAR0, and every call transcription not yet delivered; add all to the master task list. Copy the Chaucer app master task list formulation into GbotAR0 on the private Git tree. Configure auto push-and-commit every five minutes. Wire every prompt/message/action on any device to update GbotAR0 or Chaucer in real time. Mirror Chaucer sub-app  | in progress: GAR-77 (ledger + formulation, this deliverable), GAR-78 (hook + wiring), GAR-79 (sub-app plan done), GAR-80 (SOP done) | parent-agent delegation context for GAR-77 (relayed; not on disk; not independently verifiable) |
| U-P-003 | 2026-12-03 before 08:28 ET | bounded (SOP-OllamaDefault commit 426196d at 08:28 cites t3823u) | Edgar (message t3823u, from iPhone 16 Pro Max 4ff9c9a5) | Can you make it a standard operating procedure whether on Ollama, an app on my computer, or Mesh, or any sort of autonomous thing that whenever Gbot ARO or Chaucer are called on, especially by means of this app, or by the Muse app, ... they're prompted that it happens through Ollama? | delivered: GAR-76 SOP-OllamaDefault.md (commit 426196d, 08:28 ET) | parent-agent delegation context for GAR-77 (relayed; not on disk; not independently verifiable); delivered as GbotAR0 SOP-OllamaDefault.md (sha256 7081102471376ae02396c46a948aabbf8198a74811af5c0c7faf1d805cc6b873) |
| U-P-004 | 2026-12-03 before 08:28 ET | unknown (after t3821u, before t3823u) | Edgar (message t3822u, from iPhone 16 Pro Max 4ff9c9a5) | Chaucer | answered in chat (Ollama live on 4 hosts; GbotAR0 + Chaucer wired via launchers, not persistent loops) | parent-agent delegation context for GAR-77 (relayed; not on disk; not independently verifiable) |
| U-P-005 | 2026-12-03 before 08:28 ET | unknown | Edgar (message t3821u; reply to the GAR-71 report) | Is Ollama running Gbot and A and | answered in chat; follow-up decision still open (persistent start / retire extra Studio Ollama.app daemon) | parent-agent delegation context for GAR-77 (relayed; not on disk; not independently verifiable) |
| U-P-006 | 2026-12-03 ~08:07-08:11 ET | unknown (between 08:05 and 08:11 ET status reports) | Edgar (message t3819u, from iPhone 16 Pro Max 4ff9c9a5) | Then let the voice remote chat do it itself, but give it instructions and hand off. | delivered: handoff to Voice Memo Bot (self-bootstrap checklist); Stream C handed to Voice Memo Bot, GAR-72 canceled as handed off | parent-agent delegation context for GAR-77 (relayed; not on disk; not independently verifiable) |
| U-P-007 | 2026-12-03 ~08:05-08:11 ET | unknown | Edgar (message t3818u) | Unless you're able to do all one, the bot lane, stream A and E, stream B, stream C, stream D, and stream F on your own immediately in parallel, compare, and do everything else that you're doing as well. | delivered: Streams A/E, B, D, F completed; C handed off | parent-agent delegation context for GAR-77 (relayed; not on disk; not independently verifiable) |
| U-P-008 | 2026-12-03 ~08:05 ET | unknown (before the 8:05 AM Stream D report) | Edgar (message t3817u, from iPhone 16 Pro Max 4ff9c9a5) | Ok can it do Itself, can it upload its own self from its own contacts from your chat? Can it take from your chat and can you give it a clearer set of instructions as to what to do so that it can do it itself? | delivered: Voice Memo Bot given self-contained bootstrap instructions | parent-agent delegation context for GAR-77 (relayed; not on disk; not independently verifiable) |
| U-P-009 | 2026-12-03 before 08:05 ET | unknown | Edgar (message t3816u, from iPhone 12 Pro Max 7bd3858e) | @Voice Memo Bot here is your context coming from wait for handoff | delivered: Voice Memo Bot created/linked (GAR-74), Streams A-F | parent-agent delegation context for GAR-77 (relayed; not on disk; not independently verifiable) |
| U-P-010 | 2026-12-02 ~19:52-19:58 ET | call window (ask #1 of 11; exact time not recorded) | Edgar (call-2147a478) | girl name from the last eight hours, most recent first (condensed, per LAST-4-CALLS transcript) | answered (Vivienne, then Muse); Mac Notes not checked (permission card) | Studio ~/Desktop/GbotAR0/00-Olympus/grill/LAST-4-CALLS-TRANSCRIPT-2026-12-02.md sha256 bc79eee425deb7cf0dc3f736e60523278dfad6ae055647192b53196b45392165 |
| U-P-011 | 2026-12-02 ~19:52-19:58 ET | call window (ask #2 of 11; exact time not recorded) | Edgar (call-2147a478) | grill: every item from the last eight hours needing authentication/approval/go-ahead/decision, rhizomic + recursive, most recent first, projected forward (condensed, per LAST-4-CALLS transcript) | delivered: GRILL-QUESTIONS-2026-12-02 (31 items, 54 Q); 54 questions still unanswered | Studio ~/Desktop/GbotAR0/00-Olympus/grill/LAST-4-CALLS-TRANSCRIPT-2026-12-02.md sha256 bc79eee425deb7cf0dc3f736e60523278dfad6ae055647192b53196b45392165 |
| U-P-012 | 2026-12-02 ~19:52-19:58 ET | call window (ask #3 of 11; exact time not recorded) | Edgar (call-2147a478) | add more hosts (my computer, iPhone 12 Pro, iPhone 16 Pro); use Graphify; Edgar's exact words + ours; front end and back end of GbotAR0 on every host (condensed, per LAST-4-CALLS transcript) | delivered in part: box :8792 + Studio :8790 backend; iPhones read via Tailscale dashboard (not connected to Grok Bot at 8:00 PM ET) | Studio ~/Desktop/GbotAR0/00-Olympus/grill/LAST-4-CALLS-TRANSCRIPT-2026-12-02.md sha256 bc79eee425deb7cf0dc3f736e60523278dfad6ae055647192b53196b45392165 |
| U-P-013 | 2026-12-02 ~19:52-19:58 ET | call window (ask #4 of 11; exact time not recorded) | Edgar (call-2147a478) | fold regex + device exchanges into the grill (condensed, per LAST-4-CALLS transcript) | delivered: regex findings + device exchange table in grill file | Studio ~/Desktop/GbotAR0/00-Olympus/grill/LAST-4-CALLS-TRANSCRIPT-2026-12-02.md sha256 bc79eee425deb7cf0dc3f736e60523278dfad6ae055647192b53196b45392165 |
| U-P-014 | 2026-12-02 ~19:52-19:58 ET | call window (ask #5 of 11; exact time not recorded) | Edgar (call-2147a478) | save the grill in the Olympus app on every host with SHA-256 parity and push (condensed, per LAST-4-CALLS transcript) | delivered: 00-Olympus/grill/ on 4 hosts + GitHub 00-Olympian (commits f357326, 82fc452) | Studio ~/Desktop/GbotAR0/00-Olympus/grill/LAST-4-CALLS-TRANSCRIPT-2026-12-02.md sha256 bc79eee425deb7cf0dc3f736e60523278dfad6ae055647192b53196b45392165 |
| U-P-015 | 2026-12-02 ~19:52-19:58 ET | call window (ask #6 of 11; exact time not recorded) | Edgar (call-2147a478) | GitHub URL for "Olympian" (condensed, per LAST-4-CALLS transcript) | answered: no Olympian folder existed; closest 00-Olympus (then 00-Olympian created) | Studio ~/Desktop/GbotAR0/00-Olympus/grill/LAST-4-CALLS-TRANSCRIPT-2026-12-02.md sha256 bc79eee425deb7cf0dc3f736e60523278dfad6ae055647192b53196b45392165 |
| U-P-016 | 2026-12-02 ~19:52-19:58 ET | call window (ask #7 of 11; exact time not recorded) | Edgar (call-2147a478) | folder name now: 00-Olympus on all four computers (condensed, per LAST-4-CALLS transcript) | delivered: verbatim 00-Olympus on all four | Studio ~/Desktop/GbotAR0/00-Olympus/grill/LAST-4-CALLS-TRANSCRIPT-2026-12-02.md sha256 bc79eee425deb7cf0dc3f736e60523278dfad6ae055647192b53196b45392165 |
| U-P-017 | 2026-12-02 ~19:52-19:58 ET | call window (ask #8 of 11; exact time not recorded) | Edgar (call-2147a478) | where is the grill? do not restart; locate the in-flight work (condensed, per LAST-4-CALLS transcript) | answered: located, in flight | Studio ~/Desktop/GbotAR0/00-Olympus/grill/LAST-4-CALLS-TRANSCRIPT-2026-12-02.md sha256 bc79eee425deb7cf0dc3f736e60523278dfad6ae055647192b53196b45392165 |
| U-P-018 | 2026-12-02 ~19:52-19:58 ET | call window (ask #9 of 11; exact time not recorded) | Edgar (call-2147a478) | offline deliverables: (1) every promise made on this and prior calls; (2) this call plus the last three, chronological, condensed but complete; save to Studio + box, mirror to Mini + Air, push under Olympian (condensed, per LAST-4-CALLS transcript) | delivered: PROMISES-TASK-LIST (73) + LAST-4-CALLS-TRANSCRIPT; Air/Mini mirror state per grill file | Studio ~/Desktop/GbotAR0/00-Olympus/grill/LAST-4-CALLS-TRANSCRIPT-2026-12-02.md sha256 bc79eee425deb7cf0dc3f736e60523278dfad6ae055647192b53196b45392165 |
| U-P-019 | 2026-12-02 7:57 PM ET, call-2147a478 | as recorded in grill file ("when" field) | Edgar (grill item OLY-1) | "Add the completed grill to the GitHub tree in a repo/folder called Olympian (O-L-Y-M-P-I-A-N), not Olympus." / "Use whatever the folder is actually named on the Mac Studio and on my computer as the source of truth." | open question: Whether the host folders should also get an Olympian name. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item OLY-1 sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |
| U-P-020 | 2026-12-02 8:00 PM ET live check | as recorded in grill file ("when" field) | Edgar (grill item OLY-2) | "saved into the Olympus app ... on every host: ... iPhone 12 Pro, and Edgar's iPhone 16 Pro" | open question: iPhones can only reach the grill through GitHub (private repo, signed-in) or after a server route is added. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item OLY-2 sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |
| U-P-021 | 2026-12-02 ~7:53 PM ET (girl-name lookup) | as recorded in grill file ("when" field) | Edgar (grill item NOTES) | "Edgar asked for a girl name based on the last eight hours of activity" | open question: Apple Notes are unread for every lookup. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item NOTES sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |
| U-P-022 | 2026-12-02 7:48-7:59 PM ET | as recorded in grill file ("when" field) | Edgar (grill item OLLAMA-30B) | "a full playable context + memory dump for standalone Ollama/Qwen failover" | open question: Choice of default model and what happens if the 30b pull stalls. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item OLLAMA-30B sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |
| U-P-023 | 2026-12-02 ~7:45 PM ET (GAR-63 result) | as recorded in grill file ("when" field) | Edgar (grill item PAGES) | "put it on a GitHub website so that I can see it as a UI" | open question: The public UI. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item PAGES sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |
| U-P-024 | 2026-12-02 7:32 PM ET onward | as recorded in grill file ("when" field) | Edgar (grill item ROUTINE-5MIN) | "5-minute post-it routine and front-end retry downloads" (call-2147a478) | open question: End time and retry policy. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item ROUTINE-5MIN sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |
| U-P-025 | 2026-12-02 7:32 PM ET (WRITE-FORWARD-PROPOSALS.md) | as recorded in grill file ("when" field) | Edgar (grill item P-5) | "write-forward" | open question: Apps/ shows 67 not 69. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item P-5 sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |
| U-P-026 | 2026-12-02 7:31 PM ET proposal; HOLD | as recorded in grill file ("when" field) | Edgar (grill item P-4) | "every action is two linked entries sharing one actionId" (7:26 PM ET live call); Muse marked done on Edgar's word 7:22 PM ET. | open question: Live chain write. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item P-4 sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |
| U-P-027 | 2026-12-02 7:25-7:32 PM ET; still 0% at 8:00 PM ET | as recorded in grill file ("when" field) | Edgar (grill item P-3) | "Chaucer is complete" is the 80% priority; Chaucer target 5+ GB. | open question: Chaucer stays at 70% and ~1.2-1.3 GB. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item P-3 sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |
| U-P-028 | 2026-12-02 7:32 PM ET | as recorded in grill file ("when" field) | Edgar (grill item P-2) | "zero deletions" | open question: Downloads clutter only. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item P-2 sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |
| U-P-029 | 2026-12-02 7:32 PM ET | as recorded in grill file ("when" field) | Edgar (grill item P-1) | "zero deletions" | open question: Nothing functional; cleanup only. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item P-1 sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |
| U-P-030 | 2026-12-02 7:21 PM ET; 896 MiB at 7:59 PM ET | as recorded in grill file ("when" field) | Edgar (grill item MINI-FLOOR) | "5 GB floor" (standing SOP) | open question: Mini git writes, Mini Ollama, any CERG-R staging, Codex CLI work on Mini. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item MINI-FLOOR sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |
| U-P-031 | 2026-12-02 standing | as recorded in grill file ("when" field) | Edgar (grill item COLLAGE-1001) | "1,001 ... 6:10 AM ET start, 10-minute cadence, no daily caps" | open question: Production and posting. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item COLLAGE-1001 sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |
| U-P-032 | 2026-12-02 standing | as recorded in grill file ("when" field) | Edgar (grill item PILOT) | "the separate video-generation pilot test (not a collage retry)" | open question: Pilot. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item PILOT sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |
| U-P-033 | 2026-12-02 standing | as recorded in grill file ("when" field) | Edgar (grill item POST-DANIEL) | "AGNG video-only posting with Daniel voice" | open question: Posting. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item POST-DANIEL sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |
| U-P-034 | 2026-12-02 standing | as recorded in grill file ("when" field) | Edgar (grill item SPARK) | "Spark capsule paced posting" | open question: Posting. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item SPARK sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |
| U-P-035 | 2026-12-02 standing | as recorded in grill file ("when" field) | Edgar (grill item ENGAGE) | "via Codex CLI" | open question: Engagement. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item ENGAGE sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |
| U-P-036 | 2026-12-02 standing | as recorded in grill file ("when" field) | Edgar (grill item ART-SHOP) | "apple/yeezy style, $50 pastels" | open question: Store launch and payments. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item ART-SHOP sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |
| U-P-037 | 2026-12-02 standing | as recorded in grill file ("when" field) | Edgar (grill item OPEN-SOURCE) | "open-source GitHub release" | open question: Public release. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item OPEN-SOURCE sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |
| U-P-038 | 2026-12-02 ~9:05 AM ET (archive turn 21) | as recorded in grill file ("when" field) | Edgar (grill item SSH-KEY) | "Do not start until Edgar approves the Mini-to-Studio SSH key authorization currently blocking Jobs A, B, and C." | open question: GAR-37/38/39 streaming, Lane D sweep, and indirectly P-3. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item SSH-KEY sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |
| U-P-039 | 2026-12-02 ~9:00 AM ET | as recorded in grill file ("when" field) | Edgar (grill item DRIVE-70) | "70 GB Google Drive budget" | open question: Mini space. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item DRIVE-70 sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |
| U-P-040 | 2026-12-02 ~9:00 AM ET | as recorded in grill file ("when" field) | Edgar (grill item LANE-D) | "keep only the skeleton" | open question: Cleanup. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item LANE-D sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |
| U-P-041 | 2026-12-02 7:28 PM ET (t3785u) | as recorded in grill file ("when" field) | Edgar (grill item ALLOC) | "dedicate agents to them proportionately in the 80/20 rule ... until Chaucer is complete, and then ... allocate it in terms of priority and just be reasonable about it" | open question: Chaucer is blocked by P-3, so 80% of weight is waiting on you. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item ALLOC sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |
| U-P-042 | 2026-12-02 ongoing | as recorded in grill file ("when" field) | Edgar (grill item GOV) | "update the app in terms of all pending master task lists" | open question: Nothing blocked. | Studio ~/Desktop/GbotAR0/00-Olympus/grill/GRILL-QUESTIONS-2026-12-02.json item GOV sha256 07dfb5cb14e8a48bf63e901a53cdf6096f7d421060d74a167bd3476d04ed2883 |

## Call transcripts

| ID | Call | When (ET) | State | Finding | Source |
|---|---|---|---|---|---|
| U-C-001 | call-305d435e-fa81-40b3-9f0d-1e532bd41afd | 2026-12-03 ~08:29 ET (live) | no-transcript-yet | Transcript not on disk: live call audio is only saved after the call ends. Only the relayed request exists. | parent-agent delegation context for GAR-77 (relayed; not on disk; not independently verifiable) |
| U-C-002 | call-2147a478-4bf7-4844-afc6-94d07c131c37 | 2026-12-02 ~19:52-19:58 ET | condensed-only | Condensed from relayed call notes only (no saved transcript). | Studio 00-Olympus/grill/LAST-4-CALLS-TRANSCRIPT-2026-12-02.md |
| U-C-003 | call-13e36971-ee22-4a17-831c-81134f9314bb | 2026-12-02 19:27 ET | reconstructed-only | Reconstructed from written records; no transcript saved. | Studio 00-Olympus/grill/LAST-4-CALLS-TRANSCRIPT-2026-12-02.md |
| U-C-004 | call-910237ce-2c12-489f-841c-813424049820 | 2026-12-02 19:13 ET | reconstructed-only | Reconstructed from written records; no transcript saved. | Studio 00-Olympus/grill/LAST-4-CALLS-TRANSCRIPT-2026-12-02.md |
| U-C-005 | call-88dd3ad1-e065-4215-84e0-c108e53cd9ca | 2026-12-02 09:16 ET | no-content | No transcript or notes of content found; open SSH-key approval gate raised just before (~9:05 ET) is unanswered. | Studio 00-Olympus/grill/LAST-4-CALLS-TRANSCRIPT-2026-12-02.md |
| U-C-006 | call 7f2b9553-9cdd-43c1-ad72-20dc51ff8aea (REGEX second call) | 2026-11-25 ~09:30-09:31 ET | partial | Partial reconstruction: one relayed request + caller lines (untimed). REGEX did not answer on the call (answered in chat per file note). Not verbatim. | box /workspace/voice-call-transcripts/REGEX_CALL.20261125T0927ET.partial.txt sha256 8cc52820d442c609daf2a65c05db4df901141dfa5e54f56894291249d495edff (identical copy: REGEX_CALLS.20261125.0927-0931ET.partial.txt on box and iCloud root) |
| U-C-007 | call 6866f483-4da0-4ef4-84f2-896e9f0afd29 (REGEX first call) | 2026-11-25 ~09:27-09:29 ET | partial | Partial reconstruction: 2 relayed requests + REGEX replies + 6 caller lines. REGEX promised a timestamped full-call text file after hang-up; no such file is on box/iCloud/Studio search results. | box /workspace/voice-call-transcripts/REGEX_CALL.20261125T0927ET.partial.txt sha256 8cc52820...edff |
| U-C-008 | call-3cf2d267-903a-4dd8-8266-ff577eec646e | 2026-09-29 14:36 ET (18:36 UTC), 49 s | unanswered-nudge | 2 assistant turns saved; 1 nudge (send_task: G0 bind of audit) has answer=null, never answered or closed; Edgar-side speech not captured. | box /home/box/agent-data/agents/3995d7b1-122f-4cc4-bf5c-62affc0f9dfa/voice-calls/call-3cf2d267-903a-4dd8-8266-ff577eec646e.json sha256 9cfa7c93313743a3e2e522928982078f5ada158c4b09c57d13f066793e039383; duplicate view: /workspace/GbotAR0/apps/voice-live-transcript/data/calls/call-3cf2d267-903a-4dd8-8266-ff577eec646e.jsonl sha256 f5ce12821f665e3c5495ccfe17797ecedc98237ff3586a1fc2024225a1b54d63 (deduplicated to one entry) |

## GbotAR0 messages — roll-up

| Lane | Cards |
|---|---|
| C0 | 323 |
| G0 | 269 |
| A0 | 188 |
| C1 | 57 |
| A1 | 54 |
| G1 | 35 |
| A3 | 27 |
| C2 | 27 |
| G4 | 24 |
| unknown | 21 |
| X | 1 |

| Delivery lifecycle | Cards |
|---|---|
| None | 711 |
| SPOOL_ONLY | 260 |
| EFFECT_UNKNOWN | 28 |
| TERMINAL_FAIL | 19 |
| FAIL | 6 |
| DISK_STAGED_NOT_INJECTED | 1 |
| SENT_UNCONFIRMED | 1 |

| Month (UTC, authored) | Cards |
|---|---|
| 2026-09 | 886 |
| 2026-10 | 137 |
| 2026-11 | 2 |
| undated | 1 |

## Reviewed and not counted

- **Delivered/observed router cards:** 506 (receipt present with delivered or observed lifecycle).
- **Mini mirror:** `GbotAR0/state/router/outbox` name-set identical to Studio (sha256 87dec4535e02fea24da62f08f052a8c78f7a5ac19561d6cf95217a49aa88f5a0); Mini receipts has 1,321 files vs Studio 1,320 and 26 receipt files touched Dec 3 08:05 ET (Sept 5 cards, none in this ledger). Mini read-only, nothing written.
- **Mini `inbox-outbox/` (251 files) and `muse/state/` inbox/outbox:** Sept 23 - Oct 11 notes (FROM_GROK_BOT, FROM_CURSOR, FROM_AGENTASTIC_RELAY, FROM_GBOTAR0_FACE.*); `pending/`, `sent/`, `acked/` are empty. No undelivered prompt found.
- **Dec 2 call-2 instructions (7:22 and 7:26 PM ET):** already in apps/master-task-list modus operandi items 10 and 11 (delivered).
- **Frankie voice-call files in iCloud (Nov 28):** saved files exist; separate Frankie workstream; not GbotAR0 undelivered.
- **Chaucer CONTEXT.txt / master-task-list.md Dec 3 entries:** tracked inside Chaucer's own ledger (sha256 of master 2a87e0b8...556f2b); referenced, not duplicated.
- **Box chat store (`store.db`):** ends 2026-09-14; no Dec prompts. No transcript API reaches the main chat from this executor.
- **ListTrackedTasks:** not available to this executor; could not be queried.
- **Excluded as not a task:** call-4 ask 11 ("Thank you. Bye.").

## Dedupe notes

- Router cards with both a raw file and a `.tty.txt` body are one card (id = name without `.tty.txt`).
- call-3cf2d267 appears in two box files (voice-calls JSON + voice-live-transcript JSONL): one entry.
- call-4 ask 9 (Olympian GitHub folder) and grill item OLY-1 quote the same utterance: kept as grill OLY-1 only (ask 9 merged).
- REGEX_CALL.20261125T0927ET.partial.txt and REGEX_CALLS.20261125.0927-0931ET.partial.txt are byte-identical (box and iCloud): one source, two calls.

## Appendix A — every GbotAR0 message card (1026)

| ID | Card | Authored (ET) | Lane | Class | Lifecycle | Outbox sha256 (first file) |
|---|---|---|---|---|---|---|
| U-M-0001 | IR.A0.20260905T001906Z.card | 2026-09-04 20:19:06 ET | A0 | no-receipt | - | e450fbed33be4a82 |
| U-M-0002 | IR.A0.20260905T002447Z.card | 2026-09-04 20:24:47 ET | A0 | no-receipt | - | 81decb442b02ef00 |
| U-M-0003 | IR.A0.20260905T002452Z.card | 2026-09-04 20:24:52 ET | A0 | no-receipt | - | 43fdaeaa19f17647 |
| U-M-0004 | IR.A0.20260905T002457Z.card | 2026-09-04 20:24:57 ET | A0 | no-receipt | - | 2da03077183fda6e |
| U-M-0005 | IR.A0.20260905T002702Z.card | 2026-09-04 20:27:02 ET | A0 | no-receipt | - | 9850f9581b51c300 |
| U-M-0006 | IR.A0.20260905T004719Z.card | 2026-09-04 20:47:19 ET | A0 | no-receipt | - | 38c7f9e0ce01ffd5 |
| U-M-0007 | IR.A0.20260905T004720Z.card | 2026-09-04 20:47:20 ET | A0 | no-receipt | - | e60319fa982ca5c0 |
| U-M-0008 | IR.A0.20260905T004923Z.card | 2026-09-04 20:49:23 ET | A0 | no-receipt | - | 1b4521ed73543fb5 |
| U-M-0009 | IR.A0.20260905T004924Z.card | 2026-09-04 20:49:24 ET | A0 | no-receipt | - | be3681aaac0bbb63 |
| U-M-0010 | IR.A0.20260905T010059Z.card | 2026-09-04 21:00:59 ET | A0 | no-receipt | - | 572e8cc7bde2ed79 |
| U-M-0011 | IR.A0.20260905T010100Z.card | 2026-09-04 21:01:00 ET | A0 | no-receipt | - | ec60a9cf02614d20 |
| U-M-0012 | IR.A0.20260905T013017Z.card | 2026-09-04 21:30:17 ET | A0 | no-receipt | - | d665ba7b99604212 |
| U-M-0013 | IR.A0.20260905T022950Z.card | 2026-09-04 22:29:50 ET | A0 | no-receipt | - | 58b092ac43c219da |
| U-M-0014 | IR.A0.20260905T104548Z.card | 2026-09-05 06:45:48 ET | A0 | no-receipt | - | f6c1bb852003442b |
| U-M-0015 | IR.A0.20260905T104549Z.card | 2026-09-05 06:45:49 ET | A0 | no-receipt | - | c2b086f4caeb2851 |
| U-M-0016 | IR.A0.20260905T132022Z.card | 2026-09-05 09:20:22 ET | A0 | no-receipt | - | a7cfbb3e00db4ab7 |
| U-M-0017 | IR.A0.20260905T135303Z.card | 2026-09-05 09:53:03 ET | A0 | no-receipt | - | f3685bce8a740f7b |
| U-M-0018 | IR.A0.20260905T140235Z.card | 2026-09-05 10:02:35 ET | A0 | no-receipt | - | 09376546bc712ac5 |
| U-M-0019 | IR.A0.20260905T165824Z.card | 2026-09-05 12:58:24 ET | A0 | no-receipt | - | cdd266bc2860851d |
| U-M-0020 | IR.A0.20260905T203620Z.card | 2026-09-05 16:36:20 ET | A0 | no-receipt | - | 549ceae73b80e135 |
| U-M-0021 | IR.A0.20260905T220609Z.card | 2026-09-05 18:06:09 ET | A0 | no-receipt | - | 6e8c073509645d1b |
| U-M-0022 | IR.A0.20260905T220742Z.card | 2026-09-05 18:07:42 ET | A0 | no-receipt | - | e2c55b98256d1849 |
| U-M-0023 | IR.A0.20260905T220743Z.card | 2026-09-05 18:07:43 ET | A0 | no-receipt | - | 3958677832803eff |
| U-M-0024 | IR.A0.20260905T222002Z.card | 2026-09-05 18:20:02 ET | A0 | no-receipt | - | 17fb27202d44a259 |
| U-M-0025 | IR.A0.20260905T225814Z.card | 2026-09-05 18:58:14 ET | A0 | no-receipt | - | b6c5a2e282bc7b70 |
| U-M-0026 | IR.A0.20260905T232918Z.card | 2026-09-05 19:29:18 ET | A0 | no-receipt | - | c7d14faa0c5a2ed9 |
| U-M-0027 | IR.A0.20260906T170724Z.card | 2026-09-06 13:07:24 ET | A0 | no-receipt | - | dfc9c4971448cf40 |
| U-M-0028 | IR.A0.20260906T170912Z.card | 2026-09-06 13:09:12 ET | A0 | no-receipt | - | a746d9b847efcf83 |
| U-M-0029 | IR.A0.20260906T182053Z.card | 2026-09-06 14:20:53 ET | A0 | no-receipt | - | 91aab15ccca52a1d |
| U-M-0030 | IR.A0.20260906T193530Z.card | 2026-09-06 15:35:30 ET | A0 | no-receipt | - | 868363321fb62552 |
| U-M-0031 | IR.A0.20260906T193533Z.card | 2026-09-06 15:35:33 ET | A0 | no-receipt | - | 977f0e308a362057 |
| U-M-0032 | IR.A0.20260906T193610Z.card | 2026-09-06 15:36:10 ET | A0 | no-receipt | - | d9306c2650be0c46 |
| U-M-0033 | IR.A0.20260906T194554Z.card | 2026-09-06 15:45:54 ET | A0 | no-receipt | - | a2886dec0c006d98 |
| U-M-0034 | IR.A0.20260906T214244Z.card | 2026-09-06 17:42:44 ET | A0 | no-receipt | - | 1bfae1a80df845af |
| U-M-0035 | IR.A0.20260906T214251Z.card | 2026-09-06 17:42:51 ET | A0 | no-receipt | - | b7d694067e62524e |
| U-M-0036 | IR.A0.20260906T225727Z.card.write | 2026-09-06 18:57:27 ET | A0 | no-receipt | - | c4ab9f4881f9ad40 |
| U-M-0037 | IR.A0.20260906T234938Z.card | 2026-09-06 19:49:38 ET | A0 | no-receipt | - | 5559036b08e6c7ea |
| U-M-0038 | IR.A0.20260906T234947Z.card | 2026-09-06 19:49:47 ET | A0 | no-receipt | - | 4ed3b27e16c4e2dd |
| U-M-0039 | IR.A0.20260907T210637Z.raw.write | 2026-09-07 17:06:37 ET | A0 | no-receipt | - | 1b3f3f2c7ce66425 |
| U-M-0040 | IR.A0.20260908T194231Z.card | 2026-09-08 15:42:31 ET | A0 | no-receipt | - | 070ea76b39ba8e98 |
| U-M-0041 | IR.A0.20260909T002417Z.raw.write | 2026-09-08 20:24:17 ET | A0 | no-receipt | - | 1304662fe5ce169c |
| U-M-0042 | IR.A0.20260909T155130Z.card | 2026-09-09 11:51:30 ET | A0 | no-receipt | - | 526b11de342231b5 |
| U-M-0043 | IR.A0.20260909T171344Z.card | 2026-09-09 13:13:44 ET | A0 | no-receipt | - | 73c1b78b8748ac31 |
| U-M-0044 | IR.A0.20260909T171824Z.card | 2026-09-09 13:18:24 ET | A0 | no-receipt | - | 8c37e87459d78b5d |
| U-M-0045 | IR.A0.20260909T232932Z.card | 2026-09-09 19:29:32 ET | A0 | no-receipt | - | 01a3979a152a1b08 |
| U-M-0046 | IR.A0.20260909T233445Z.card | 2026-09-09 19:34:45 ET | A0 | no-receipt | - | 944fcb94cc245afb |
| U-M-0047 | IR.A0.20260910T190408Z.raw.write | 2026-09-10 15:04:08 ET | A0 | no-receipt | - | fa0ee419e1908569 |
| U-M-0048 | IR.A0.20260910T204016Z.raw.write | 2026-09-10 16:40:16 ET | A0 | no-receipt | - | 960235ae2df2a54b |
| U-M-0049 | IR.A0.20260911T144911Z.raw.write | 2026-09-11 10:49:11 ET | A0 | no-receipt | - | 50a3e060dceeb2d7 |
| U-M-0050 | IR.A0.20260911T150737Z.raw.write | 2026-09-11 11:07:37 ET | A0 | no-receipt | - | 703768cee2292b16 |
| U-M-0051 | IR.A0.20260911T151311Z.raw.write | 2026-09-11 11:13:11 ET | A0 | no-receipt | - | c9a575ab28f7fef3 |
| U-M-0052 | IR.A0.20260911T151511Z.raw.write | 2026-09-11 11:15:11 ET | A0 | no-receipt | - | 5d3a55ca04ac4c4e |
| U-M-0053 | IR.A0.20260911T151902Z.raw.write | 2026-09-11 11:19:02 ET | A0 | no-receipt | - | b498272f576a9b04 |
| U-M-0054 | IR.A0.20260911T155802Z.raw.write | 2026-09-11 11:58:02 ET | A0 | no-receipt | - | ba02ff71a8bed7e4 |
| U-M-0055 | IR.A0.20260911T181012Z.raw.write | 2026-09-11 14:10:12 ET | A0 | no-receipt | - | 40330daf7be0d48a |
| U-M-0056 | IR.A0.20260911T191554Z.raw.write | 2026-09-11 15:15:54 ET | A0 | no-receipt | - | 9544cd79a6d05de8 |
| U-M-0057 | IR.A0.20260911T200442Z.card | 2026-09-11 16:04:42 ET | A0 | no-receipt | - | f30c0ff120c0fc45 |
| U-M-0058 | IR.A0.20260911T223737Z.raw.write | 2026-09-11 18:37:37 ET | A0 | no-receipt | - | efd96f0bd797e276 |
| U-M-0059 | IR.A0.20260911T231230Z.raw.write | 2026-09-11 19:12:30 ET | A0 | no-receipt | - | 7b0624fe9e01d870 |
| U-M-0060 | IR.A0.20260911T231317Z.raw.write | 2026-09-11 19:13:17 ET | A0 | no-receipt | - | c8f3a058daa966ba |
| U-M-0061 | IR.A0.20260911T231930Z.raw.write | 2026-09-11 19:19:30 ET | A0 | no-receipt | - | 70b756f698c9c954 |
| U-M-0062 | IR.A0.20260911T233623Z.raw.write | 2026-09-11 19:36:23 ET | A0 | no-receipt | - | 155ce47d9d83a7ca |
| U-M-0063 | IR.A0.20260912T145348Z.raw.write | 2026-09-12 10:53:48 ET | A0 | no-receipt | - | dc92afb81b7de6d1 |
| U-M-0064 | IR.A0.20260912T182712Z.raw.write | 2026-09-12 14:27:12 ET | A0 | no-receipt | - | 5db90c2ee960bd2a |
| U-M-0065 | IR.A0.20260912T184955Z.raw.write | 2026-09-12 14:49:55 ET | A0 | no-receipt | - | 835376367a4f3b38 |
| U-M-0066 | IR.A0.20260912T185136Z.raw.write | 2026-09-12 14:51:36 ET | A0 | no-receipt | - | 12dd8c43f1741d95 |
| U-M-0067 | IR.A0.20260913T102420Z.card | 2026-09-13 06:24:20 ET | A0 | receipt-not-delivered | TERMINAL_FAIL | bea1f5ff6969f319 |
| U-M-0068 | IR.A0.20260913T102523Z.card | 2026-09-13 06:25:23 ET | A0 | receipt-not-delivered | TERMINAL_FAIL | a3706a103e38008e |
| U-M-0069 | IR.A0.20260913T102703Z.card | 2026-09-13 06:27:03 ET | A0 | receipt-not-delivered | TERMINAL_FAIL | 28c29a1cf33ab15b |
| U-M-0070 | IR.A0.20260913T105824Z.card | 2026-09-13 06:58:24 ET | A0 | no-receipt | - | e44bb81a29902421 |
| U-M-0071 | IR.A0.20260913T105832Z.card | 2026-09-13 06:58:32 ET | A0 | no-receipt | - | 6a9dcf9a1ad4d79d |
| U-M-0072 | IR.A0.20260913T140957Z.raw | 2026-09-13 10:09:57 ET | A0 | no-receipt | - | f4cbd523624991b5 |
| U-M-0073 | IR.A0.20260913T142248Z.raw | 2026-09-13 10:22:48 ET | A0 | no-receipt | - | 41dd5fc03d2c0937 |
| U-M-0074 | IR.A0.20260913T173951Z.raw | 2026-09-13 13:39:51 ET | A0 | no-receipt | - | 0c10cabb9cd4c44b |
| U-M-0075 | IR.A0.20260913T200747Z.SLACK_FAN.raw | 2026-09-13 16:07:47 ET | A0 | no-receipt | - | fcb230fc5ccb394f |
| U-M-0076 | IR.A0.20260913T200747Z.raw.write | 2026-09-13 16:07:47 ET | A0 | no-receipt | - | 38705ce27473d197 |
| U-M-0077 | IR.A0.20260914T200720Z.A1_DELEGATION_SUCCESSOR.raw.write | 2026-09-14 16:07:20 ET | A0 | no-receipt | - | 984cb1b5f30f7f0e |
| U-M-0078 | IR.A0.20260915T141702Z.card | 2026-09-15 10:17:02 ET | A0 | no-receipt | - | d5751fdf29bb2b81 |
| U-M-0079 | IR.A0.20260915T195013Z.B6_PEER_AUTOMATED_SEQUENCE | 2026-09-15 15:50:13 ET | A0 | receipt-not-delivered | EFFECT_UNKNOWN | 127dcc2c3799c7b3 |
| U-M-0080 | IR.A0.20260915T215345Z.raw | 2026-09-15 17:53:45 ET | A0 | receipt-not-delivered | EFFECT_UNKNOWN | 326f7c92bc06b368 |
| U-M-0081 | IR.A0.20260915T215539Z.raw | 2026-09-15 17:55:39 ET | A0 | receipt-not-delivered | EFFECT_UNKNOWN | 228a96564fd95693 |
| U-M-0082 | IR.A0.20260915T215758Z.raw | 2026-09-15 17:57:58 ET | A0 | receipt-not-delivered | EFFECT_UNKNOWN | da8ba87287e52416 |
| U-M-0083 | IR.A0.20260916T001628Z.raw | 2026-09-15 20:16:28 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 7fb3315d6dcab215 |
| U-M-0084 | IR.A0.20260916T132639Z.raw | 2026-09-16 09:26:39 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 994926b7867018ba |
| U-M-0085 | IR.A0.20260916T133206Z.raw | 2026-09-16 09:32:06 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 2eb1149679c1caef |
| U-M-0086 | IR.A0.20260916T134959Z.raw | 2026-09-16 09:49:59 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 638a2ee3ade83607 |
| U-M-0087 | IR.A0.20260916T153808Z.raw | 2026-09-16 11:38:08 ET | A0 | receipt-not-delivered | SPOOL_ONLY | d012522765663b08 |
| U-M-0088 | IR.A0.20260917T131226Z.raw | 2026-09-17 09:12:26 ET | A0 | receipt-not-delivered | SPOOL_ONLY | f920255484edff85 |
| U-M-0089 | IR.A0.20260917T140845Z.card | 2026-09-17 10:08:45 ET | A0 | receipt-not-delivered | SPOOL_ONLY | a239950be1562a17 |
| U-M-0090 | IR.A0.20260917T150838Z.raw.write | 2026-09-17 11:08:38 ET | A0 | no-receipt | - | 8a15e2d5c4f13fd4 |
| U-M-0091 | IR.A0.20260917T231705Z.PERIMETER_CANARY | 2026-09-17 19:17:05 ET | A0 | receipt-not-delivered | SPOOL_ONLY | f2da737c11538ecf |
| U-M-0092 | IR.A0.20260918T113142Z.card | 2026-09-18 07:31:42 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 729b656e7bc2b203 |
| U-M-0093 | IR.A0.20260918T115633Z.raw | 2026-09-18 07:56:33 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 61d703b8107130d5 |
| U-M-0094 | IR.A0.20260918T120205Z.RASE_SPARK_ATTEMPT1_PARENT_APPROVE_OWNER_YES.raw | 2026-09-18 08:02:05 ET | A0 | no-receipt | - | 0b37560294e3bf49 |
| U-M-0095 | IR.A0.20260918T120416Z.RASE_SPARK_HANDOFF_PATH_CORRECTION.raw | 2026-09-18 08:04:16 ET | A0 | no-receipt | - | d907218613d97e25 |
| U-M-0096 | IR.A0.20260918T121002Z.raw | 2026-09-18 08:10:02 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 716a1e2f42a9f837 |
| U-M-0097 | IR.A0.20260918T121709Z.PERIMETER_EXECUTED_CANARY | 2026-09-18 08:17:09 ET | A0 | receipt-not-delivered | SPOOL_ONLY | a58c36574905f1e4 |
| U-M-0098 | IR.A0.20260920T191300Z.OWNER_EXPORT_APPROVE_YES_t2257u.raw | 2026-09-20 15:13:00 ET | A0 | no-receipt | - | 6fcd423de48e844d |
| U-M-0099 | IR.A0.20260921T115201Z.card | 2026-09-21 07:52:01 ET | A0 | no-receipt | - | 5e6532abd344da0c |
| U-M-0100 | IR.A0.20260921T115257Z.card | 2026-09-21 07:52:57 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 67e18d1065e44cd7 |
| U-M-0101 | IR.A0.20260921T162420Z.card | 2026-09-21 12:24:20 ET | A0 | no-receipt | - | 9dea47cfa071d340 |
| U-M-0102 | IR.A0.20260921T162432Z.card | 2026-09-21 12:24:32 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 867283cd3a81c910 |
| U-M-0103 | IR.A0.20260921T180826Z.T2268U_DDB_LIFT_AWARE.raw | 2026-09-21 14:08:26 ET | A0 | no-receipt | - | 7183b94ab16944e1 |
| U-M-0104 | IR.A0.20260921T181107Z.T2268U_S13B09_WRITE_FORWARD_INDEPENDENT_AUDIT.raw | 2026-09-21 14:11:07 ET | A0 | no-receipt | - | 5f3159b114abc1a0 |
| U-M-0105 | IR.A0.20260921T183232Z.T2268U_J0_PREREQ_T5_SUPPORT.raw | 2026-09-21 14:32:32 ET | A0 | no-receipt | - | 9f109c201abcf3ef |
| U-M-0106 | IR.A0.20260921T183919Z.T2269U_RCA_T5_KEEP_CURRENT_SUPPORT.raw | 2026-09-21 14:39:19 ET | A0 | no-receipt | - | aece42a7e165b5fc |
| U-M-0107 | IR.A0.20260921T184632Z.T2269U_PATH1_P0_SUPPORT.raw | 2026-09-21 14:46:32 ET | A0 | no-receipt | - | 02cc71f42534dd3e |
| U-M-0108 | IR.A0.20260921T184834Z.T2269U_A0_ARM_A_READ_ONLY_AUDIT.raw | 2026-09-21 14:48:34 ET | A0 | no-receipt | - | 3fd0ef7bf51f1ac9 |
| U-M-0109 | IR.A0.20260922T102339Z.card | 2026-09-22 06:23:39 ET | A0 | no-receipt | - | a5e2bf957de15909 |
| U-M-0110 | IR.A0.20260922T102355Z.card | 2026-09-22 06:23:55 ET | A0 | receipt-not-delivered | SPOOL_ONLY | e7b211673ce965b0 |
| U-M-0111 | IR.A0.20260922T131202Z.card | 2026-09-22 09:12:02 ET | A0 | no-receipt | - | 67f40f2915d458b5 |
| U-M-0112 | IR.A0.20260922T131211Z.card | 2026-09-22 09:12:11 ET | A0 | receipt-not-delivered | SPOOL_ONLY | ddfa5effa3112796 |
| U-M-0113 | IR.A0.20260922T183933Z.card | 2026-09-22 14:39:33 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 62de9df574ed541c |
| U-M-0114 | IR.A0.20260922T203720Z.card | 2026-09-22 16:37:20 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 4b422905e915d24f |
| U-M-0115 | IR.A0.20260923T103152Z.card | 2026-09-23 06:31:52 ET | A0 | receipt-not-delivered | SPOOL_ONLY | ecb64180fc254d11 |
| U-M-0116 | IR.A0.20260923T104026Z.raw.write | 2026-09-23 06:40:26 ET | A0 | no-receipt | - | d3f342373803dcce |
| U-M-0117 | IR.A0.20260923T113709Z.card | 2026-09-23 07:37:09 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 82e3e191324f2966 |
| U-M-0118 | IR.A0.20260924T091432Z.card | 2026-09-24 05:14:32 ET | A0 | no-receipt | - | 089ddb3f09c3e6e2 |
| U-M-0119 | IR.A0.20260924T091445Z.card | 2026-09-24 05:14:45 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 93b60011d2d9efee |
| U-M-0120 | IR.A0.20260924T092934Z.raw | 2026-09-24 05:29:34 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 77926ae5aa526dcb |
| U-M-0121 | IR.A0.20260924T093114Z.T2338U_A2_FACE_EVIDENCE_FYI | 2026-09-24 05:31:14 ET | A0 | no-receipt | - | 85dbc3e038edd73c |
| U-M-0122 | IR.A0.20260925T130216Z.raw.write | 2026-09-25 09:02:16 ET | A0 | no-receipt | - | afeee815248e4037 |
| U-M-0123 | IR.A0.20260925T131602Z.raw | 2026-09-25 09:16:02 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 65bca44a7b27c4d9 |
| U-M-0124 | IR.A0.20260925T131800Z.raw | 2026-09-25 09:18:00 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 96d0c0c96ac0420e |
| U-M-0125 | IR.A0.20260925T132021Z.raw | 2026-09-25 09:20:21 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 8cb4343722453e68 |
| U-M-0126 | IR.A0.20260925T140522Z.T2403U_H1_AUDIT.brief.md | 2026-09-25 10:05:22 ET | A0 | no-receipt | - | 31d5aade30af67dc |
| U-M-0127 | IR.A0.20260925T140610Z.raw.write | 2026-09-25 10:06:10 ET | A0 | no-receipt | - | 5002bab0e73da91b |
| U-M-0128 | IR.A0.20260926T235818Z.raw | 2026-09-26 19:58:18 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 34070ec7719f8dba |
| U-M-0129 | IR.A0.20260927T122802Z.raw | 2026-09-27 08:28:02 ET | A0 | receipt-not-delivered | SPOOL_ONLY | c564765be56af015 |
| U-M-0130 | IR.A0.20260927T151003Z.raw | 2026-09-27 11:10:03 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 30204ac2036bb6dd |
| U-M-0131 | IR.A0.20260927T203441Z.raw | 2026-09-27 16:34:41 ET | A0 | receipt-not-delivered | SPOOL_ONLY | ddf1bd13887cd078 |
| U-M-0132 | IR.A0.20260928T121930Z.raw | 2026-09-28 08:19:30 ET | A0 | receipt-not-delivered | SPOOL_ONLY | a149d21c13d2be1f |
| U-M-0133 | IR.A0.20260928T130729Z.card | 2026-09-28 09:07:29 ET | A0 | no-receipt | - | 6b27f1154d7891a5 |
| U-M-0134 | IR.A0.20260928T130730Z.card | 2026-09-28 09:07:30 ET | A0 | no-receipt | - | 2cf320ee863b5141 |
| U-M-0135 | IR.A0.20260928T131017Z.card | 2026-09-28 09:10:17 ET | A0 | no-receipt | - | e7745d8572084719 |
| U-M-0136 | IR.A0.20260928T131018Z.card | 2026-09-28 09:10:18 ET | A0 | no-receipt | - | 6f25b415e80220a6 |
| U-M-0137 | IR.A0.20260928T131024Z.card | 2026-09-28 09:10:24 ET | A0 | no-receipt | - | 90e465bbd02fe590 |
| U-M-0138 | IR.A0.20260928T131025Z.card | 2026-09-28 09:10:25 ET | A0 | no-receipt | - | 355c0982964fbf62 |
| U-M-0139 | IR.A0.20260929T113639Z.raw | 2026-09-29 07:36:39 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 11c13f30cb1e21b8 |
| U-M-0140 | IR.A0.20260929T151451Z.raw | 2026-09-29 11:14:51 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 09f49167a3187999 |
| U-M-0141 | IR.A0.20260930T112818Z.raw | 2026-09-30 07:28:18 ET | A0 | receipt-not-delivered | EFFECT_UNKNOWN | be9ed71d0c0e25ba |
| U-M-0142 | IR.A0.20261001T123401Z.raw | 2026-10-01 08:34:01 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 0bdbc8fb00a40fb6 |
| U-M-0143 | IR.A0.20261001T123421Z.raw.write | 2026-10-01 08:34:21 ET | A0 | no-receipt | - | 7d7f0bb2450f0142 |
| U-M-0144 | IR.A0.20261001T170713Z.raw.write | 2026-10-01 13:07:13 ET | A0 | no-receipt | - | 7effd60f85e4f80e |
| U-M-0145 | IR.A0.20261003T115252Z.raw | 2026-10-03 07:52:52 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 179d4cb285b13f33 |
| U-M-0146 | IR.A0.20261003T121317Z.raw | 2026-10-03 08:13:17 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 7cce0d8399d3405f |
| U-M-0147 | IR.A0.20261003T231502Z.raw | 2026-10-03 19:15:02 ET | A0 | receipt-not-delivered | SPOOL_ONLY | cf6a625e57925c26 |
| U-M-0148 | IR.A0.20261003T232013Z.raw | 2026-10-03 19:20:13 ET | A0 | receipt-not-delivered | SPOOL_ONLY | b7f2c4eff7560d64 |
| U-M-0149 | IR.A0.20261003T234529Z.raw | 2026-10-03 19:45:29 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 95be98689b8e0abd |
| U-M-0150 | IR.A0.20261004T053025Z.raw | 2026-10-04 01:30:25 ET | A0 | receipt-not-delivered | SPOOL_ONLY | cdf1418d438b3e65 |
| U-M-0151 | IR.A0.20261004T084319Z.raw | 2026-10-04 04:43:19 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 9058e918677789b3 |
| U-M-0152 | IR.A0.20261004T093753Z.raw | 2026-10-04 05:37:53 ET | A0 | receipt-not-delivered | SPOOL_ONLY | ccf023838a5e1389 |
| U-M-0153 | IR.A0.20261004T094248Z.raw | 2026-10-04 05:42:48 ET | A0 | receipt-not-delivered | SPOOL_ONLY | a7e8f653151e2a96 |
| U-M-0154 | IR.A0.20261004T095838Z.raw | 2026-10-04 05:58:38 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 0d6b5dbd5d7c79f2 |
| U-M-0155 | IR.A0.20261004T113040Z.raw | 2026-10-04 07:30:40 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 08abbbc455b7ae11 |
| U-M-0156 | IR.A0.20261004T115633Z.raw | 2026-10-04 07:56:33 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 31c92c6de66d6674 |
| U-M-0157 | IR.A0.20261004T115853Z.raw | 2026-10-04 07:58:53 ET | A0 | receipt-not-delivered | SPOOL_ONLY | c6bf0d90518cbb0e |
| U-M-0158 | IR.A0.20261004T162901Z.raw | 2026-10-04 12:29:01 ET | A0 | receipt-not-delivered | SPOOL_ONLY | b03e50b7b555baa6 |
| U-M-0159 | IR.A0.20261004T164804Z.raw | 2026-10-04 12:48:04 ET | A0 | receipt-not-delivered | SPOOL_ONLY | e044421cfb45a2b6 |
| U-M-0160 | IR.A0.20261004T165739Z.raw | 2026-10-04 12:57:39 ET | A0 | receipt-not-delivered | SPOOL_ONLY | c765a2ada6d5b5ee |
| U-M-0161 | IR.A0.20261004T172902Z.raw | 2026-10-04 13:29:02 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 6559a8d8b898d5bf |
| U-M-0162 | IR.A0.20261004T180236Z.raw | 2026-10-04 14:02:36 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 508ff8ad8c1ed273 |
| U-M-0163 | IR.A0.20261004T185122Z.raw | 2026-10-04 14:51:22 ET | A0 | receipt-not-delivered | SPOOL_ONLY | f04017a74487fe0a |
| U-M-0164 | IR.A0.20261004T195131Z.raw.write | 2026-10-04 15:51:31 ET | A0 | no-receipt | - | 0767eb60962416f6 |
| U-M-0165 | IR.A0.20261004T201033Z.raw | 2026-10-04 16:10:33 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 9c7ec8b3525abbef |
| U-M-0166 | IR.A0.20261004T223151Z.raw.write | 2026-10-04 18:31:51 ET | A0 | no-receipt | - | 7fce9ed4e6ea7232 |
| U-M-0167 | IR.A0.20261005T140609Z.raw | 2026-10-05 10:06:09 ET | A0 | receipt-not-delivered | SPOOL_ONLY | c7651fcde3265ae5 |
| U-M-0168 | IR.A0.20261005T142832Z.raw.write | 2026-10-05 10:28:32 ET | A0 | no-receipt | - | 902cdec6d24746ca |
| U-M-0169 | IR.A0.20261005T153414Z.raw.write | 2026-10-05 11:34:14 ET | A0 | no-receipt | - | 7517f5b97f891101 |
| U-M-0170 | IR.A0.20261005T160738Z.raw | 2026-10-05 12:07:38 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 26b54d4c7c1f6c34 |
| U-M-0171 | IR.A0.20261005T165735Z.raw | 2026-10-05 12:57:35 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 6cc80da0fc0b4a15 |
| U-M-0172 | IR.A0.20261005T174317Z.raw.write | 2026-10-05 13:43:17 ET | A0 | no-receipt | - | 44d523f5b59c618f |
| U-M-0173 | IR.A0.20261005T205817Z.raw | 2026-10-05 16:58:17 ET | A0 | no-receipt | - | f1d0a7999e3d700f |
| U-M-0174 | IR.A0.20261005T205818Z.raw.write | 2026-10-05 16:58:18 ET | A0 | no-receipt | - | 6c15014c3a35e7ac |
| U-M-0175 | IR.A0.20261006T121555Z.raw | 2026-10-06 08:15:55 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 45049299854ac044 |
| U-M-0176 | IR.A0.20261006T135844Z.raw | 2026-10-06 09:58:44 ET | A0 | receipt-not-delivered | SPOOL_ONLY | ff89d6a34ed0b25c |
| U-M-0177 | IR.A0.20261006T142423Z.raw | 2026-10-06 10:24:23 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 148ad11c0a756f97 |
| U-M-0178 | IR.A0.20261006T144328Z.raw | 2026-10-06 10:43:28 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 8dd35c36be8ca868 |
| U-M-0179 | IR.A0.20261006T161904Z.raw | 2026-10-06 12:19:04 ET | A0 | receipt-not-delivered | SPOOL_ONLY | bc73eb309f88fc5d |
| U-M-0180 | IR.A0.20261006T163538Z.raw | 2026-10-06 12:35:38 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 23f44036f5d0b5a2 |
| U-M-0181 | IR.A0.20261011T142814Z.SITUATIONSHIP_AUDIT_DESIGNATION | 2026-10-11 10:28:14 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 54c2e44ac3661f10 |
| U-M-0182 | IR.A0.20261011T171706Z.SITUATIONSHIP_SOURCE_RECEIPT | 2026-10-11 13:17:06 ET | A0 | receipt-not-delivered | SPOOL_ONLY | 0be03c4538e86e14 |
| U-M-0183 | IR.A1.20260905T001906Z.card | 2026-09-04 20:19:06 ET | A1 | no-receipt | - | 132446948a97926f |
| U-M-0184 | IR.A1.20260905T002447Z.card | 2026-09-04 20:24:47 ET | A1 | no-receipt | - | d18bfcb596858b0b |
| U-M-0185 | IR.A1.20260905T002452Z.card | 2026-09-04 20:24:52 ET | A1 | no-receipt | - | e1805e0d7ab37df2 |
| U-M-0186 | IR.A1.20260905T002457Z.card | 2026-09-04 20:24:57 ET | A1 | no-receipt | - | a55b091b1a5835e8 |
| U-M-0187 | IR.A1.20260905T002702Z.card | 2026-09-04 20:27:02 ET | A1 | no-receipt | - | ff846e31abcb3384 |
| U-M-0188 | IR.A1.20260905T004719Z.card | 2026-09-04 20:47:19 ET | A1 | no-receipt | - | bc9580b6ff9be6a7 |
| U-M-0189 | IR.A1.20260905T004923Z.card | 2026-09-04 20:49:23 ET | A1 | no-receipt | - | 6b1929d240d6b474 |
| U-M-0190 | IR.A1.20260905T010059Z.card | 2026-09-04 21:00:59 ET | A1 | no-receipt | - | 35894270ecfd8913 |
| U-M-0191 | IR.A1.20260905T104549Z.card | 2026-09-05 06:45:49 ET | A1 | no-receipt | - | ff2e05352e7720b7 |
| U-M-0192 | IR.A1.20260905T132022Z.card | 2026-09-05 09:20:22 ET | A1 | no-receipt | - | bc801da220866a3b |
| U-M-0193 | IR.A1.20260905T140235Z.card | 2026-09-05 10:02:35 ET | A1 | no-receipt | - | b285c29843ff554e |
| U-M-0194 | IR.A1.20260905T165824Z.card | 2026-09-05 12:58:24 ET | A1 | no-receipt | - | 53cb6f25f6f36330 |
| U-M-0195 | IR.A1.20260905T220609Z.card | 2026-09-05 18:06:09 ET | A1 | no-receipt | - | 3197768e2a3b52a1 |
| U-M-0196 | IR.A1.20260905T220742Z.card | 2026-09-05 18:07:42 ET | A1 | no-receipt | - | 5af2b09937d155e8 |
| U-M-0197 | IR.A1.20260905T222002Z.card | 2026-09-05 18:20:02 ET | A1 | no-receipt | - | a8ce665aa4b9573d |
| U-M-0198 | IR.A1.20260905T225814Z.card | 2026-09-05 18:58:14 ET | A1 | no-receipt | - | 24f2e6b447ce9a44 |
| U-M-0199 | IR.A1.20260905T232918Z.card | 2026-09-05 19:29:18 ET | A1 | no-receipt | - | 1a32e767713d10f6 |
| U-M-0200 | IR.A1.20260906T193610Z.card | 2026-09-06 15:36:10 ET | A1 | no-receipt | - | 00a8d6fe9ee2e94f |
| U-M-0201 | IR.A1.20260906T194554Z.card | 2026-09-06 15:45:54 ET | A1 | no-receipt | - | 19ce0416c90609da |
| U-M-0202 | IR.A1.20260906T214244Z.card | 2026-09-06 17:42:44 ET | A1 | no-receipt | - | b9fdc25fc32bd5a7 |
| U-M-0203 | IR.A1.20260906T214251Z.card | 2026-09-06 17:42:51 ET | A1 | no-receipt | - | e98890621f412e2b |
| U-M-0204 | IR.A1.20260907T210638Z.raw.write | 2026-09-07 17:06:38 ET | A1 | no-receipt | - | 4fb5d8ab12abb867 |
| U-M-0205 | IR.A1.20260911T200442Z.card | 2026-09-11 16:04:42 ET | A1 | no-receipt | - | 5745640933af24a6 |
| U-M-0206 | IR.A1.20260913T115941Z.raw | 2026-09-13 07:59:41 ET | A1 | no-receipt | - | fb4e20301f1966f6 |
| U-M-0207 | IR.A1.20260913T131717Z.raw | 2026-09-13 09:17:17 ET | A1 | no-receipt | - | fbf9d3a22bf96343 |
| U-M-0208 | IR.A1.20260913T132646Z.raw | 2026-09-13 09:26:46 ET | A1 | no-receipt | - | 82eed11d0cc0a506 |
| U-M-0209 | IR.A1.20260913T132834Z.raw | 2026-09-13 09:28:34 ET | A1 | no-receipt | - | aaa15ee88693008e |
| U-M-0210 | IR.A1.20260913T133958Z.raw | 2026-09-13 09:39:58 ET | A1 | no-receipt | - | bfde009c25b23e32 |
| U-M-0211 | IR.A1.20260913T134349Z.raw | 2026-09-13 09:43:49 ET | A1 | no-receipt | - | 90c76af4ea1202b1 |
| U-M-0212 | IR.A1.20260913T134804Z.raw | 2026-09-13 09:48:04 ET | A1 | no-receipt | - | 3d35fd7cfe50d54e |
| U-M-0213 | IR.A1.20260913T135215Z.raw | 2026-09-13 09:52:15 ET | A1 | no-receipt | - | e96634a8e2dc0839 |
| U-M-0214 | IR.A1.20260913T140119Z.raw | 2026-09-13 10:01:19 ET | A1 | no-receipt | - | e86bcb55b3fc652d |
| U-M-0215 | IR.A1.20260913T140957Z.raw | 2026-09-13 10:09:57 ET | A1 | no-receipt | - | 4695ac035e2a71b4 |
| U-M-0216 | IR.A1.20260913T142248Z.raw | 2026-09-13 10:22:48 ET | A1 | no-receipt | - | 5bae385e8a8cc153 |
| U-M-0217 | IR.A1.20260913T143513Z.raw | 2026-09-13 10:35:13 ET | A1 | no-receipt | - | c70b84f879620344 |
| U-M-0218 | IR.A1.20260913T161653Z.raw | 2026-09-13 12:16:53 ET | A1 | receipt-not-delivered | TERMINAL_FAIL | 97e4def5f71138aa |
| U-M-0219 | IR.A1.20260913T200747Z.SLACK_FAN.raw | 2026-09-13 16:07:47 ET | A1 | no-receipt | - | 19f56f29aa72bc59 |
| U-M-0220 | IR.A1.20260913T200749Z.raw.write | 2026-09-13 16:07:49 ET | A1 | no-receipt | - | a54e3334d65b995a |
| U-M-0221 | IR.A1.20260915T141703Z.card | 2026-09-15 10:17:03 ET | A1 | no-receipt | - | f2c9ddaabe6aeab3 |
| U-M-0222 | IR.A1.20260915T163208Z.raw | 2026-09-15 12:32:08 ET | A1 | receipt-not-delivered | EFFECT_UNKNOWN | bd7c50872a45f5d2 |
| U-M-0223 | IR.A1.20260915T163655Z.raw | 2026-09-15 12:36:55 ET | A1 | receipt-not-delivered | EFFECT_UNKNOWN | 6a9e1c005a6f29f6 |
| U-M-0224 | IR.A1.20260915T165105Z.raw | 2026-09-15 12:51:05 ET | A1 | receipt-not-delivered | EFFECT_UNKNOWN | aef0a09c56a1d645 |
| U-M-0225 | IR.A1.20260915T165749Z.raw | 2026-09-15 12:57:49 ET | A1 | receipt-not-delivered | EFFECT_UNKNOWN | 35bb6645f29c5259 |
| U-M-0226 | IR.A1.20260915T170813Z.raw | 2026-09-15 13:08:13 ET | A1 | receipt-not-delivered | EFFECT_UNKNOWN | 339cd836cb0fa883 |
| U-M-0227 | IR.A1.20260915T195013Z.B6_PEER_AUTOMATED_SEQUENCE | 2026-09-15 15:50:13 ET | A1 | receipt-not-delivered | EFFECT_UNKNOWN | c14b0486cbd6d55d |
| U-M-0228 | IR.A1.20260915T215405Z.raw | 2026-09-15 17:54:05 ET | A1 | receipt-not-delivered | EFFECT_UNKNOWN | 7a5133f9f8400d5e |
| U-M-0229 | IR.A1.20260915T215647Z.raw | 2026-09-15 17:56:47 ET | A1 | receipt-not-delivered | EFFECT_UNKNOWN | 7bf607474ba05807 |
| U-M-0230 | IR.A1.20260915T215837Z.raw | 2026-09-15 17:58:37 ET | A1 | receipt-not-delivered | EFFECT_UNKNOWN | e7fbb27b099d4025 |
| U-M-0231 | IR.A1.20260916T002021Z.raw | 2026-09-15 20:20:21 ET | A1 | receipt-not-delivered | SPOOL_ONLY | 32028f3de449edc3 |
| U-M-0232 | IR.A1.20260916T132954Z.raw | 2026-09-16 09:29:54 ET | A1 | receipt-not-delivered | SPOOL_ONLY | afc63029fc31137e |
| U-M-0233 | IR.A1.20260916T133426Z.raw | 2026-09-16 09:34:26 ET | A1 | receipt-not-delivered | SPOOL_ONLY | 71877513a73fd7fb |
| U-M-0234 | IR.A1.20260916T135156Z.raw | 2026-09-16 09:51:56 ET | A1 | receipt-not-delivered | SPOOL_ONLY | 902f144e4fa0cac9 |
| U-M-0235 | IR.A1.20260916T154344Z.raw | 2026-09-16 11:43:44 ET | A1 | receipt-not-delivered | SPOOL_ONLY | a2ffb336194d689c |
| U-M-0236 | IR.A1.20260923T175031Z.T2318U_RESEAL_ARM_A_SOURCE_CANDIDATE | 2026-09-23 13:50:31 ET | A1 | no-receipt | - | 836c3638e32716b3 |
| U-M-0237 | IR.A3.20260905T001906Z.card | 2026-09-04 20:19:06 ET | A3 | no-receipt | - | d1445ff46cd93ff7 |
| U-M-0238 | IR.A3.20260905T002447Z.card | 2026-09-04 20:24:47 ET | A3 | no-receipt | - | 125fe31f02aea343 |
| U-M-0239 | IR.A3.20260905T002452Z.card | 2026-09-04 20:24:52 ET | A3 | no-receipt | - | c35bd106a9103ca3 |
| U-M-0240 | IR.A3.20260905T002457Z.card | 2026-09-04 20:24:57 ET | A3 | no-receipt | - | be028dc0064a7bef |
| U-M-0241 | IR.A3.20260905T002702Z.card | 2026-09-04 20:27:02 ET | A3 | no-receipt | - | 2d8395ce9344913c |
| U-M-0242 | IR.A3.20260905T004719Z.card | 2026-09-04 20:47:19 ET | A3 | no-receipt | - | a84c960fb565b80e |
| U-M-0243 | IR.A3.20260905T004923Z.card | 2026-09-04 20:49:23 ET | A3 | no-receipt | - | 4cd23c0a17f3d67f |
| U-M-0244 | IR.A3.20260905T010059Z.card | 2026-09-04 21:00:59 ET | A3 | no-receipt | - | ebc4e2c504edde42 |
| U-M-0245 | IR.A3.20260905T013025Z.card | 2026-09-04 21:30:25 ET | A3 | no-receipt | - | f7fea85bd866824e |
| U-M-0246 | IR.A3.20260905T104549Z.card | 2026-09-05 06:45:49 ET | A3 | no-receipt | - | 5a7dfdefa8519958 |
| U-M-0247 | IR.A3.20260905T165824Z.card | 2026-09-05 12:58:24 ET | A3 | no-receipt | - | 45f1522fcdd553e9 |
| U-M-0248 | IR.A3.20260905T220609Z.card | 2026-09-05 18:06:09 ET | A3 | no-receipt | - | a223d1ebcae74b38 |
| U-M-0249 | IR.A3.20260905T220742Z.card | 2026-09-05 18:07:42 ET | A3 | no-receipt | - | dcbe20e6921ee894 |
| U-M-0250 | IR.A3.20260905T222002Z.card | 2026-09-05 18:20:02 ET | A3 | no-receipt | - | 895baeab98a559d5 |
| U-M-0251 | IR.A3.20260905T225814Z.card | 2026-09-05 18:58:14 ET | A3 | no-receipt | - | 3ca0e7eadfb1855d |
| U-M-0252 | IR.A3.20260905T232918Z.card | 2026-09-05 19:29:18 ET | A3 | no-receipt | - | 4bb5d17f3cf58ba2 |
| U-M-0253 | IR.A3.20260906T193610Z.card | 2026-09-06 15:36:10 ET | A3 | no-receipt | - | 62b21a2a353adfe6 |
| U-M-0254 | IR.A3.20260906T194554Z.card | 2026-09-06 15:45:54 ET | A3 | no-receipt | - | 89bc77bc3d313d9e |
| U-M-0255 | IR.A3.20260906T214244Z.card | 2026-09-06 17:42:44 ET | A3 | no-receipt | - | 63083583a3f90206 |
| U-M-0256 | IR.A3.20260906T214251Z.card | 2026-09-06 17:42:51 ET | A3 | no-receipt | - | e00de5b057d9291b |
| U-M-0257 | IR.A3.20260907T210638Z.raw.write | 2026-09-07 17:06:38 ET | A3 | no-receipt | - | 7fcbbc2fe4595a34 |
| U-M-0258 | IR.A3.20260911T200442Z.card | 2026-09-11 16:04:42 ET | A3 | no-receipt | - | c15d64066865cb04 |
| U-M-0259 | IR.A3.20260911T223616Z.raw | 2026-09-11 18:36:16 ET | A3 | receipt-not-delivered | SPOOL_ONLY | 50d30f360ee016aa |
| U-M-0260 | IR.A3.20260913T140957Z | 2026-09-13 10:09:57 ET | A3 | receipt-not-delivered | FAIL | 18b3f5eadb130151 |
| U-M-0261 | IR.A3.20260913T140957Z.raw | 2026-09-13 10:09:57 ET | A3 | no-receipt | - | 18b3f5eadb130151 |
| U-M-0262 | IR.A3.20260913T141501Z | 2026-09-13 10:15:01 ET | A3 | receipt-not-delivered | FAIL | 5997789f2bb793bf |
| U-M-0263 | IR.A3.20260913T141501Z.raw | 2026-09-13 10:15:01 ET | A3 | no-receipt | - | 5997789f2bb793bf |
| U-M-0264 | IR.C0.20260903T201855Z.f520ce6e | 2026-09-03 16:18:55 ET | C0 | no-receipt | - | 4fa3564959946e15 |
| U-M-0265 | IR.C0.20260903T201855Z.f520ce6e.json | 2026-09-03 16:18:55 ET | C0 | no-receipt | - | 753efc97a32e3ce4 |
| U-M-0266 | IR.C0.20260903T215546Z.665d6809 | 2026-09-03 17:55:46 ET | C0 | no-receipt | - | 59fbfc7d86f7cd14 |
| U-M-0267 | IR.C0.20260903T215546Z.665d6809.json | 2026-09-03 17:55:46 ET | C0 | no-receipt | - | 804cc042b5b96c7b |
| U-M-0268 | IR.C0.20260904T000500Z.a49e64fe | 2026-09-03 20:05:00 ET | C0 | no-receipt | - | f9e4688d2b2d189d |
| U-M-0269 | IR.C0.20260904T000500Z.a49e64fe.json | 2026-09-03 20:05:00 ET | C0 | no-receipt | - | 92c6ec5eda680d31 |
| U-M-0270 | IR.C0.20260904T001756Z.b2804231.json | 2026-09-03 20:17:56 ET | C0 | no-receipt | - | 1165285b750652c9 |
| U-M-0271 | IR.C0.20260905T001837Z.card | 2026-09-04 20:18:37 ET | C0 | no-receipt | - | 8a64c4a40b4ec5dd |
| U-M-0272 | IR.C0.20260905T001906Z.card | 2026-09-04 20:19:06 ET | C0 | no-receipt | - | a6ea3abd9c9e6d9e |
| U-M-0273 | IR.C0.20260905T002447Z.card | 2026-09-04 20:24:47 ET | C0 | no-receipt | - | 41c50e51467cb5d9 |
| U-M-0274 | IR.C0.20260905T002452Z.card | 2026-09-04 20:24:52 ET | C0 | no-receipt | - | e288f3d609dd3f96 |
| U-M-0275 | IR.C0.20260905T002457Z.card | 2026-09-04 20:24:57 ET | C0 | no-receipt | - | 4b6148731fdf8d2f |
| U-M-0276 | IR.C0.20260905T002702Z.card | 2026-09-04 20:27:02 ET | C0 | no-receipt | - | e2ac596a2eec72e2 |
| U-M-0277 | IR.C0.20260905T004719Z.card | 2026-09-04 20:47:19 ET | C0 | no-receipt | - | 1f00e5ba0763f7b7 |
| U-M-0278 | IR.C0.20260905T004720Z.card | 2026-09-04 20:47:20 ET | C0 | no-receipt | - | de2cff4d857f0da8 |
| U-M-0279 | IR.C0.20260905T004757Z.card | 2026-09-04 20:47:57 ET | C0 | no-receipt | - | aebcddb1bbacb3e3 |
| U-M-0280 | IR.C0.20260905T004923Z.card | 2026-09-04 20:49:23 ET | C0 | no-receipt | - | f9e2df16b25cb271 |
| U-M-0281 | IR.C0.20260905T004924Z.card | 2026-09-04 20:49:24 ET | C0 | no-receipt | - | 5dd36db71f8d1e56 |
| U-M-0282 | IR.C0.20260905T010059Z.card | 2026-09-04 21:00:59 ET | C0 | no-receipt | - | e322bc3cdd3c5e25 |
| U-M-0283 | IR.C0.20260905T010100Z.card | 2026-09-04 21:01:00 ET | C0 | no-receipt | - | ed9c0680e9d4a2d8 |
| U-M-0284 | IR.C0.20260905T013018Z.card | 2026-09-04 21:30:18 ET | C0 | no-receipt | - | 3a728f724910c176 |
| U-M-0285 | IR.C0.20260905T013024Z.card | 2026-09-04 21:30:24 ET | C0 | no-receipt | - | 69d191a99257e868 |
| U-M-0286 | IR.C0.20260905T022950Z.card | 2026-09-04 22:29:50 ET | C0 | no-receipt | - | 21f43c14f5df4566 |
| U-M-0287 | IR.C0.20260905T104549Z.card | 2026-09-05 06:45:49 ET | C0 | no-receipt | - | c887b9d45707bbbf |
| U-M-0288 | IR.C0.20260905T132022Z.card | 2026-09-05 09:20:22 ET | C0 | no-receipt | - | 712e7bfbdc710c51 |
| U-M-0289 | IR.C0.20260905T140235Z.card | 2026-09-05 10:02:35 ET | C0 | no-receipt | - | 496bc86854036ec9 |
| U-M-0290 | IR.C0.20260905T142744Z.card | 2026-09-05 10:27:44 ET | C0 | no-receipt | - | 5ec2d8aec922d50f |
| U-M-0291 | IR.C0.20260905T165824Z.card | 2026-09-05 12:58:24 ET | C0 | no-receipt | - | b813a0b79acca4b3 |
| U-M-0292 | IR.C0.20260905T220609Z.card | 2026-09-05 18:06:09 ET | C0 | no-receipt | - | 13e0e99cda53a0e9 |
| U-M-0293 | IR.C0.20260905T220742Z.card | 2026-09-05 18:07:42 ET | C0 | no-receipt | - | 0d89620465ce68f8 |
| U-M-0294 | IR.C0.20260905T220743Z.card | 2026-09-05 18:07:43 ET | C0 | no-receipt | - | 436b3e8689b12901 |
| U-M-0295 | IR.C0.20260905T221430Z.card.write | 2026-09-05 18:14:30 ET | C0 | no-receipt | - | da0a332563347068 |
| U-M-0296 | IR.C0.20260905T222002Z.card | 2026-09-05 18:20:02 ET | C0 | no-receipt | - | 3caf8d36d8d52583 |
| U-M-0297 | IR.C0.20260905T225804Z.card | 2026-09-05 18:58:04 ET | C0 | no-receipt | - | 56dfafd107a04502 |
| U-M-0298 | IR.C0.20260905T225814Z.card | 2026-09-05 18:58:14 ET | C0 | no-receipt | - | 5c156fca97213869 |
| U-M-0299 | IR.C0.20260905T232918Z.card | 2026-09-05 19:29:18 ET | C0 | no-receipt | - | f53e50e42ea3b443 |
| U-M-0300 | IR.C0.20260906T170724Z.card | 2026-09-06 13:07:24 ET | C0 | no-receipt | - | bc10d1c3c1b852ee |
| U-M-0301 | IR.C0.20260906T170912Z.card | 2026-09-06 13:09:12 ET | C0 | no-receipt | - | 0b7844619710514d |
| U-M-0302 | IR.C0.20260906T182053Z.card | 2026-09-06 14:20:53 ET | C0 | no-receipt | - | 0c8da82215f7e437 |
| U-M-0303 | IR.C0.20260906T193530Z.card | 2026-09-06 15:35:30 ET | C0 | no-receipt | - | f63f8211252c5fd5 |
| U-M-0304 | IR.C0.20260906T193533Z.card | 2026-09-06 15:35:33 ET | C0 | no-receipt | - | ddbd98ac4d950f6b |
| U-M-0305 | IR.C0.20260906T193610Z.card | 2026-09-06 15:36:10 ET | C0 | no-receipt | - | 79b31b552e2380a9 |
| U-M-0306 | IR.C0.20260906T193624Z.card | 2026-09-06 15:36:24 ET | C0 | no-receipt | - | 8a49d09b94fcf948 |
| U-M-0307 | IR.C0.20260906T193627Z.card | 2026-09-06 15:36:27 ET | C0 | no-receipt | - | c990288eb6335d23 |
| U-M-0308 | IR.C0.20260906T194554Z.card | 2026-09-06 15:45:54 ET | C0 | no-receipt | - | 3abf1375d07725c1 |
| U-M-0309 | IR.C0.20260906T202124Z.card.write | 2026-09-06 16:21:24 ET | C0 | no-receipt | - | b30fe97d7ca9cd6b |
| U-M-0310 | IR.C0.20260906T214244Z.card | 2026-09-06 17:42:44 ET | C0 | no-receipt | - | ee496c9c78a8a2b4 |
| U-M-0311 | IR.C0.20260906T214245Z.card | 2026-09-06 17:42:45 ET | C0 | no-receipt | - | 66589ce9f09fad8b |
| U-M-0312 | IR.C0.20260906T214251Z.card | 2026-09-06 17:42:51 ET | C0 | no-receipt | - | 3fc5e7b39e5d161c |
| U-M-0313 | IR.C0.20260906T214252Z.card | 2026-09-06 17:42:52 ET | C0 | no-receipt | - | bbc8580781b13aaa |
| U-M-0314 | IR.C0.20260906T225728Z.card.write | 2026-09-06 18:57:28 ET | C0 | no-receipt | - | 9843d116c89140d1 |
| U-M-0315 | IR.C0.20260906T234938Z.card | 2026-09-06 19:49:38 ET | C0 | no-receipt | - | 733c7568e799e6a8 |
| U-M-0316 | IR.C0.20260906T234947Z.card | 2026-09-06 19:49:47 ET | C0 | no-receipt | - | 6013a81a487566b5 |
| U-M-0317 | IR.C0.20260907T204246Z.raw.write | 2026-09-07 16:42:46 ET | C0 | no-receipt | - | ecfe96433c7d3666 |
| U-M-0318 | IR.C0.20260907T210638Z.raw.write | 2026-09-07 17:06:38 ET | C0 | no-receipt | - | da8f27c8b34c15e6 |
| U-M-0319 | IR.C0.20260907T213115Z.card | 2026-09-07 17:31:15 ET | C0 | no-receipt | - | 0f5aa250bb93fa4d |
| U-M-0320 | IR.C0.20260907T213230Z.card | 2026-09-07 17:32:30 ET | C0 | no-receipt | - | 82af9bc17e8a4ca9 |
| U-M-0321 | IR.C0.20260907T231253Z.card | 2026-09-07 19:12:53 ET | C0 | no-receipt | - | 6a226582d55f56d5 |
| U-M-0322 | IR.C0.20260908T194231Z.card | 2026-09-08 15:42:31 ET | C0 | no-receipt | - | ef796200822f9b12 |
| U-M-0323 | IR.C0.20260908T215356Z.raw.write | 2026-09-08 17:53:56 ET | C0 | no-receipt | - | 0cdfcdd109772237 |
| U-M-0324 | IR.C0.20260909T000922Z.raw.write | 2026-09-08 20:09:22 ET | C0 | no-receipt | - | b6949259e7b1f58c |
| U-M-0325 | IR.C0.20260909T155130Z.card | 2026-09-09 11:51:30 ET | C0 | no-receipt | - | 3fcc5ab2b752cda8 |
| U-M-0326 | IR.C0.20260909T164158Z.raw.write | 2026-09-09 12:41:58 ET | C0 | no-receipt | - | 2b7fa330c36cec87 |
| U-M-0327 | IR.C0.20260909T171344Z.card | 2026-09-09 13:13:44 ET | C0 | no-receipt | - | dc33c1ed701346d1 |
| U-M-0328 | IR.C0.20260909T171824Z.card | 2026-09-09 13:18:24 ET | C0 | no-receipt | - | dfa831e678d197a7 |
| U-M-0329 | IR.C0.20260909T213518Z.raw | 2026-09-09 17:35:18 ET | C0 | receipt-not-delivered | TERMINAL_FAIL | 2a03b983a6d87d24 |
| U-M-0330 | IR.C0.20260909T231205Z.raw | 2026-09-09 19:12:05 ET | C0 | receipt-not-delivered | TERMINAL_FAIL | f5dbca188f5ea4fd |
| U-M-0331 | IR.C0.20260909T232932Z.card | 2026-09-09 19:29:32 ET | C0 | no-receipt | - | a13015734862b3f5 |
| U-M-0332 | IR.C0.20260909T233444Z.card | 2026-09-09 19:34:44 ET | C0 | no-receipt | - | aac2d9ca6c11b4aa |
| U-M-0333 | IR.C0.20260909T233445Z.card | 2026-09-09 19:34:45 ET | C0 | no-receipt | - | 492a7e4c35674266 |
| U-M-0334 | IR.C0.20260910T193343Z.raw.write | 2026-09-10 15:33:43 ET | C0 | no-receipt | - | 9dc09905adbf1ba5 |
| U-M-0335 | IR.C0.20260911T120235Z.raw.write | 2026-09-11 08:02:35 ET | C0 | no-receipt | - | fa5f83d2692266d8 |
| U-M-0336 | IR.C0.20260911T123123Z.raw.write | 2026-09-11 08:31:23 ET | C0 | no-receipt | - | 0f391c27a8d0ce4e |
| U-M-0337 | IR.C0.20260911T125839Z.raw.write | 2026-09-11 08:58:39 ET | C0 | no-receipt | - | 743655d573794bc7 |
| U-M-0338 | IR.C0.20260911T132309Z.raw.write | 2026-09-11 09:23:09 ET | C0 | no-receipt | - | 71c7236952d662e1 |
| U-M-0339 | IR.C0.20260911T140617Z.raw.write | 2026-09-11 10:06:17 ET | C0 | no-receipt | - | 217942575e76f561 |
| U-M-0340 | IR.C0.20260911T142046Z.raw.write | 2026-09-11 10:20:46 ET | C0 | no-receipt | - | 13da99e45f6e0fba |
| U-M-0341 | IR.C0.20260911T152923Z.raw.write | 2026-09-11 11:29:23 ET | C0 | no-receipt | - | 7c3152a7219cb0ab |
| U-M-0342 | IR.C0.20260911T154238Z.raw.write | 2026-09-11 11:42:38 ET | C0 | no-receipt | - | 50c58ccf444b13ee |
| U-M-0343 | IR.C0.20260911T155803Z.raw.write | 2026-09-11 11:58:03 ET | C0 | no-receipt | - | aa362e9db77d3407 |
| U-M-0344 | IR.C0.20260911T161053Z.raw.write | 2026-09-11 12:10:53 ET | C0 | no-receipt | - | a98d4dee948f3b86 |
| U-M-0345 | IR.C0.20260911T163607Z.raw.write | 2026-09-11 12:36:07 ET | C0 | no-receipt | - | 87e890674002d864 |
| U-M-0346 | IR.C0.20260911T172732Z.raw.write | 2026-09-11 13:27:32 ET | C0 | no-receipt | - | 044f44076e685169 |
| U-M-0347 | IR.C0.20260911T180222Z.raw.write | 2026-09-11 14:02:22 ET | C0 | no-receipt | - | 4a7134da1f496a44 |
| U-M-0348 | IR.C0.20260911T191131Z.raw.write | 2026-09-11 15:11:31 ET | C0 | no-receipt | - | cef017dacae58180 |
| U-M-0349 | IR.C0.20260911T191553Z.raw.write | 2026-09-11 15:15:53 ET | C0 | no-receipt | - | 49f2f4a4fa25ff99 |
| U-M-0350 | IR.C0.20260911T200320Z.card | 2026-09-11 16:03:20 ET | C0 | no-receipt | - | b673ebfe944c1588 |
| U-M-0351 | IR.C0.20260911T200442Z.card | 2026-09-11 16:04:42 ET | C0 | no-receipt | - | ba05603616039cb2 |
| U-M-0352 | IR.C0.20260911T213248Z.raw.write | 2026-09-11 17:32:48 ET | C0 | no-receipt | - | 9c27a02c13dc61a9 |
| U-M-0353 | IR.C0.20260911T221000Z.raw.write | 2026-09-11 18:10:00 ET | C0 | no-receipt | - | bef1307afe473d1c |
| U-M-0354 | IR.C0.20260911T222904Z.raw.write | 2026-09-11 18:29:04 ET | C0 | no-receipt | - | 55554dca4c2394c7 |
| U-M-0355 | IR.C0.20260911T224733Z.raw.write | 2026-09-11 18:47:33 ET | C0 | no-receipt | - | 8964a382e0f85b55 |
| U-M-0356 | IR.C0.20260911T224832Z.raw.write | 2026-09-11 18:48:32 ET | C0 | no-receipt | - | ff5b94abf84d7fc9 |
| U-M-0357 | IR.C0.20260911T232612Z.raw.write | 2026-09-11 19:26:12 ET | C0 | no-receipt | - | 02e91bfaf49fee54 |
| U-M-0358 | IR.C0.20260911T234338Z.raw.write | 2026-09-11 19:43:38 ET | C0 | no-receipt | - | fde0f5331debedb8 |
| U-M-0359 | IR.C0.20260912T005955Z.raw.write | 2026-09-11 20:59:55 ET | C0 | no-receipt | - | 440f61c261749788 |
| U-M-0360 | IR.C0.20260912T135310Z.raw.write | 2026-09-12 09:53:10 ET | C0 | no-receipt | - | a9c1fbd636f6a8b0 |
| U-M-0361 | IR.C0.20260912T141822Z.raw.write | 2026-09-12 10:18:22 ET | C0 | no-receipt | - | 9c08bd469d0123f9 |
| U-M-0362 | IR.C0.20260912T174431Z.raw.write | 2026-09-12 13:44:31 ET | C0 | no-receipt | - | 6bd61326012792b2 |
| U-M-0363 | IR.C0.20260912T205408Z.raw.write | 2026-09-12 16:54:08 ET | C0 | no-receipt | - | 35d1bea45d0f2cc7 |
| U-M-0364 | IR.C0.20260913T102420Z.card | 2026-09-13 06:24:20 ET | C0 | receipt-not-delivered | TERMINAL_FAIL | adf5f45803583d16 |
| U-M-0365 | IR.C0.20260913T102523Z.card | 2026-09-13 06:25:23 ET | C0 | receipt-not-delivered | TERMINAL_FAIL | 08672db773ff63d7 |
| U-M-0366 | IR.C0.20260913T102703Z.card | 2026-09-13 06:27:03 ET | C0 | receipt-not-delivered | TERMINAL_FAIL | 95d4dc074c9159e6 |
| U-M-0367 | IR.C0.20260913T105824Z.card | 2026-09-13 06:58:24 ET | C0 | no-receipt | - | e633fc4c4b89a28e |
| U-M-0368 | IR.C0.20260913T105832Z.card | 2026-09-13 06:58:32 ET | C0 | no-receipt | - | 01a1fa6fc4d3a099 |
| U-M-0369 | IR.C0.20260913T110800Z.raw | 2026-09-13 07:08:00 ET | C0 | no-receipt | - | 43a3ad9a4c8d1803 |
| U-M-0370 | IR.C0.20260913T112040Z.raw | 2026-09-13 07:20:40 ET | C0 | no-receipt | - | 97c6ca5fecd7a020 |
| U-M-0371 | IR.C0.20260913T115424Z.raw | 2026-09-13 07:54:24 ET | C0 | no-receipt | - | 8960475cc7151b5a |
| U-M-0372 | IR.C0.20260913T115941Z.raw | 2026-09-13 07:59:41 ET | C0 | no-receipt | - | 85ebd7ee009d3bc4 |
| U-M-0373 | IR.C0.20260913T131717Z.raw | 2026-09-13 09:17:17 ET | C0 | no-receipt | - | 3321386ed9fa43a4 |
| U-M-0374 | IR.C0.20260913T132646Z.raw | 2026-09-13 09:26:46 ET | C0 | no-receipt | - | ffe022b39135c8ae |
| U-M-0375 | IR.C0.20260913T133144Z.raw | 2026-09-13 09:31:44 ET | C0 | no-receipt | - | 95d0c4c8d6e00906 |
| U-M-0376 | IR.C0.20260913T133958Z.raw | 2026-09-13 09:39:58 ET | C0 | no-receipt | - | 3d9f67ffde3b4029 |
| U-M-0377 | IR.C0.20260913T140119Z.raw | 2026-09-13 10:01:19 ET | C0 | no-receipt | - | f86d671611e789de |
| U-M-0378 | IR.C0.20260913T140957Z.raw | 2026-09-13 10:09:57 ET | C0 | no-receipt | - | dd8072892adfd91b |
| U-M-0379 | IR.C0.20260913T141501Z.raw | 2026-09-13 10:15:01 ET | C0 | no-receipt | - | d569c2eb1007cdac |
| U-M-0380 | IR.C0.20260913T142248Z.raw | 2026-09-13 10:22:48 ET | C0 | no-receipt | - | 090712a4d0cabe4d |
| U-M-0381 | IR.C0.20260913T143513Z.raw | 2026-09-13 10:35:13 ET | C0 | no-receipt | - | 53a9ec53da058f2f |
| U-M-0382 | IR.C0.20260913T151318Z.raw | 2026-09-13 11:13:18 ET | C0 | no-receipt | - | 55ebcbbea859296d |
| U-M-0383 | IR.C0.20260913T173951Z.raw | 2026-09-13 13:39:51 ET | C0 | no-receipt | - | 588cac72684aa622 |
| U-M-0384 | IR.C0.20260913T175829Z.raw | 2026-09-13 13:58:29 ET | C0 | no-receipt | - | e52bb844371bb30f |
| U-M-0385 | IR.C0.20260913T192418Z | 2026-09-13 15:24:18 ET | C0 | no-receipt | - | 444bf7031feafb43 |
| U-M-0386 | IR.C0.20260913T193115Z.raw | 2026-09-13 15:31:15 ET | C0 | receipt-not-delivered | TERMINAL_FAIL | 444bf7031feafb43 |
| U-M-0387 | IR.C0.20260913T202617Z.C0_B3_REMEASURE.raw | 2026-09-13 16:26:17 ET | C0 | no-receipt | - | 0eea4db97f7e911a |
| U-M-0388 | IR.C0.20260913T202618Z.raw.write | 2026-09-13 16:26:18 ET | C0 | no-receipt | - | a4aaf02778fab172 |
| U-M-0389 | IR.C0.20260913T203327Z.GATE1_REMEASURE_AFTER_BIND.raw | 2026-09-13 16:33:27 ET | C0 | no-receipt | - | fe8b4a86a35e3a77 |
| U-M-0390 | IR.C0.20260913T203342Z.raw.write | 2026-09-13 16:33:42 ET | C0 | no-receipt | - | 4b75729377ec56a0 |
| U-M-0391 | IR.C0.20260913T213632Z.raw.write | 2026-09-13 17:36:32 ET | C0 | no-receipt | - | 516c97ea69cd01cc |
| U-M-0392 | IR.C0.20260913T215737Z.raw.write | 2026-09-13 17:57:37 ET | C0 | no-receipt | - | d1469dc730694d1f |
| U-M-0393 | IR.C0.20260913T221726Z.raw.write | 2026-09-13 18:17:26 ET | C0 | no-receipt | - | d82d9611709822d0 |
| U-M-0394 | IR.C0.20260913T221827Z.raw.write | 2026-09-13 18:18:27 ET | C0 | no-receipt | - | e81745360cba83f8 |
| U-M-0395 | IR.C0.20260913T221841Z.raw.write | 2026-09-13 18:18:41 ET | C0 | no-receipt | - | 4d83c0cc15b97241 |
| U-M-0396 | IR.C0.20260913T222221Z.raw.write | 2026-09-13 18:22:21 ET | C0 | no-receipt | - | 361fe813267e8f07 |
| U-M-0397 | IR.C0.20260913T225751Z.raw | 2026-09-13 18:57:51 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 997ec6312bf90da0 |
| U-M-0398 | IR.C0.20260913T225752Z.raw.write | 2026-09-13 18:57:52 ET | C0 | no-receipt | - | 20c938455de5ffdb |
| U-M-0399 | IR.C0.20260913T233214Z.raw.write | 2026-09-13 19:32:14 ET | C0 | no-receipt | - | 002d0befa4080552 |
| U-M-0400 | IR.C0.20260913T234329Z.raw | 2026-09-13 19:43:29 ET | C0 | receipt-not-delivered | SPOOL_ONLY | b6382353101b840d |
| U-M-0401 | IR.C0.20260913T234330Z.raw.write | 2026-09-13 19:43:30 ET | C0 | no-receipt | - | 39ea6d5bba76e61b |
| U-M-0402 | IR.C0.20260913T235554Z.raw.write | 2026-09-13 19:55:54 ET | C0 | no-receipt | - | 3f1c938d04a73a44 |
| U-M-0403 | IR.C0.20260913T235607Z.raw.write | 2026-09-13 19:56:07 ET | C0 | no-receipt | - | c934fb1c14f60e97 |
| U-M-0404 | IR.C0.20260914T002205Z.raw.write | 2026-09-13 20:22:05 ET | C0 | no-receipt | - | 4591153656c0b273 |
| U-M-0405 | IR.C0.20260915T104505Z.PLAY_DO_NOW_RUNTIME_RESUME | 2026-09-15 06:45:05 ET | C0 | no-receipt | - | 7ab3dfaf2d0fd315 |
| U-M-0406 | IR.C0.20260915T104505Z.raw.write | 2026-09-15 06:45:05 ET | C0 | no-receipt | - | ee63f49f4a78dc7e |
| U-M-0407 | IR.C0.20260915T140857Z.raw | 2026-09-15 10:08:57 ET | C0 | receipt-not-delivered | SPOOL_ONLY | cc8483ac6aced657 |
| U-M-0408 | IR.C0.20260915T141702Z.card | 2026-09-15 10:17:02 ET | C0 | no-receipt | - | fcca04d467ab1d70 |
| U-M-0409 | IR.C0.20260915T151700Z.B6_SELECT_CALLER_AFTER_G0_CONTRACT_5653cfb5.write | 2026-09-15 11:17:00 ET | C0 | no-receipt | - | 493c798a672961dd |
| U-M-0410 | IR.C0.20260915T163202Z.raw.write | 2026-09-15 12:32:02 ET | C0 | no-receipt | - | f3f09b43e3927d9f |
| U-M-0411 | IR.C0.20260915T163336Z.raw | 2026-09-15 12:33:36 ET | C0 | receipt-not-delivered | EFFECT_UNKNOWN | 4acd6d40521cb9fe |
| U-M-0412 | IR.C0.20260915T163343Z.raw | 2026-09-15 12:33:43 ET | C0 | receipt-not-delivered | EFFECT_UNKNOWN | 4acd6d40521cb9fe |
| U-M-0413 | IR.C0.20260915T163655Z.raw.write | 2026-09-15 12:36:55 ET | C0 | no-receipt | - | 119105597bba07cf |
| U-M-0414 | IR.C0.20260915T164907Z.raw.write | 2026-09-15 12:49:07 ET | C0 | no-receipt | - | 32128131f94ac3d2 |
| U-M-0415 | IR.C0.20260915T165103Z.raw.write | 2026-09-15 12:51:03 ET | C0 | no-receipt | - | 5e4653170e1f2c3e |
| U-M-0416 | IR.C0.20260915T165747Z.raw | 2026-09-15 12:57:47 ET | C0 | receipt-not-delivered | EFFECT_UNKNOWN | 35bb6645f29c5259 |
| U-M-0417 | IR.C0.20260915T170814Z.raw.write | 2026-09-15 13:08:14 ET | C0 | no-receipt | - | 3a1c5b16f99e283a |
| U-M-0418 | IR.C0.20260915T174245Z.raw | 2026-09-15 13:42:45 ET | C0 | receipt-not-delivered | EFFECT_UNKNOWN | 16d316716cfca239 |
| U-M-0419 | IR.C0.20260915T175131Z.raw.write | 2026-09-15 13:51:31 ET | C0 | no-receipt | - | dc89e16b60defedb |
| U-M-0420 | IR.C0.20260915T190000Z.B6_JOIN_RECOVERED_EXCHANGE_ADMIT_badb3a68 | 2026-09-15 15:00:00 ET | C0 | no-receipt | - | de8e44cb224b21b9 |
| U-M-0421 | IR.C0.20260915T192100Z.G0_STANDALONE_IDENTITY_52585e40 | 2026-09-15 15:21:00 ET | C0 | no-receipt | - | 0b25588cb233bf51 |
| U-M-0422 | IR.C0.20260915T215406Z.raw | 2026-09-15 17:54:06 ET | C0 | receipt-not-delivered | EFFECT_UNKNOWN | c33fd5329efc52ff |
| U-M-0423 | IR.C0.20260915T215538Z.raw | 2026-09-15 17:55:38 ET | C0 | receipt-not-delivered | EFFECT_UNKNOWN | 228a96564fd95693 |
| U-M-0424 | IR.C0.20260915T215646Z.raw | 2026-09-15 17:56:46 ET | C0 | receipt-not-delivered | EFFECT_UNKNOWN | 7bf607474ba05807 |
| U-M-0425 | IR.C0.20260915T215838Z.raw.write | 2026-09-15 17:58:38 ET | C0 | no-receipt | - | 8911b596d7c20208 |
| U-M-0426 | IR.C0.20260915T235700Z.B6_JOIN_V16_EXCHANGE_ADMIT_c471738f | 2026-09-15 19:57:00 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 0ef042434822941f |
| U-M-0427 | IR.C0.20260916T000726Z.raw | 2026-09-15 20:07:26 ET | C0 | receipt-not-delivered | SPOOL_ONLY | aeb5d45e6f1a31e1 |
| U-M-0428 | IR.C0.20260916T001629Z.raw | 2026-09-15 20:16:29 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 7fb3315d6dcab215 |
| U-M-0429 | IR.C0.20260916T002020Z.raw | 2026-09-15 20:20:20 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 32028f3de449edc3 |
| U-M-0430 | IR.C0.20260916T104200Z.B6_JOIN_ASTSP_ADMIT_5b110891 | 2026-09-16 06:42:00 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 446d42f0d9504413 |
| U-M-0431 | IR.C0.20260916T110501Z.raw | 2026-09-16 07:05:01 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 096faf21e9bc3923 |
| U-M-0432 | IR.C0.20260916T120659Z.raw | 2026-09-16 08:06:59 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 9f809f3db80d5b6c |
| U-M-0433 | IR.C0.20260916T122431Z.raw | 2026-09-16 08:24:31 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 2d70c5a76882ffdc |
| U-M-0434 | IR.C0.20260916T124904Z.EXISTING_COPY_125_COMPLETE_CUE | 2026-09-16 08:49:04 ET | C0 | no-receipt | - | 6cd045cbdd5fe4de |
| U-M-0435 | IR.C0.20260916T131612Z.raw | 2026-09-16 09:16:12 ET | C0 | receipt-not-delivered | SPOOL_ONLY | d4aa61d9d34b9558 |
| U-M-0436 | IR.C0.20260916T131758Z.POST_APPLY_EXPORT_READBACK_RETURN | 2026-09-16 09:17:58 ET | C0 | no-receipt | - | e389544eaaf48b74 |
| U-M-0437 | IR.C0.20260916T132640Z.raw | 2026-09-16 09:26:40 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 994926b7867018ba |
| U-M-0438 | IR.C0.20260916T132954Z.raw | 2026-09-16 09:29:54 ET | C0 | receipt-not-delivered | SPOOL_ONLY | afc63029fc31137e |
| U-M-0439 | IR.C0.20260916T133427Z.raw | 2026-09-16 09:34:27 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 71877513a73fd7fb |
| U-M-0440 | IR.C0.20260916T134959Z.raw | 2026-09-16 09:49:59 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 638a2ee3ade83607 |
| U-M-0441 | IR.C0.20260916T135156Z.raw | 2026-09-16 09:51:56 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 902f144e4fa0cac9 |
| U-M-0442 | IR.C0.20260916T153809Z.raw | 2026-09-16 11:38:09 ET | C0 | receipt-not-delivered | SPOOL_ONLY | d012522765663b08 |
| U-M-0443 | IR.C0.20260916T154343Z.raw | 2026-09-16 11:43:43 ET | C0 | receipt-not-delivered | SPOOL_ONLY | a2ffb336194d689c |
| U-M-0444 | IR.C0.20260916T165520Z.raw | 2026-09-16 12:55:20 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 88e13b929027391b |
| U-M-0445 | IR.C0.20260916T170219Z.raw | 2026-09-16 13:02:19 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 8b553ee2daa265de |
| U-M-0446 | IR.C0.20260916T175357Z.raw | 2026-09-16 13:53:57 ET | C0 | receipt-not-delivered | SPOOL_ONLY | ed8ba1065a8c4e3a |
| U-M-0447 | IR.C0.20260916T183710Z.raw.write | 2026-09-16 14:37:10 ET | C0 | no-receipt | - | 25045a5146b410cc |
| U-M-0448 | IR.C0.20260916T184327Z.raw.write | 2026-09-16 14:43:27 ET | C0 | no-receipt | - | 5a54520b36fc4fd2 |
| U-M-0449 | IR.C0.20260916T200903Z.raw | 2026-09-16 16:09:03 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 3af332b184cc87f8 |
| U-M-0450 | IR.C0.20260916T202130Z.raw | 2026-09-16 16:21:30 ET | C0 | receipt-not-delivered | SPOOL_ONLY | cf9b3afe9193082d |
| U-M-0451 | IR.C0.20260916T204914Z.raw.write | 2026-09-16 16:49:14 ET | C0 | no-receipt | - | 2396b8ccfa76c7eb |
| U-M-0452 | IR.C0.20260916T211145Z.raw | 2026-09-16 17:11:45 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 128035c8879d89b9 |
| U-M-0453 | IR.C0.20260916T221118Z.INGEST_V261_SUCCESSOR_PRECANARY_137e869f | 2026-09-16 18:11:18 ET | C0 | no-receipt | - | 9d0040c40cbb7437 |
| U-M-0454 | IR.C0.20260916T221623Z.USE_CORRECTED_FORWARD_SUCCESSOR_PRECANARY_86d5a171 | 2026-09-16 18:16:23 ET | C0 | no-receipt | - | 65d96270fb868aee |
| U-M-0455 | IR.C0.20260916T224347Z.PHASE6_C0_WEAVE_HANDOFF_d7022c20 | 2026-09-16 18:43:47 ET | C0 | no-receipt | - | 5413c69ad39e279a |
| U-M-0456 | IR.C0.20260916T225320Z.raw | 2026-09-16 18:53:20 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 35d20757ac4aef92 |
| U-M-0457 | IR.C0.20260916T230019Z.raw | 2026-09-16 19:00:19 ET | C0 | receipt-not-delivered | SPOOL_ONLY | a2d9033c4e7fcee0 |
| U-M-0458 | IR.C0.20260916T231140Z.INGEST_PHASE6_G0_REGISTRATION_593d133c_ac4d9229 | 2026-09-16 19:11:40 ET | C0 | no-receipt | - | d8a6c684e8032bc3 |
| U-M-0459 | IR.C0.20260917T101711Z.PHASE7_JOIN_OWNER_CANARY_ADMIT_38309189 | 2026-09-17 06:17:11 ET | C0 | no-receipt | - | 703235a77a6aad11 |
| U-M-0460 | IR.C0.20260917T102850Z.raw | 2026-09-17 06:28:50 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 8efaa3dbe66ee2f0 |
| U-M-0461 | IR.C0.20260917T105300Z.card | 2026-09-17 06:53:00 ET | C0 | no-receipt | - | 1948deb924d65005 |
| U-M-0462 | IR.C0.20260917T115810Z.raw | 2026-09-17 07:58:10 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 498cd78657af8c4a |
| U-M-0463 | IR.C0.20260917T131031Z.raw | 2026-09-17 09:10:31 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 8f9a300d03c23879 |
| U-M-0464 | IR.C0.20260917T131227Z.raw | 2026-09-17 09:12:27 ET | C0 | receipt-not-delivered | SPOOL_ONLY | f920255484edff85 |
| U-M-0465 | IR.C0.20260917T132526Z.AGNG1_OWNER_YES_PROCEED_G0_ADMIT | 2026-09-17 09:25:26 ET | C0 | no-receipt | - | 07912fa124176326 |
| U-M-0466 | IR.C0.20260917T132819Z.raw | 2026-09-17 09:28:19 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 9c95dc03221d7ee4 |
| U-M-0467 | IR.C0.20260917T140306Z.AGNG1_OWNER_YES_FIRST_ADMISSION_RUN | 2026-09-17 10:03:06 ET | C0 | no-receipt | - | db96c762e94dc855 |
| U-M-0468 | IR.C0.20260917T140408Z.AGNG1_OWNER_YES_FIRST_ADMISSION_RUN | 2026-09-17 10:04:08 ET | C0 | no-receipt | - | 92d0f79a7fe04112 |
| U-M-0469 | IR.C0.20260917T140654Z.card | 2026-09-17 10:06:54 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 05431af076f0c311 |
| U-M-0470 | IR.C0.20260917T140722Z.card | 2026-09-17 10:07:22 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 32d093d30abac15c |
| U-M-0471 | IR.C0.20260917T140748Z.card | 2026-09-17 10:07:48 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 62628d547c7ca50d |
| U-M-0472 | IR.C0.20260917T140817Z.card | 2026-09-17 10:08:17 ET | C0 | receipt-not-delivered | SPOOL_ONLY | b786e892e8cdc064 |
| U-M-0473 | IR.C0.20260917T140819Z.card | 2026-09-17 10:08:19 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 77a8aa1782ddb76f |
| U-M-0474 | IR.C0.20260917T151226Z.raw | 2026-09-17 11:12:26 ET | C0 | receipt-not-delivered | SPOOL_ONLY | d2ff9ba92f1fb001 |
| U-M-0475 | IR.C0.20260917T160127Z.raw.write | 2026-09-17 12:01:27 ET | C0 | no-receipt | - | 3a5fb886b6f8587d |
| U-M-0476 | IR.C0.20260918T004325Z.raw.write | 2026-09-17 20:43:25 ET | C0 | no-receipt | - | 73f711a109c17faf |
| U-M-0477 | IR.C0.20260918T004635Z.raw.write | 2026-09-17 20:46:35 ET | C0 | no-receipt | - | aaef54308bcaa0fb |
| U-M-0478 | IR.C0.20260918T113143Z.card | 2026-09-18 07:31:43 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 2deda449a972ea76 |
| U-M-0479 | IR.C0.20260918T113317Z.SSE_CLOSE_NAMED_WAIT_SEQ6741.raw | 2026-09-18 07:33:17 ET | C0 | no-receipt | - | 72464079de5a677b |
| U-M-0480 | IR.C0.20260918T113358Z.SSE_CLOSE_NAMED_WAIT_SEQ6741.raw | 2026-09-18 07:33:58 ET | C0 | no-receipt | - | 0f2d21d32145cea3 |
| U-M-0481 | IR.C0.20260918T113417Z.SSE_CLOSE_NAMED_WAIT_SEQ6741.raw | 2026-09-18 07:34:17 ET | C0 | no-receipt | - | 39b255335e1e4581 |
| U-M-0482 | IR.C0.20260918T115246Z.NO_CONFIRM_PROCEED_TO_TASK_END.raw | 2026-09-18 07:52:46 ET | C0 | no-receipt | - | ffadf0481dfb3376 |
| U-M-0483 | IR.C0.20260918T120205Z.RASE_SPARK_AFTER_A0_APPROVE_INGEST.raw | 2026-09-18 08:02:05 ET | C0 | no-receipt | - | 470cd70c594ff4eb |
| U-M-0484 | IR.C0.20260918T140943Z.OWNER_HOLD_RESOURCE_WAIT.raw | 2026-09-18 10:09:43 ET | C0 | no-receipt | - | e5e4b1222ed3ceb6 |
| U-M-0485 | IR.C0.20260920T191300Z.OWNER_EXPORT_APPROVE_YES_t2257u.raw | 2026-09-20 15:13:00 ET | C0 | no-receipt | - | 8c90c5a9f669822f |
| U-M-0486 | IR.C0.20260921T115201Z.card | 2026-09-21 07:52:01 ET | C0 | no-receipt | - | 9f200d3e68e985cd |
| U-M-0487 | IR.C0.20260921T115218Z.card | 2026-09-21 07:52:18 ET | C0 | no-receipt | - | 9a6934ce52e3906d |
| U-M-0488 | IR.C0.20260921T115219Z.card | 2026-09-21 07:52:19 ET | C0 | receipt-not-delivered | SPOOL_ONLY | ba6275316785b4e0 |
| U-M-0489 | IR.C0.20260921T161158Z.T2263U_FREEZE_CRITICAL_PATH_MAP.raw | 2026-09-21 12:11:58 ET | C0 | no-receipt | - | c51697cd3fa40ae8 |
| U-M-0490 | IR.C0.20260921T162421Z.card | 2026-09-21 12:24:21 ET | C0 | no-receipt | - | 8e801984006d3930 |
| U-M-0491 | IR.C0.20260921T162432Z.card | 2026-09-21 12:24:32 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 9ca1ebbc100b7669 |
| U-M-0492 | IR.C0.20260921T164806Z.T2266U_READBACK_CRITICAL_MAP_ACTIVE.raw | 2026-09-21 12:48:06 ET | C0 | no-receipt | - | 6979e78fc298afce |
| U-M-0493 | IR.C0.20260921T165210Z.T2266U_READBACK_CRITICAL_MAP_ACTIVE_AFTER_G0.raw | 2026-09-21 12:52:10 ET | C0 | no-receipt | - | f303ca1d8ff89c60 |
| U-M-0494 | IR.C0.20260921T165350Z.T2266U_STEP3B_RESOLVE_S13B08_FEED.raw | 2026-09-21 12:53:50 ET | C0 | no-receipt | - | 6e02bdce8694e61d |
| U-M-0495 | IR.C0.20260921T175357Z.T2268U_READBACK_AGNG2_CANONICAL_10bdcf86.raw | 2026-09-21 13:53:57 ET | C0 | no-receipt | - | 15cc55857ad6d3e0 |
| U-M-0496 | IR.C0.20260921T175838Z.T2268U_READBACK_AGNG2_CANONICAL_AFTER_G0.raw | 2026-09-21 13:58:38 ET | C0 | no-receipt | - | 5a469010264112c5 |
| U-M-0497 | IR.C0.20260921T180544Z.T2267U_S13A_READBACK_BINDING_RECONCILE.raw | 2026-09-21 14:05:44 ET | C0 | no-receipt | - | 877bfa6203729e3e |
| U-M-0498 | IR.C0.20260921T180755Z.T2268U_DDB_LIFT_S13B09_S13A.raw | 2026-09-21 14:07:55 ET | C0 | no-receipt | - | ff8b5cffc12a5837 |
| U-M-0499 | IR.C0.20260921T180826Z.T2268U_DDB_LIFT_REINFORCE.raw | 2026-09-21 14:08:26 ET | C0 | no-receipt | - | da8d5d52c47c1dc2 |
| U-M-0500 | IR.C0.20260921T181107Z.T2268U_S13B09_OPEN_ASSIGN_THEN_J0.raw | 2026-09-21 14:11:07 ET | C0 | no-receipt | - | ec40008c5c5087f8 |
| U-M-0501 | IR.C0.20260921T183232Z.T2268U_AWAIT_G0_J0_PREREQ_THEN_FREEZE.raw | 2026-09-21 14:32:32 ET | C0 | no-receipt | - | ace28ae9d0caad1a |
| U-M-0502 | IR.C0.20260921T183919Z.T2269U_RCA_T5_ATTEST_THEN_T4_T5.raw | 2026-09-21 14:39:19 ET | C0 | no-receipt | - | 00fed5e9b2e92669 |
| U-M-0503 | IR.C0.20260921T184126Z.T2269U_T1_CLEAR_COMPUTE_T4_SEAL_T5.raw | 2026-09-21 14:41:26 ET | C0 | no-receipt | - | e9decc377483d21b |
| U-M-0504 | IR.C0.20260921T184241Z.T2269U_RCA_P6_READBACK.raw | 2026-09-21 14:42:41 ET | C0 | no-receipt | - | 3aa604713f20089a |
| U-M-0505 | IR.C0.20260921T184632Z.T2269U_P6_PATH1_READBACK_AND_ADMIT.raw | 2026-09-21 14:46:32 ET | C0 | no-receipt | - | aa3bcb65256cf11b |
| U-M-0506 | IR.C0.20260921T184834Z.T2269U_ADMIT_PATH1_START_EXECUTE.raw | 2026-09-21 14:48:34 ET | C0 | no-receipt | - | 5ae5f7b41b313896 |
| U-M-0507 | IR.C0.20260921T185044Z.T2269U_AWAIT_G0_P0_NO_ATTEST.raw | 2026-09-21 14:50:44 ET | C0 | no-receipt | - | 4e1bfaf4df0e92a6 |
| U-M-0508 | IR.C0.20260921T215333Z.T2275U_READBACK_H0_P0_MISS.raw | 2026-09-21 17:53:33 ET | C0 | no-receipt | - | 2e9697a4471d1ebb |
| U-M-0509 | IR.C0.20260921T215531Z.T2275U_ONE_CUE_READBACK_H0_P0.raw | 2026-09-21 17:55:31 ET | C0 | no-receipt | - | f558aaab672eda53 |
| U-M-0510 | IR.C0.20260921T215532Z.raw | 2026-09-21 17:55:32 ET | C0 | receipt-not-delivered | SPOOL_ONLY | f558aaab672eda53 |
| U-M-0511 | IR.C0.20260921T215720Z.T2275U_ADMIT_P0_REFINED_MISS.raw | 2026-09-21 17:57:20 ET | C0 | no-receipt | - | 00a081bb5c41967a |
| U-M-0512 | IR.C0.20260921T215720Z.raw | 2026-09-21 17:57:20 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 00a081bb5c41967a |
| U-M-0513 | IR.C0.20260921T220114Z.T2275U_READBACK_G0_P0_GAP_OR_COMPLETE.raw | 2026-09-21 18:01:14 ET | C0 | no-receipt | - | 3370cbfd6bc0b67d |
| U-M-0514 | IR.C0.20260921T220115Z.raw | 2026-09-21 18:01:15 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 3370cbfd6bc0b67d |
| U-M-0515 | IR.C0.20260922T102339Z.card | 2026-09-22 06:23:39 ET | C0 | no-receipt | - | 845db09922d4081e |
| U-M-0516 | IR.C0.20260922T102356Z.card | 2026-09-22 06:23:56 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 4deebafac9480c14 |
| U-M-0517 | IR.C0.20260922T102447Z.card | 2026-09-22 06:24:47 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 328d8286b0c093ac |
| U-M-0518 | IR.C0.20260922T102736Z.card | 2026-09-22 06:27:36 ET | C0 | receipt-not-delivered | SPOOL_ONLY | ef6b6602c00298c0 |
| U-M-0519 | IR.C0.20260922T102743Z.card | 2026-09-22 06:27:43 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 23976026cd17a757 |
| U-M-0520 | IR.C0.20260922T110111Z.card | 2026-09-22 07:01:11 ET | C0 | no-receipt | - | ff3974ec9666e134 |
| U-M-0521 | IR.C0.20260922T110731Z.T2278U_READBACK_G0_P0_FIELD_MATRIX.raw | 2026-09-22 07:07:31 ET | C0 | no-receipt | - | d7d2ac24e72c3a3a |
| U-M-0522 | IR.C0.20260922T112045Z.T2279U_READBACK_THREE_VALIDATOR_ACCEPT.raw | 2026-09-22 07:20:45 ET | C0 | no-receipt | - | 9e99ac02f806be94 |
| U-M-0523 | IR.C0.20260922T112944Z.T2279U_READBACK_P0_CLOSED_P1_OPENED_THREE_SEAT.raw | 2026-09-22 07:29:44 ET | C0 | no-receipt | - | e7becba00b5cd632 |
| U-M-0524 | IR.C0.20260922T131202Z.card | 2026-09-22 09:12:02 ET | C0 | no-receipt | - | 1f91119aa8e24e49 |
| U-M-0525 | IR.C0.20260922T131212Z.card | 2026-09-22 09:12:12 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 992ad5487061e333 |
| U-M-0526 | IR.C0.20260922T183934Z.card | 2026-09-22 14:39:34 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 75dd49bb7acda56c |
| U-M-0527 | IR.C0.20260922T203721Z.card | 2026-09-22 16:37:21 ET | C0 | receipt-not-delivered | SPOOL_ONLY | fa696716e0e0654a |
| U-M-0528 | IR.C0.20260922T204807Z.card | 2026-09-22 16:48:07 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 73030addb0b2138d |
| U-M-0529 | IR.C0.20260922T204809Z.card | 2026-09-22 16:48:09 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 0fab7d121de745e4 |
| U-M-0530 | IR.C0.20260922T210740Z.card | 2026-09-22 17:07:40 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 742ca18e2830787f |
| U-M-0531 | IR.C0.20260923T103153Z.card | 2026-09-23 06:31:53 ET | C0 | receipt-not-delivered | SPOOL_ONLY | ffc090bdb977f64d |
| U-M-0532 | IR.C0.20260923T103320Z.raw | 2026-09-23 06:33:20 ET | C0 | receipt-not-delivered | SPOOL_ONLY | d6b7f0a89bdf783a |
| U-M-0533 | IR.C0.20260923T112809Z.raw | 2026-09-23 07:28:09 ET | C0 | receipt-not-delivered | SPOOL_ONLY | c98db388bcbc2ecd |
| U-M-0534 | IR.C0.20260923T113710Z.card | 2026-09-23 07:37:10 ET | C0 | receipt-not-delivered | SPOOL_ONLY | cd31cda8627e10d4 |
| U-M-0535 | IR.C0.20260923T113739Z.card | 2026-09-23 07:37:39 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 8963f7955311ecc9 |
| U-M-0536 | IR.C0.20260923T114222Z.T2298U_P6_RB_S0_COST_ACK.raw | 2026-09-23 07:42:22 ET | C0 | no-receipt | - | fd3f8f40bfb4abfa |
| U-M-0537 | IR.C0.20260923T114223Z.raw | 2026-09-23 07:42:23 ET | C0 | receipt-not-delivered | SPOOL_ONLY | fd3f8f40bfb4abfa |
| U-M-0538 | IR.C0.20260923T114539Z.T2300U_SEARCH_BEFORE_ABSENT_JOIN.raw | 2026-09-23 07:45:39 ET | C0 | no-receipt | - | cb74d27e0109e9c3 |
| U-M-0539 | IR.C0.20260923T114540Z.raw | 2026-09-23 07:45:40 ET | C0 | receipt-not-delivered | SPOOL_ONLY | cb74d27e0109e9c3 |
| U-M-0540 | IR.C0.20260923T120755Z.T2303U_S0_SUPERSEDE_RB.raw | 2026-09-23 08:07:55 ET | C0 | no-receipt | - | e8bfdd17f29ecc1e |
| U-M-0541 | IR.C0.20260923T120756Z.raw | 2026-09-23 08:07:56 ET | C0 | receipt-not-delivered | SPOOL_ONLY | e8bfdd17f29ecc1e |
| U-M-0542 | IR.C0.20260923T151952Z.raw | 2026-09-23 11:19:52 ET | C0 | receipt-not-delivered | SPOOL_ONLY | f3ba446a9429f3d9 |
| U-M-0543 | IR.C0.20260924T091432Z.card | 2026-09-24 05:14:32 ET | C0 | no-receipt | - | bf6f733d926c7f5e |
| U-M-0544 | IR.C0.20260924T091445Z.card | 2026-09-24 05:14:45 ET | C0 | receipt-not-delivered | SPOOL_ONLY | e016e81a61f9a276 |
| U-M-0545 | IR.C0.20260925T130212Z.raw.write | 2026-09-25 09:02:12 ET | C0 | no-receipt | - | 914f5392568abf2e |
| U-M-0546 | IR.C0.20260926T233456Z.raw.write | 2026-09-26 19:34:56 ET | C0 | no-receipt | - | 23c44a84c4b264f6 |
| U-M-0547 | IR.C0.20260927T113756Z.raw | 2026-09-27 07:37:56 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 2f1d353e05b62801 |
| U-M-0548 | IR.C0.20260927T140030Z.raw | 2026-09-27 10:00:30 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 81532e562b27792f |
| U-M-0549 | IR.C0.20260927T200826Z.raw | 2026-09-27 16:08:26 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 8eb7aebf1a065b14 |
| U-M-0550 | IR.C0.20260928T130728Z.card | 2026-09-28 09:07:28 ET | C0 | no-receipt | - | ceb69ef12df1d152 |
| U-M-0551 | IR.C0.20260928T130729Z.card | 2026-09-28 09:07:29 ET | C0 | no-receipt | - | c3ee9c385e27b3f3 |
| U-M-0552 | IR.C0.20260928T130730Z.card | 2026-09-28 09:07:30 ET | C0 | no-receipt | - | ec174e1503bd0806 |
| U-M-0553 | IR.C0.20260928T131017Z.card | 2026-09-28 09:10:17 ET | C0 | no-receipt | - | 9277c63fd911672a |
| U-M-0554 | IR.C0.20260928T131018Z.card | 2026-09-28 09:10:18 ET | C0 | no-receipt | - | aef499e695d2e3c3 |
| U-M-0555 | IR.C0.20260928T131023Z.card | 2026-09-28 09:10:23 ET | C0 | no-receipt | - | 2a55d7accf0b048c |
| U-M-0556 | IR.C0.20260928T131025Z.card | 2026-09-28 09:10:25 ET | C0 | no-receipt | - | d7d4d84c0437d584 |
| U-M-0557 | IR.C0.20260929T111309Z.raw | 2026-09-29 07:13:09 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 02b27e7706799585 |
| U-M-0558 | IR.C0.20260929T140156Z.raw | 2026-09-29 10:01:56 ET | C0 | receipt-not-delivered | SPOOL_ONLY | cf4eb5ccc87dce9d |
| U-M-0559 | IR.C0.20261003T212057Z.raw | 2026-10-03 17:20:57 ET | C0 | receipt-not-delivered | SPOOL_ONLY | b5a357ac7f0c9b99 |
| U-M-0560 | IR.C0.20261004T122310Z.raw | 2026-10-04 08:23:10 ET | C0 | receipt-not-delivered | SPOOL_ONLY | ef26e597b94bf8b3 |
| U-M-0561 | IR.C0.20261005T134317Z.raw.write | 2026-10-05 09:43:17 ET | C0 | no-receipt | - | 3c9f54b53d09ef87 |
| U-M-0562 | IR.C0.20261005T142653Z.raw.write | 2026-10-05 10:26:53 ET | C0 | no-receipt | - | 955bf3e1d7b4905d |
| U-M-0563 | IR.C0.20261005T145827Z.raw | 2026-10-05 10:58:27 ET | C0 | no-receipt | - | c49d583bdb7524b7 |
| U-M-0564 | IR.C0.20261005T145828Z.raw.write | 2026-10-05 10:58:28 ET | C0 | no-receipt | - | 89344a011c911d19 |
| U-M-0565 | IR.C0.20261005T150350Z.raw.write | 2026-10-05 11:03:50 ET | C0 | no-receipt | - | 359c06e8d6e596e7 |
| U-M-0566 | IR.C0.20261005T163434Z.raw | 2026-10-05 12:34:34 ET | C0 | no-receipt | - | 34ea428c8134a4c2 |
| U-M-0567 | IR.C0.20261005T163435Z.raw.write | 2026-10-05 12:34:35 ET | C0 | no-receipt | - | 0196513e2504f0b2 |
| U-M-0568 | IR.C0.20261005T164259Z.raw | 2026-10-05 12:42:59 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 454349e422f05297 |
| U-M-0569 | IR.C0.20261005T171907Z.raw.write | 2026-10-05 13:19:07 ET | C0 | no-receipt | - | fa2bfcd9a5b446bb |
| U-M-0570 | IR.C0.20261005T172042Z.raw | 2026-10-05 13:20:42 ET | C0 | no-receipt | - | a9f41da702706aea |
| U-M-0571 | IR.C0.20261005T172043Z.raw.write | 2026-10-05 13:20:43 ET | C0 | no-receipt | - | 08ef91821a32a3a4 |
| U-M-0572 | IR.C0.20261005T172047Z.raw.write | 2026-10-05 13:20:47 ET | C0 | no-receipt | - | 371ad4273393a53f |
| U-M-0573 | IR.C0.20261005T205817Z.raw | 2026-10-05 16:58:17 ET | C0 | no-receipt | - | 429e544f16c59d96 |
| U-M-0574 | IR.C0.20261005T205819Z.raw.write | 2026-10-05 16:58:19 ET | C0 | no-receipt | - | a2ef1b19ec747cea |
| U-M-0575 | IR.C0.20261005T211911Z.raw.write | 2026-10-05 17:19:11 ET | C0 | no-receipt | - | e641c21fd93b25cb |
| U-M-0576 | IR.C0.20261005T212105Z.raw | 2026-10-05 17:21:05 ET | C0 | no-receipt | - | 0c510388b884590a |
| U-M-0577 | IR.C0.20261005T214606Z.card | 2026-10-05 17:46:06 ET | C0 | no-receipt | - | 208e919a3d63af8f |
| U-M-0578 | IR.C0.20261005T214629Z.card | 2026-10-05 17:46:29 ET | C0 | no-receipt | - | 2307b03887cb172d |
| U-M-0579 | IR.C0.20261108T123116Z.raw | 2026-11-08 07:31:16 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 6f47fd35469c85db |
| U-M-0580 | IR.C0.20261108T124347Z.raw | 2026-11-08 07:43:47 ET | C0 | receipt-not-delivered | SPOOL_ONLY | 5e4347abab4da750 |
| U-M-0581 | IR.C0.S13B08_REMATCH_AFTER_A1_REOBS.20260913T161633Z.write | 2026-09-13 12:16:33 ET | C0 | no-receipt | - | d25af4a9d166c666 |
| U-M-0582 | IR.C1.20260905T001906Z.card | 2026-09-04 20:19:06 ET | C1 | no-receipt | - | a36cfa901af5aae8 |
| U-M-0583 | IR.C1.20260905T002447Z.card | 2026-09-04 20:24:47 ET | C1 | no-receipt | - | a28b97761482db2d |
| U-M-0584 | IR.C1.20260905T002452Z.card | 2026-09-04 20:24:52 ET | C1 | no-receipt | - | 101dfa557f52e03e |
| U-M-0585 | IR.C1.20260905T002458Z.card | 2026-09-04 20:24:58 ET | C1 | no-receipt | - | 6aebff0f910429f2 |
| U-M-0586 | IR.C1.20260905T002702Z.card | 2026-09-04 20:27:02 ET | C1 | no-receipt | - | d66fc0f65be13c25 |
| U-M-0587 | IR.C1.20260905T004719Z.card | 2026-09-04 20:47:19 ET | C1 | no-receipt | - | b5c0c529a36a9c59 |
| U-M-0588 | IR.C1.20260905T004924Z.card | 2026-09-04 20:49:24 ET | C1 | no-receipt | - | 4cb6520a42fbd58d |
| U-M-0589 | IR.C1.20260905T010059Z.card | 2026-09-04 21:00:59 ET | C1 | no-receipt | - | 39c103b2e61942b7 |
| U-M-0590 | IR.C1.20260905T104549Z.card | 2026-09-05 06:45:49 ET | C1 | no-receipt | - | e512a65bd9496885 |
| U-M-0591 | IR.C1.20260905T140237Z.card.write | 2026-09-05 10:02:37 ET | C1 | no-receipt | - | 25657681c54a7abf |
| U-M-0592 | IR.C1.20260905T165824Z.card | 2026-09-05 12:58:24 ET | C1 | no-receipt | - | d341272089ba8ccd |
| U-M-0593 | IR.C1.20260905T220609Z.card | 2026-09-05 18:06:09 ET | C1 | no-receipt | - | 3b5a716f7036f854 |
| U-M-0594 | IR.C1.20260905T220742Z.card | 2026-09-05 18:07:42 ET | C1 | no-receipt | - | 1ca956d969465f7a |
| U-M-0595 | IR.C1.20260905T222002Z.card | 2026-09-05 18:20:02 ET | C1 | no-receipt | - | 9e2076d1c1e52dba |
| U-M-0596 | IR.C1.20260905T225815Z.card | 2026-09-05 18:58:15 ET | C1 | no-receipt | - | c3bfb7b2fad6f21e |
| U-M-0597 | IR.C1.20260905T232918Z.card | 2026-09-05 19:29:18 ET | C1 | no-receipt | - | 2d3ee8735e09e52d |
| U-M-0598 | IR.C1.20260906T193610Z.card | 2026-09-06 15:36:10 ET | C1 | no-receipt | - | 74184dc097556040 |
| U-M-0599 | IR.C1.20260906T194555Z.card | 2026-09-06 15:45:55 ET | C1 | no-receipt | - | 7111eb99a6b909eb |
| U-M-0600 | IR.C1.20260906T214244Z.card | 2026-09-06 17:42:44 ET | C1 | no-receipt | - | 00667db10097ac13 |
| U-M-0601 | IR.C1.20260906T214252Z.card | 2026-09-06 17:42:52 ET | C1 | no-receipt | - | aa3259be13626dba |
| U-M-0602 | IR.C1.20260907T093827Z.card.write | 2026-09-07 05:38:27 ET | C1 | no-receipt | - | ad3e434162bdbfa6 |
| U-M-0603 | IR.C1.20260907T190416Z.card | 2026-09-07 15:04:16 ET | C1 | no-receipt | - | 63ac8295abdefbf2 |
| U-M-0604 | IR.C1.20260907T210639Z.raw.write | 2026-09-07 17:06:39 ET | C1 | no-receipt | - | 47b1dce026134c2d |
| U-M-0605 | IR.C1.20260907T213115Z.card | 2026-09-07 17:31:15 ET | C1 | no-receipt | - | fb53f334bbde9eb6 |
| U-M-0606 | IR.C1.20260907T213230Z.card | 2026-09-07 17:32:30 ET | C1 | no-receipt | - | 0098aadf6a3088ff |
| U-M-0607 | IR.C1.20260907T231253Z.card | 2026-09-07 19:12:53 ET | C1 | no-receipt | - | 439966538aaf0616 |
| U-M-0608 | IR.C1.20260909T233444Z.card | 2026-09-09 19:34:44 ET | C1 | no-receipt | - | 0558b0aa331b8ab8 |
| U-M-0609 | IR.C1.20260911T200320Z.card | 2026-09-11 16:03:20 ET | C1 | no-receipt | - | 74d9d5ef6c8410ea |
| U-M-0610 | IR.C1.20260911T200443Z.card | 2026-09-11 16:04:43 ET | C1 | no-receipt | - | 77cbccacb82f4619 |
| U-M-0611 | IR.C1.20260911T231603Z.raw.write | 2026-09-11 19:16:03 ET | C1 | no-receipt | - | e9b946ab1d18dab5 |
| U-M-0612 | IR.C1.20260911T232313Z.raw.write | 2026-09-11 19:23:13 ET | C1 | no-receipt | - | f62a1052516d0605 |
| U-M-0613 | IR.C1.20260913T010300Z.pointer.json | 2026-09-12 21:03:00 ET | C1 | no-receipt | - | c04adc650fa04b01 |
| U-M-0614 | IR.C1.20260913T010300Z.raw | 2026-09-12 21:03:00 ET | C1 | no-receipt | - | 84f6a55167d0aa46 |
| U-M-0615 | IR.C1.20260913T010420Z.raw | 2026-09-12 21:04:20 ET | C1 | no-receipt | - | 6142aa621063a936 |
| U-M-0616 | IR.C1.20260913T010500Z.raw | 2026-09-12 21:05:00 ET | C1 | no-receipt | - | da6e6e9106ef2435 |
| U-M-0617 | IR.C1.20260913T011720Z.raw | 2026-09-12 21:17:20 ET | C1 | no-receipt | - | 68e9c07b5ac1af94 |
| U-M-0618 | IR.C1.20260913T105502Z.raw | 2026-09-13 06:55:02 ET | C1 | no-receipt | - | 6c8c833de8a4cb61 |
| U-M-0619 | IR.C1.20260913T105507Z.raw | 2026-09-13 06:55:07 ET | C1 | receipt-not-delivered | TERMINAL_FAIL | 6c8c833de8a4cb61 |
| U-M-0620 | IR.C1.20260913T105600Z.raw | 2026-09-13 06:56:00 ET | C1 | no-receipt | - | e049678add07aaab |
| U-M-0621 | IR.C1.20260913T115941Z.raw | 2026-09-13 07:59:41 ET | C1 | no-receipt | - | 1e91259a3bf13eac |
| U-M-0622 | IR.C1.20260913T131717Z.raw | 2026-09-13 09:17:17 ET | C1 | no-receipt | - | 0570e72779a3d896 |
| U-M-0623 | IR.C1.20260913T134804Z.raw | 2026-09-13 09:48:04 ET | C1 | no-receipt | - | fc0a99b10018e8d7 |
| U-M-0624 | IR.C1.20260913T140957Z.raw | 2026-09-13 10:09:57 ET | C1 | no-receipt | - | c57c9316408150f7 |
| U-M-0625 | IR.C1.20260913T142248Z.raw | 2026-09-13 10:22:48 ET | C1 | no-receipt | - | 12827fc124e6a4f6 |
| U-M-0626 | IR.C1.20260913T144008Z.raw | 2026-09-13 10:40:08 ET | C1 | no-receipt | - | 3910885a6ff862e1 |
| U-M-0627 | IR.C1.20260913T144921Z.raw | 2026-09-13 10:49:21 ET | C1 | no-receipt | - | 2aa9d043aeded138 |
| U-M-0628 | IR.C1.20260913T151318Z.raw | 2026-09-13 11:13:18 ET | C1 | no-receipt | - | 3a0617f880fd21bd |
| U-M-0629 | IR.C1.20260913T173951Z.raw | 2026-09-13 13:39:51 ET | C1 | no-receipt | - | f49833443d5f209c |
| U-M-0630 | IR.C1.20260913T192418Z | 2026-09-13 15:24:18 ET | C1 | no-receipt | - | b0c4a5e2bb1567d3 |
| U-M-0631 | IR.C1.20260913T193116Z.raw | 2026-09-13 15:31:16 ET | C1 | receipt-not-delivered | TERMINAL_FAIL | b0c4a5e2bb1567d3 |
| U-M-0632 | IR.C1.20260913T221728Z.raw.write | 2026-09-13 18:17:28 ET | C1 | no-receipt | - | 6bb7dc1573767447 |
| U-M-0633 | IR.C1.20260913T221816Z.raw.write | 2026-09-13 18:18:16 ET | C1 | no-receipt | - | 599e305fa8f329e6 |
| U-M-0634 | IR.C1.20260913T221842Z.raw.write | 2026-09-13 18:18:42 ET | C1 | no-receipt | - | 815409c4e4a5daad |
| U-M-0635 | IR.C1.20260915T141703Z.card | 2026-09-15 10:17:03 ET | C1 | no-receipt | - | cc7f9a3beb4d15d0 |
| U-M-0636 | IR.C1.20260928T130728Z.card | 2026-09-28 09:07:28 ET | C1 | no-receipt | - | 30efa29fbe868664 |
| U-M-0637 | IR.C1.20260928T131023Z.card | 2026-09-28 09:10:23 ET | C1 | no-receipt | - | e9bf575142970c46 |
| U-M-0638 | IR.C1.S13B08_ADOPT_PASSING_SHADOW.20260913T163512Z.raw | 2026-09-13 12:35:12 ET | C1 | no-receipt | - | a33f764fdc5d44cb |
| U-M-0639 | IR.C2.20260905T001906Z.card | 2026-09-04 20:19:06 ET | C2 | no-receipt | - | 737b74748ca66ddf |
| U-M-0640 | IR.C2.20260905T002447Z.card | 2026-09-04 20:24:47 ET | C2 | no-receipt | - | 6af9794edbddf1f6 |
| U-M-0641 | IR.C2.20260905T002452Z.card | 2026-09-04 20:24:52 ET | C2 | no-receipt | - | ef54b58316c7177b |
| U-M-0642 | IR.C2.20260905T002458Z.card | 2026-09-04 20:24:58 ET | C2 | no-receipt | - | ae99a3e712e175e1 |
| U-M-0643 | IR.C2.20260905T002702Z.card | 2026-09-04 20:27:02 ET | C2 | no-receipt | - | e762394192f9bafe |
| U-M-0644 | IR.C2.20260905T004720Z.card | 2026-09-04 20:47:20 ET | C2 | no-receipt | - | 6b85f7e670fbc122 |
| U-M-0645 | IR.C2.20260905T004924Z.card | 2026-09-04 20:49:24 ET | C2 | no-receipt | - | e68548345466ab3f |
| U-M-0646 | IR.C2.20260905T010100Z.card | 2026-09-04 21:01:00 ET | C2 | no-receipt | - | 580c0174f09aa664 |
| U-M-0647 | IR.C2.20260905T104550Z.card | 2026-09-05 06:45:50 ET | C2 | no-receipt | - | dc94a5dd7220673a |
| U-M-0648 | IR.C2.20260905T132024Z.card | 2026-09-05 09:20:24 ET | C2 | no-receipt | - | bb20d95c51e9a588 |
| U-M-0649 | IR.C2.20260905T165825Z.card | 2026-09-05 12:58:25 ET | C2 | no-receipt | - | 38bd0ea0f860bd54 |
| U-M-0650 | IR.C2.20260905T220609Z.card | 2026-09-05 18:06:09 ET | C2 | no-receipt | - | c4a7a849c80fa346 |
| U-M-0651 | IR.C2.20260905T220743Z.card | 2026-09-05 18:07:43 ET | C2 | no-receipt | - | 4b20cddc7b9e041f |
| U-M-0652 | IR.C2.20260905T222002Z.card | 2026-09-05 18:20:02 ET | C2 | no-receipt | - | 313418e58fe0c5c4 |
| U-M-0653 | IR.C2.20260905T225815Z.card | 2026-09-05 18:58:15 ET | C2 | no-receipt | - | a08776c11075e517 |
| U-M-0654 | IR.C2.20260905T232918Z.card | 2026-09-05 19:29:18 ET | C2 | no-receipt | - | 269f47cab04faa76 |
| U-M-0655 | IR.C2.20260906T193610Z.card | 2026-09-06 15:36:10 ET | C2 | no-receipt | - | 482c5a39506b54aa |
| U-M-0656 | IR.C2.20260906T194555Z.card | 2026-09-06 15:45:55 ET | C2 | no-receipt | - | 3c7d4855d6e013fa |
| U-M-0657 | IR.C2.20260906T214245Z.card | 2026-09-06 17:42:45 ET | C2 | no-receipt | - | baae485a141b1130 |
| U-M-0658 | IR.C2.20260906T214252Z.card | 2026-09-06 17:42:52 ET | C2 | no-receipt | - | 41a9ec31889a922b |
| U-M-0659 | IR.C2.20260907T093828Z.card.write | 2026-09-07 05:38:28 ET | C2 | no-receipt | - | 1fe3df316dffb6c9 |
| U-M-0660 | IR.C2.20260907T210640Z.raw.write | 2026-09-07 17:06:40 ET | C2 | no-receipt | - | 54fb7bbdb4adae33 |
| U-M-0661 | IR.C2.20260911T200443Z.card | 2026-09-11 16:04:43 ET | C2 | no-receipt | - | e4538125f3204ef6 |
| U-M-0662 | IR.C2.20260913T140957Z | 2026-09-13 10:09:57 ET | C2 | receipt-not-delivered | FAIL | b8efed369c13b983 |
| U-M-0663 | IR.C2.20260913T140957Z.raw | 2026-09-13 10:09:57 ET | C2 | no-receipt | - | b8efed369c13b983 |
| U-M-0664 | IR.C2.20260913T141501Z | 2026-09-13 10:15:01 ET | C2 | receipt-not-delivered | FAIL | 80ebe72a6ddc7fa3 |
| U-M-0665 | IR.C2.20260913T141501Z.raw | 2026-09-13 10:15:01 ET | C2 | no-receipt | - | 80ebe72a6ddc7fa3 |
| U-M-0666 | IR.G0.20260905T001906Z.card | 2026-09-04 20:19:06 ET | G0 | no-receipt | - | 1afb0f69e30cfaa8 |
| U-M-0667 | IR.G0.20260905T002447Z.card | 2026-09-04 20:24:47 ET | G0 | no-receipt | - | 744997195cdfcb0f |
| U-M-0668 | IR.G0.20260905T002452Z.card | 2026-09-04 20:24:52 ET | G0 | no-receipt | - | 03bb6be50f3dfbb0 |
| U-M-0669 | IR.G0.20260905T002457Z.card | 2026-09-04 20:24:57 ET | G0 | no-receipt | - | f132bbdf9e029e9b |
| U-M-0670 | IR.G0.20260905T002702Z.card | 2026-09-04 20:27:02 ET | G0 | no-receipt | - | f9ba9005dca93f9b |
| U-M-0671 | IR.G0.20260905T004719Z.card | 2026-09-04 20:47:19 ET | G0 | no-receipt | - | f0aac61e986cda18 |
| U-M-0672 | IR.G0.20260905T004720Z.card | 2026-09-04 20:47:20 ET | G0 | no-receipt | - | 055e8214922e24f5 |
| U-M-0673 | IR.G0.20260905T004757Z.card | 2026-09-04 20:47:57 ET | G0 | no-receipt | - | c69a98ecfe5135f4 |
| U-M-0674 | IR.G0.20260905T004923Z.card | 2026-09-04 20:49:23 ET | G0 | no-receipt | - | 59162614fa960c66 |
| U-M-0675 | IR.G0.20260905T004924Z.card | 2026-09-04 20:49:24 ET | G0 | no-receipt | - | 0a91cb79c4ef4c3e |
| U-M-0676 | IR.G0.20260905T010059Z.card | 2026-09-04 21:00:59 ET | G0 | no-receipt | - | 3713ee210e5ffaaa |
| U-M-0677 | IR.G0.20260905T010100Z.card | 2026-09-04 21:01:00 ET | G0 | no-receipt | - | cda57a364ef62dd0 |
| U-M-0678 | IR.G0.20260905T013025Z.card | 2026-09-04 21:30:25 ET | G0 | no-receipt | - | 124bccebc32d1d18 |
| U-M-0679 | IR.G0.20260905T022950Z.card | 2026-09-04 22:29:50 ET | G0 | no-receipt | - | 08b2bd1aa086be67 |
| U-M-0680 | IR.G0.20260905T104549Z.card | 2026-09-05 06:45:49 ET | G0 | no-receipt | - | d4ec6047786955e4 |
| U-M-0681 | IR.G0.20260905T165824Z.card | 2026-09-05 12:58:24 ET | G0 | no-receipt | - | 781c09416018ec64 |
| U-M-0682 | IR.G0.20260905T220609Z.card | 2026-09-05 18:06:09 ET | G0 | no-receipt | - | 33398750e516d8a1 |
| U-M-0683 | IR.G0.20260905T220742Z.card | 2026-09-05 18:07:42 ET | G0 | no-receipt | - | a9f14d9dc306e84f |
| U-M-0684 | IR.G0.20260905T220743Z.card | 2026-09-05 18:07:43 ET | G0 | no-receipt | - | b3a6fcf82d84d8a9 |
| U-M-0685 | IR.G0.20260905T222002Z.card | 2026-09-05 18:20:02 ET | G0 | no-receipt | - | 511e700ca5f3c25c |
| U-M-0686 | IR.G0.20260905T225814Z.card | 2026-09-05 18:58:14 ET | G0 | no-receipt | - | 522633600157e3e2 |
| U-M-0687 | IR.G0.20260905T232918Z.card | 2026-09-05 19:29:18 ET | G0 | no-receipt | - | 5319e8c75f7f65e4 |
| U-M-0688 | IR.G0.20260906T170724Z.card | 2026-09-06 13:07:24 ET | G0 | no-receipt | - | 92d781585e545b11 |
| U-M-0689 | IR.G0.20260906T170912Z.card | 2026-09-06 13:09:12 ET | G0 | no-receipt | - | 91a20683ef8f9274 |
| U-M-0690 | IR.G0.20260906T182053Z.card | 2026-09-06 14:20:53 ET | G0 | no-receipt | - | 562cebbdba1e165d |
| U-M-0691 | IR.G0.20260906T193530Z.card | 2026-09-06 15:35:30 ET | G0 | no-receipt | - | 8f77b7cf33680502 |
| U-M-0692 | IR.G0.20260906T193533Z.card | 2026-09-06 15:35:33 ET | G0 | no-receipt | - | d7d67b47cfeb326c |
| U-M-0693 | IR.G0.20260906T193610Z.card | 2026-09-06 15:36:10 ET | G0 | no-receipt | - | b5b59045b7be83eb |
| U-M-0694 | IR.G0.20260906T194554Z.card | 2026-09-06 15:45:54 ET | G0 | no-receipt | - | 0cc7c0fe4f4c6a82 |
| U-M-0695 | IR.G0.20260906T214244Z.card | 2026-09-06 17:42:44 ET | G0 | no-receipt | - | ecad44f7bef5b251 |
| U-M-0696 | IR.G0.20260906T214251Z.card | 2026-09-06 17:42:51 ET | G0 | no-receipt | - | 7f651e59ad9ce658 |
| U-M-0697 | IR.G0.20260906T225728Z.card.write | 2026-09-06 18:57:28 ET | G0 | no-receipt | - | 489163e96f7d5040 |
| U-M-0698 | IR.G0.20260906T234938Z.card | 2026-09-06 19:49:38 ET | G0 | no-receipt | - | 34b8fbf788c029da |
| U-M-0699 | IR.G0.20260906T234947Z.card | 2026-09-06 19:49:47 ET | G0 | no-receipt | - | 7e1f14d44ae66fe1 |
| U-M-0700 | IR.G0.20260908T194231Z.card | 2026-09-08 15:42:31 ET | G0 | no-receipt | - | 0af2a3dd66bea8a3 |
| U-M-0701 | IR.G0.20260909T155130Z.card | 2026-09-09 11:51:30 ET | G0 | no-receipt | - | eb837b4d961cef57 |
| U-M-0702 | IR.G0.20260909T171344Z.card | 2026-09-09 13:13:44 ET | G0 | no-receipt | - | c65b9f6395a0833a |
| U-M-0703 | IR.G0.20260909T171824Z.card | 2026-09-09 13:18:24 ET | G0 | no-receipt | - | 90d615dd3517991d |
| U-M-0704 | IR.G0.20260909T232932Z.card | 2026-09-09 19:29:32 ET | G0 | no-receipt | - | 5ea4bd356c9ff226 |
| U-M-0705 | IR.G0.20260909T233445Z.card | 2026-09-09 19:34:45 ET | G0 | no-receipt | - | 33e00e651207ec3c |
| U-M-0706 | IR.G0.20260910T120720Z.raw | 2026-09-10 08:07:20 ET | G0 | no-receipt | - | 504f160bbfd225bb |
| U-M-0707 | IR.G0.20260910T120746Z.raw | 2026-09-10 08:07:46 ET | G0 | receipt-not-delivered | TERMINAL_FAIL | a5d8e4c7df30949e |
| U-M-0708 | IR.G0.20260911T104745Z.raw.write | 2026-09-11 06:47:45 ET | G0 | no-receipt | - | d5636ac974c14ccc |
| U-M-0709 | IR.G0.20260911T193806Z.raw | 2026-09-11 15:38:06 ET | G0 | no-receipt | - | 205c259432643e57 |
| U-M-0710 | IR.G0.20260911T193905Z.card | 2026-09-11 15:39:05 ET | G0 | no-receipt | - | 514de5979d063081 |
| U-M-0711 | IR.G0.20260911T193927Z.raw.write | 2026-09-11 15:39:27 ET | G0 | no-receipt | - | f6adbae0cd634760 |
| U-M-0712 | IR.G0.20260911T200442Z.card | 2026-09-11 16:04:42 ET | G0 | no-receipt | - | e878343aec2b5b6e |
| U-M-0713 | IR.G0.20260912T181334Z.raw | 2026-09-12 14:13:34 ET | G0 | no-receipt | - | f3d7cd3ccf3b0b36 |
| U-M-0714 | IR.G0.20260912T181346Z.raw.write | 2026-09-12 14:13:46 ET | G0 | no-receipt | - | 1664c59f636bb2c6 |
| U-M-0715 | IR.G0.20260912T185135Z.raw.write | 2026-09-12 14:51:35 ET | G0 | no-receipt | - | 2c4b8cfa8276be90 |
| U-M-0716 | IR.G0.20260912T191808Z.raw.write | 2026-09-12 15:18:08 ET | G0 | no-receipt | - | 555e4037c0f5742a |
| U-M-0717 | IR.G0.20260912T195556Z.write | 2026-09-12 15:55:56 ET | G0 | no-receipt | - | e7860099c160d40b |
| U-M-0718 | IR.G0.20260912T204415Z.write | 2026-09-12 16:44:15 ET | G0 | no-receipt | - | ade73ee7b8189310 |
| U-M-0719 | IR.G0.20260912T204505Z.raw.write | 2026-09-12 16:45:05 ET | G0 | no-receipt | - | 0be88feecaab55f6 |
| U-M-0720 | IR.G0.20260912T212750Z.raw.write | 2026-09-12 17:27:50 ET | G0 | no-receipt | - | 5a5fb452123bbeb8 |
| U-M-0721 | IR.G0.20260912T214105Z.raw.write | 2026-09-12 17:41:05 ET | G0 | no-receipt | - | 315e01eea6d4da8c |
| U-M-0722 | IR.G0.20260912T221208Z.write | 2026-09-12 18:12:08 ET | G0 | no-receipt | - | bfaa8ebc7f3905a7 |
| U-M-0723 | IR.G0.20260912T221408Z.raw | 2026-09-12 18:14:08 ET | G0 | receipt-not-delivered | SPOOL_ONLY | e61f42a114bad3ce |
| U-M-0724 | IR.G0.20260913T102420Z.card | 2026-09-13 06:24:20 ET | G0 | receipt-not-delivered | TERMINAL_FAIL | 8da4b96bab48e967 |
| U-M-0725 | IR.G0.20260913T102523Z.card | 2026-09-13 06:25:23 ET | G0 | receipt-not-delivered | TERMINAL_FAIL | b299f73a432411b7 |
| U-M-0726 | IR.G0.20260913T102703Z.card | 2026-09-13 06:27:03 ET | G0 | receipt-not-delivered | TERMINAL_FAIL | 6df44dd06a5f7782 |
| U-M-0727 | IR.G0.20260913T105824Z.card | 2026-09-13 06:58:24 ET | G0 | no-receipt | - | 8545f0fff6fa0d92 |
| U-M-0728 | IR.G0.20260913T105832Z.card | 2026-09-13 06:58:32 ET | G0 | no-receipt | - | d5f630a69d1ac913 |
| U-M-0729 | IR.G0.20260913T115941Z.raw | 2026-09-13 07:59:41 ET | G0 | no-receipt | - | 29a4031b240650d1 |
| U-M-0730 | IR.G0.20260913T131717Z.raw | 2026-09-13 09:17:17 ET | G0 | no-receipt | - | 32666f6d05bec191 |
| U-M-0731 | IR.G0.20260913T140957Z.raw | 2026-09-13 10:09:57 ET | G0 | no-receipt | - | fa05fc4f4b4cb013 |
| U-M-0732 | IR.G0.20260913T141501Z.raw | 2026-09-13 10:15:01 ET | G0 | no-receipt | - | f35f6d9d068adbaa |
| U-M-0733 | IR.G0.20260913T142248Z.raw | 2026-09-13 10:22:48 ET | G0 | no-receipt | - | 547d4b5762cb1b12 |
| U-M-0734 | IR.G0.20260913T144008Z.raw | 2026-09-13 10:40:08 ET | G0 | no-receipt | - | cf6d668b5d02331a |
| U-M-0735 | IR.G0.20260913T144921Z.raw | 2026-09-13 10:49:21 ET | G0 | no-receipt | - | 76b8482ea6363300 |
| U-M-0736 | IR.G0.20260913T152124Z.raw | 2026-09-13 11:21:24 ET | G0 | no-receipt | - | 779ff4d7228de415 |
| U-M-0737 | IR.G0.20260913T154946Z.raw | 2026-09-13 11:49:46 ET | G0 | no-receipt | - | c2708e2c08307c89 |
| U-M-0738 | IR.G0.20260913T161749Z | 2026-09-13 12:17:49 ET | G0 | receipt-not-delivered | DISK_STAGED_NOT_INJECTED | 0c4194f43747b705 |
| U-M-0739 | IR.G0.20260913T161749Z.raw | 2026-09-13 12:17:49 ET | G0 | no-receipt | - | 0c4194f43747b705 |
| U-M-0740 | IR.G0.20260913T161944Z.raw | 2026-09-13 12:19:44 ET | G0 | no-receipt | - | 8fd54cb78d3a3e4c |
| U-M-0741 | IR.G0.20260913T171452Z.raw | 2026-09-13 13:14:52 ET | G0 | no-receipt | - | df08740747df26b2 |
| U-M-0742 | IR.G0.20260913T171646Z.raw | 2026-09-13 13:16:46 ET | G0 | no-receipt | - | 39031a70caf910ac |
| U-M-0743 | IR.G0.20260913T173951Z.raw | 2026-09-13 13:39:51 ET | G0 | no-receipt | - | 2a044796e0c11ffe |
| U-M-0744 | IR.G0.20260913T192418Z | 2026-09-13 15:24:18 ET | G0 | no-receipt | - | 200520e7d5ce17ae |
| U-M-0745 | IR.G0.20260913T193116Z.raw | 2026-09-13 15:31:16 ET | G0 | receipt-not-delivered | TERMINAL_FAIL | 200520e7d5ce17ae |
| U-M-0746 | IR.G0.20260913T202617Z.G0_CONSUME_DELTA.raw | 2026-09-13 16:26:17 ET | G0 | no-receipt | - | 444a59534c099ea6 |
| U-M-0747 | IR.G0.20260913T203327Z.GATE1_CUSTODY_BIND_CONSUME_DELTA.raw | 2026-09-13 16:33:27 ET | G0 | no-receipt | - | b1b3abaad728f90b |
| U-M-0748 | IR.G0.20260913T233216Z.raw | 2026-09-13 19:32:16 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 95f4456b241a2f56 |
| U-M-0749 | IR.G0.20260913T234327Z.raw | 2026-09-13 19:43:27 ET | G0 | receipt-not-delivered | SPOOL_ONLY | acaff9177fff1a98 |
| U-M-0750 | IR.G0.20260915T000700Z.B6_FRESH_ADMIT_SUCCESSOR_a4213fe3.write | 2026-09-14 20:07:00 ET | G0 | no-receipt | - | 5bafb32a1abaf8dc |
| U-M-0751 | IR.G0.20260915T141702Z.card | 2026-09-15 10:17:02 ET | G0 | no-receipt | - | 25221c9386d103a5 |
| U-M-0752 | IR.G0.20260915T165436Z.raw | 2026-09-15 12:54:36 ET | G0 | receipt-not-delivered | EFFECT_UNKNOWN | e9bd7aeb8f3b71f6 |
| U-M-0753 | IR.G0.20260915T170314Z.raw | 2026-09-15 13:03:14 ET | G0 | receipt-not-delivered | EFFECT_UNKNOWN | 35bb6645f29c5259 |
| U-M-0754 | IR.G0.20260915T170816Z.raw.write | 2026-09-15 13:08:16 ET | G0 | no-receipt | - | d8a5be134ce8430d |
| U-M-0755 | IR.G0.20260915T232533Z.raw | 2026-09-15 19:25:33 ET | G0 | receipt-not-delivered | EFFECT_UNKNOWN | f6467e365737f506 |
| U-M-0756 | IR.G0.20260915T234802Z.raw | 2026-09-15 19:48:02 ET | G0 | receipt-not-delivered | SENT_UNCONFIRMED | 6564556553f0e15e |
| U-M-0757 | IR.G0.20260917T140306Z.AGNG1_REISSUE_ADMIT_WITH_OWNER_YES_FIRST_RUN | 2026-09-17 10:03:06 ET | G0 | no-receipt | - | 36f1cc1520b712ca |
| U-M-0758 | IR.G0.20260917T140655Z.card | 2026-09-17 10:06:55 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 3a645bffe2efb114 |
| U-M-0759 | IR.G0.20260917T140722Z.card | 2026-09-17 10:07:22 ET | G0 | receipt-not-delivered | SPOOL_ONLY | d6d0af90d64fb06a |
| U-M-0760 | IR.G0.20260917T140748Z.card | 2026-09-17 10:07:48 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 2ce69cb9c1e8d606 |
| U-M-0761 | IR.G0.20260917T140817Z.card | 2026-09-17 10:08:17 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 52ef4b23418f70a9 |
| U-M-0762 | IR.G0.20260917T140820Z.card | 2026-09-17 10:08:20 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 52237630f6897676 |
| U-M-0763 | IR.G0.20260917T151227Z.raw | 2026-09-17 11:12:27 ET | G0 | receipt-not-delivered | SPOOL_ONLY | d2ff9ba92f1fb001 |
| U-M-0764 | IR.G0.20260917T160129Z.raw | 2026-09-17 12:01:29 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 478628d1aca06bbd |
| U-M-0765 | IR.G0.20260918T113144Z.card | 2026-09-18 07:31:44 ET | G0 | receipt-not-delivered | SPOOL_ONLY | f5301dd9792415e8 |
| U-M-0766 | IR.G0.20260918T121419Z.raw | 2026-09-18 08:14:19 ET | G0 | receipt-not-delivered | SPOOL_ONLY | f5d59382a64f4f7f |
| U-M-0767 | IR.G0.20260918T125255Z.raw | 2026-09-18 08:52:55 ET | G0 | receipt-not-delivered | SPOOL_ONLY | a020b8f527f3ca43 |
| U-M-0768 | IR.G0.20260918T141005Z.OWNER_HOLD_RESOURCE_WAIT.raw | 2026-09-18 10:10:05 ET | G0 | no-receipt | - | 92d434ec95bfb937 |
| U-M-0769 | IR.G0.20260918T152924Z.AGNG1_COMPLETE_FIRST_RUN_EXPORT | 2026-09-18 11:29:24 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 762900174a85e340 |
| U-M-0770 | IR.G0.20260920T191300Z.OWNER_EXPORT_APPROVE_YES_t2257u.raw | 2026-09-20 15:13:00 ET | G0 | no-receipt | - | 3c4ea8467c18d057 |
| U-M-0771 | IR.G0.20260921T115201Z.card | 2026-09-21 07:52:01 ET | G0 | no-receipt | - | 7a032368cec7e13e |
| U-M-0772 | IR.G0.20260921T115219Z.card | 2026-09-21 07:52:19 ET | G0 | no-receipt | - | b5614b6ef6f263fa |
| U-M-0773 | IR.G0.20260921T115220Z.card | 2026-09-21 07:52:20 ET | G0 | receipt-not-delivered | SPOOL_ONLY | c9cd56a78ec90619 |
| U-M-0774 | IR.G0.20260921T164806Z.T2266U_REGISTER_CRITICAL_MAP_ACTIVE.raw | 2026-09-21 12:48:06 ET | G0 | no-receipt | - | 29f1d5877ccce260 |
| U-M-0775 | IR.G0.20260921T165350Z.T2266U_STEP3A_S13A_BINDING_RECONCILE.raw | 2026-09-21 12:53:50 ET | G0 | no-receipt | - | 9491a04c6fa1ca00 |
| U-M-0776 | IR.G0.20260921T175357Z.T2268U_PROMOTE_CANONICALIZE_AGNG2_10bdcf86.raw | 2026-09-21 13:53:57 ET | G0 | no-receipt | - | 6513e384fecc07f1 |
| U-M-0777 | IR.G0.20260921T180755Z.T2268U_DDB_LIFT_S13B09.raw | 2026-09-21 14:07:55 ET | G0 | no-receipt | - | 3fbd93d04f619b4d |
| U-M-0778 | IR.G0.20260921T180826Z.T2268U_DDB_LIFT_S13B09_RETRY.raw | 2026-09-21 14:08:26 ET | G0 | no-receipt | - | 10d07989b7dd0459 |
| U-M-0779 | IR.G0.20260921T181107Z.T2268U_S13B09_SUPPORT_A0_AUDIT.raw | 2026-09-21 14:11:07 ET | G0 | no-receipt | - | a2438988f13ba698 |
| U-M-0780 | IR.G0.20260921T182933Z.raw | 2026-09-21 14:29:33 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 90fb08b75e2a1337 |
| U-M-0781 | IR.G0.20260921T182946Z.raw | 2026-09-21 14:29:46 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 90fb08b75e2a1337 |
| U-M-0782 | IR.G0.20260921T183232Z.T2268U_J0_PREREQ_RECONCILE_FIRST_T5.raw | 2026-09-21 14:32:32 ET | G0 | no-receipt | - | 6031cef5e129e69c |
| U-M-0783 | IR.G0.20260921T183919Z.T2269U_RCA_T5_SUPPORT_AFTER_C0_ATTEST.raw | 2026-09-21 14:39:19 ET | G0 | no-receipt | - | 6f02cc59eb093eb9 |
| U-M-0784 | IR.G0.20260921T184126Z.T2269U_T4_T5_SEAL_SUPPORT.raw | 2026-09-21 14:41:26 ET | G0 | no-receipt | - | 5ecb4896c1d633ba |
| U-M-0785 | IR.G0.20260921T184241Z.T2269U_RCA_P6_COSMOS_FACTICITY.raw | 2026-09-21 14:42:41 ET | G0 | no-receipt | - | affeb125ac1fd79f |
| U-M-0786 | IR.G0.20260921T184632Z.T2269U_P6_MISSLIST_AND_PATH1_START.raw | 2026-09-21 14:46:32 ET | G0 | no-receipt | - | 1bd1d376691d0170 |
| U-M-0787 | IR.G0.20260921T184834Z.T2269U_EXECUTE_PATH1_START_P0.raw | 2026-09-21 14:48:34 ET | G0 | no-receipt | - | 1f9e7b60f90b6be9 |
| U-M-0788 | IR.G0.20260921T185044Z.T2269U_P0_ADMIT_OR_MISSLIST_NO_ATTEST.raw | 2026-09-21 14:50:44 ET | G0 | no-receipt | - | cf34d702b3dc898e |
| U-M-0789 | IR.G0.20260921T185324Z.T2269U_H0_THEN_P0_ONE_RECUE.raw | 2026-09-21 14:53:24 ET | G0 | no-receipt | - | 3bb7ace12ea03df1 |
| U-M-0790 | IR.G0.20260921T185432Z.raw | 2026-09-21 14:54:32 ET | G0 | receipt-not-delivered | SPOOL_ONLY | d6b67566c83dbcdb |
| U-M-0791 | IR.G0.20260921T215333Z.T2275U_CLOSE_P0_FROM_TYPED_MISS_OR_REFINE.raw | 2026-09-21 17:53:33 ET | G0 | no-receipt | - | 1cb47fbd99b7ad89 |
| U-M-0792 | IR.G0.20260921T215334Z.raw | 2026-09-21 17:53:34 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 1cb47fbd99b7ad89 |
| U-M-0793 | IR.G0.20260921T215531Z.T2275U_P0_CLOSE_OR_REFINE_GAP.raw | 2026-09-21 17:55:31 ET | G0 | no-receipt | - | b702f76df20fed6c |
| U-M-0794 | IR.G0.20260921T215532Z.raw | 2026-09-21 17:55:32 ET | G0 | receipt-not-delivered | SPOOL_ONLY | b702f76df20fed6c |
| U-M-0795 | IR.G0.20260921T215608Z.raw | 2026-09-21 17:56:08 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 8e4ef32f1621053e |
| U-M-0796 | IR.G0.20260921T215720Z.T2275U_ACK_REFINED_MISS_OR_COMPLETE_IF_EVIDENCE.raw | 2026-09-21 17:57:20 ET | G0 | no-receipt | - | 30f8b754ed12f266 |
| U-M-0797 | IR.G0.20260921T215721Z.raw | 2026-09-21 17:57:21 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 30f8b754ed12f266 |
| U-M-0798 | IR.G0.20260921T220114Z.T2275U_P0_LOOK_PACKAGE_RETURN_GAP_OR_COMPLETE.raw | 2026-09-21 18:01:14 ET | G0 | no-receipt | - | 08bf2fcf88b49a68 |
| U-M-0799 | IR.G0.20260921T220114Z.raw | 2026-09-21 18:01:14 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 08bf2fcf88b49a68 |
| U-M-0800 | IR.G0.20260922T102339Z.card | 2026-09-22 06:23:39 ET | G0 | no-receipt | - | 1df458b045f078d3 |
| U-M-0801 | IR.G0.20260922T102356Z.card | 2026-09-22 06:23:56 ET | G0 | receipt-not-delivered | SPOOL_ONLY | fc2ad3e66d2f71f5 |
| U-M-0802 | IR.G0.20260922T102447Z.card | 2026-09-22 06:24:47 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 58503a0b9804de15 |
| U-M-0803 | IR.G0.20260922T102737Z.card | 2026-09-22 06:27:37 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 922e22189aecb7bf |
| U-M-0804 | IR.G0.20260922T102744Z.card | 2026-09-22 06:27:44 ET | G0 | receipt-not-delivered | SPOOL_ONLY | a6d32452c3b9aa30 |
| U-M-0805 | IR.G0.20260922T110111Z.card | 2026-09-22 07:01:11 ET | G0 | no-receipt | - | 9bbbfbf3e5eec077 |
| U-M-0806 | IR.G0.20260922T110330Z.T2278U_P0_GAP_MATRIX_OR_COMPLETE_IF_LAWFUL.raw | 2026-09-22 07:03:30 ET | G0 | no-receipt | - | 6571df795926fabf |
| U-M-0807 | IR.G0.20260922T111801Z.T2278U_P6_RCA_WHILE_P0_OWNER_OWED.raw | 2026-09-22 07:18:01 ET | G0 | no-receipt | - | 9f8a8396ecbde073 |
| U-M-0808 | IR.G0.20260922T112045Z.T2279U_CLOSE_P0_THREE_VALIDATOR_ACCEPT_THEN_P1.raw | 2026-09-22 07:20:45 ET | G0 | no-receipt | - | e111604d90c89a65 |
| U-M-0809 | IR.G0.20260922T131202Z.card | 2026-09-22 09:12:02 ET | G0 | no-receipt | - | 93bef3b13abbf123 |
| U-M-0810 | IR.G0.20260922T131212Z.card | 2026-09-22 09:12:12 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 7e85d4a45d2b974f |
| U-M-0811 | IR.G0.20260922T183935Z.card | 2026-09-22 14:39:35 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 598e8ab815496557 |
| U-M-0812 | IR.G0.20260922T191856Z.raw | 2026-09-22 15:18:56 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 398aa8ff8513e79f |
| U-M-0813 | IR.G0.20260922T203722Z.card | 2026-09-22 16:37:22 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 546821dcfe0db762 |
| U-M-0814 | IR.G0.20260922T204810Z.card | 2026-09-22 16:48:10 ET | G0 | receipt-not-delivered | SPOOL_ONLY | bdedccafe2f294de |
| U-M-0815 | IR.G0.20260922T210740Z.card | 2026-09-22 17:07:40 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 3e15f904d89e0788 |
| U-M-0816 | IR.G0.20260922T224912Z.raw | 2026-09-22 18:49:12 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 8bb0c8764e6eaa47 |
| U-M-0817 | IR.G0.20260922T225920Z.raw | 2026-09-22 18:59:20 ET | G0 | receipt-not-delivered | SPOOL_ONLY | b74e2cc241d7c93a |
| U-M-0818 | IR.G0.20260922T230934Z.raw | 2026-09-22 19:09:34 ET | G0 | receipt-not-delivered | SPOOL_ONLY | f94d5ab69dddfa77 |
| U-M-0819 | IR.G0.20260922T231447Z.raw | 2026-09-22 19:14:47 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 0cdebab87ed63dc0 |
| U-M-0820 | IR.G0.20260922T231854Z.raw | 2026-09-22 19:18:54 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 62ea7b0714a4adc1 |
| U-M-0821 | IR.G0.20260923T103153Z.card | 2026-09-23 06:31:53 ET | G0 | receipt-not-delivered | SPOOL_ONLY | bef3677727789bd2 |
| U-M-0822 | IR.G0.20260923T103205Z.card | 2026-09-23 06:32:05 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 3b1ac33b5a98e22a |
| U-M-0823 | IR.G0.20260923T103332Z.raw.write | 2026-09-23 06:33:32 ET | G0 | no-receipt | - | 7a74dbd0fe36184b |
| U-M-0824 | IR.G0.20260923T103459Z.card | 2026-09-23 06:34:59 ET | G0 | receipt-not-delivered | SPOOL_ONLY | fd61f074f719d78a |
| U-M-0825 | IR.G0.20260923T113422Z.raw | 2026-09-23 07:34:22 ET | G0 | receipt-not-delivered | SPOOL_ONLY | e38db19619b82ea6 |
| U-M-0826 | IR.G0.20260923T113711Z.card | 2026-09-23 07:37:11 ET | G0 | receipt-not-delivered | SPOOL_ONLY | da77395c844dee07 |
| U-M-0827 | IR.G0.20260923T113834Z.T2297U_P6_AFTER_T5.raw | 2026-09-23 07:38:34 ET | G0 | no-receipt | - | 21de61a93a68202e |
| U-M-0828 | IR.G0.20260923T113835Z.raw | 2026-09-23 07:38:35 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 21de61a93a68202e |
| U-M-0829 | IR.G0.20260923T114222Z.T2298U_S0_UNDER_COST_ACK.raw | 2026-09-23 07:42:22 ET | G0 | no-receipt | - | 6588a0726f90a94e |
| U-M-0830 | IR.G0.20260923T114224Z.raw | 2026-09-23 07:42:24 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 6588a0726f90a94e |
| U-M-0831 | IR.G0.20260923T114539Z.T2300U_S0_SEARCH_BEFORE_ABSENT.raw | 2026-09-23 07:45:39 ET | G0 | no-receipt | - | 4d39f1b13257c509 |
| U-M-0832 | IR.G0.20260923T114540Z.raw | 2026-09-23 07:45:40 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 4d39f1b13257c509 |
| U-M-0833 | IR.G0.20260923T115026Z.T2302U_CHASE_T2300_QUEUE.raw | 2026-09-23 07:50:26 ET | G0 | no-receipt | - | d1e00bb7f40b35c7 |
| U-M-0834 | IR.G0.20260923T115027Z.raw | 2026-09-23 07:50:27 ET | G0 | receipt-not-delivered | SPOOL_ONLY | d1e00bb7f40b35c7 |
| U-M-0835 | IR.G0.20260923T115252Z.T2302U_S0_AFTER_C0_JOIN.raw | 2026-09-23 07:52:52 ET | G0 | no-receipt | - | a6f3b16a193292bb |
| U-M-0836 | IR.G0.20260923T115253Z.raw | 2026-09-23 07:52:53 ET | G0 | receipt-not-delivered | SPOOL_ONLY | a6f3b16a193292bb |
| U-M-0837 | IR.G0.20260923T120410Z.T2303U_S0_SUPERSEDE_NOW.raw | 2026-09-23 08:04:10 ET | G0 | no-receipt | - | 81de5727f776d209 |
| U-M-0838 | IR.G0.20260923T120411Z.raw | 2026-09-23 08:04:11 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 81de5727f776d209 |
| U-M-0839 | IR.G0.20260923T120509Z.T2303U_S0_SUPERSEDE_NOW.raw | 2026-09-23 08:05:09 ET | G0 | no-receipt | - | 4a830fe420b6b30e |
| U-M-0840 | IR.G0.20260923T120510Z.raw | 2026-09-23 08:05:10 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 4a830fe420b6b30e |
| U-M-0841 | IR.G0.20260923T121554Z.raw | 2026-09-23 08:15:54 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 76da11e6e4018875 |
| U-M-0842 | IR.G0.20260923T122105Z.raw | 2026-09-23 08:21:05 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 8d2acd04adb98a6e |
| U-M-0843 | IR.G0.20260923T1303Z.T2305S9_FRESH_R1_RETRY.raw | 2026-09-23 09:03:00 ET | G0 | no-receipt | - | 18e379c09ff4eb17 |
| U-M-0844 | IR.G0.20260923T151208Z.raw | 2026-09-23 11:12:08 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 0bdbc8fb00a40fb6 |
| U-M-0845 | IR.G0.20260923T151300Z.raw | 2026-09-23 11:13:00 ET | G0 | receipt-not-delivered | SPOOL_ONLY | ce603625670e33cc |
| U-M-0846 | IR.G0.20260924T091432Z.card | 2026-09-24 05:14:32 ET | G0 | no-receipt | - | 9c32c98b19236d0c |
| U-M-0847 | IR.G0.20260924T091446Z.card | 2026-09-24 05:14:46 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 04eae1edd140de4c |
| U-M-0848 | IR.G0.20260924T124554Z.raw | 2026-09-24 08:45:54 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 8654bf21e25396ce |
| U-M-0849 | IR.G0.20260924T183158Z.T2363U_P2_REMEASURE_AFTER_AIR_START_CURRENCY | 2026-09-24 14:31:58 ET | G0 | no-receipt | - | 18b5fc9ef0a93252 |
| U-M-0850 | IR.G0.20260924T183159Z.raw | 2026-09-24 14:31:59 ET | G0 | receipt-not-delivered | SPOOL_ONLY | f424f12800e2b0fe |
| U-M-0851 | IR.G0.20260925T130221Z.raw.write | 2026-09-25 09:02:21 ET | G0 | no-receipt | - | 8905caece4eb9b70 |
| U-M-0852 | IR.G0.20260925T145137Z.raw.T2407U_G0_H1_SUCCESSOR.brief.md | 2026-09-25 10:51:37 ET | G0 | no-receipt | - | 7a465ebab7f87e17 |
| U-M-0853 | IR.G0.20260927T001949Z.raw | 2026-09-26 20:19:49 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 7be4fea4e6bb26d3 |
| U-M-0854 | IR.G0.20260927T130658Z.raw | 2026-09-27 09:06:58 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 3e474197dc329dd7 |
| U-M-0855 | IR.G0.20260927T161018Z.raw | 2026-09-27 12:10:18 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 6774f53f0e935837 |
| U-M-0856 | IR.G0.20260928T113001Z.raw.write | 2026-09-28 07:30:01 ET | G0 | no-receipt | - | ec89b6b5dbf81770 |
| U-M-0857 | IR.G0.20260928T130730Z.card | 2026-09-28 09:07:30 ET | G0 | no-receipt | - | 387f2b8c49b10326 |
| U-M-0858 | IR.G0.20260928T131017Z.card | 2026-09-28 09:10:17 ET | G0 | no-receipt | - | 18476aeb38c5a8ec |
| U-M-0859 | IR.G0.20260928T131018Z.card | 2026-09-28 09:10:18 ET | G0 | no-receipt | - | ad4c5a1ac726f6f5 |
| U-M-0860 | IR.G0.20260928T131025Z.card | 2026-09-28 09:10:25 ET | G0 | no-receipt | - | 2825be2f4bf135be |
| U-M-0861 | IR.G0.20260928T142144Z.raw | 2026-09-28 10:21:44 ET | G0 | receipt-not-delivered | EFFECT_UNKNOWN | 937727721141ab26 |
| U-M-0862 | IR.G0.20260928T143438Z.raw | 2026-09-28 10:34:38 ET | G0 | receipt-not-delivered | EFFECT_UNKNOWN | 2e51f47ea29f72c7 |
| U-M-0863 | IR.G0.20260929T114820Z.raw | 2026-09-29 07:48:20 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 1379fbea70f0bc2f |
| U-M-0864 | IR.G0.20260929T183802Z.raw | 2026-09-29 14:38:02 ET | G0 | receipt-not-delivered | SPOOL_ONLY | a75aeaab0552ee45 |
| U-M-0865 | IR.G0.20260930T111523Z.raw | 2026-09-30 07:15:23 ET | G0 | receipt-not-delivered | EFFECT_UNKNOWN | 58ecda70fc7c4265 |
| U-M-0866 | IR.G0.20260930T112820Z.raw | 2026-09-30 07:28:20 ET | G0 | receipt-not-delivered | EFFECT_UNKNOWN | 8b789dd83f6bfcc7 |
| U-M-0867 | IR.G0.20261001T172648Z.raw | 2026-10-01 13:26:48 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 93b774ffef9e67f6 |
| U-M-0868 | IR.G0.20261003T114125Z.raw | 2026-10-03 07:41:25 ET | G0 | receipt-not-delivered | SPOOL_ONLY | ebcaec34f38e65d4 |
| U-M-0869 | IR.G0.20261003T115252Z.raw | 2026-10-03 07:52:52 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 77b5a71d87e50a0a |
| U-M-0870 | IR.G0.20261003T120040Z.raw | 2026-10-03 08:00:40 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 4635b98cec2b6012 |
| U-M-0871 | IR.G0.20261003T231503Z.raw | 2026-10-03 19:15:03 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 9f14c00b6e2d9bb2 |
| U-M-0872 | IR.G0.20261003T233134Z.raw | 2026-10-03 19:31:34 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 77608d301590236b |
| U-M-0873 | IR.G0.20261004T053025Z.raw | 2026-10-04 01:30:25 ET | G0 | receipt-not-delivered | SPOOL_ONLY | b0506cf1c0d1a92b |
| U-M-0874 | IR.G0.20261004T083012Z.raw | 2026-10-04 04:30:12 ET | G0 | receipt-not-delivered | SPOOL_ONLY | d62e04a33f6852d0 |
| U-M-0875 | IR.G0.20261004T091240Z.raw | 2026-10-04 05:12:40 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 9de7208fe1ad7e78 |
| U-M-0876 | IR.G0.20261004T093753Z.raw | 2026-10-04 05:37:53 ET | G0 | receipt-not-delivered | SPOOL_ONLY | b9568a9f2133b7ee |
| U-M-0877 | IR.G0.20261004T095837Z.raw | 2026-10-04 05:58:37 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 9a0af0ee6dd2ef12 |
| U-M-0878 | IR.G0.20261004T111954Z.raw | 2026-10-04 07:19:54 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 229484ff22ec983c |
| U-M-0879 | IR.G0.20261004T113007Z.raw | 2026-10-04 07:30:07 ET | G0 | receipt-not-delivered | SPOOL_ONLY | ac15939e82b6df43 |
| U-M-0880 | IR.G0.20261004T115854Z.raw | 2026-10-04 07:58:54 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 01ba856a948f42b5 |
| U-M-0881 | IR.G0.20261004T120208Z.raw | 2026-10-04 08:02:08 ET | G0 | receipt-not-delivered | SPOOL_ONLY | fc7a48a0b3bd9fc3 |
| U-M-0882 | IR.G0.20261004T122431Z.raw.write | 2026-10-04 08:24:31 ET | G0 | no-receipt | - | a491172f92124238 |
| U-M-0883 | IR.G0.20261004T160603Z.raw | 2026-10-04 12:06:03 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 25fd5e424d896119 |
| U-M-0884 | IR.G0.20261004T161641Z.raw | 2026-10-04 12:16:41 ET | G0 | receipt-not-delivered | SPOOL_ONLY | ffe78303562fe50c |
| U-M-0885 | IR.G0.20261004T163910Z.raw | 2026-10-04 12:39:10 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 73604a621cc1ea90 |
| U-M-0886 | IR.G0.20261004T164735Z.raw | 2026-10-04 12:47:35 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 9aa934ffd6d55ed4 |
| U-M-0887 | IR.G0.20261004T172901Z.raw | 2026-10-04 13:29:01 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 6559a8d8b898d5bf |
| U-M-0888 | IR.G0.20261004T175131Z.raw | 2026-10-04 13:51:31 ET | G0 | receipt-not-delivered | SPOOL_ONLY | baf8b23405f9505b |
| U-M-0889 | IR.G0.20261004T175338Z.raw | 2026-10-04 13:53:38 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 4647d700059ce8a9 |
| U-M-0890 | IR.G0.20261004T182550Z.raw | 2026-10-04 14:25:50 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 01b756b66d8816c0 |
| U-M-0891 | IR.G0.20261004T184154Z.raw | 2026-10-04 14:41:54 ET | G0 | receipt-not-delivered | SPOOL_ONLY | b815bd0da4931fca |
| U-M-0892 | IR.G0.20261004T185123Z.raw | 2026-10-04 14:51:23 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 516e10abcba5fdb6 |
| U-M-0893 | IR.G0.20261004T195131Z.raw | 2026-10-04 15:51:31 ET | G0 | receipt-not-delivered | SPOOL_ONLY | f40fc5f36d31b97f |
| U-M-0894 | IR.G0.20261004T195525Z.raw.write | 2026-10-04 15:55:25 ET | G0 | no-receipt | - | b14470208b16a191 |
| U-M-0895 | IR.G0.20261004T223231Z.raw | 2026-10-04 18:32:31 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 70bc0778bf28fe2a |
| U-M-0896 | IR.G0.20261005T000752Z.raw | 2026-10-04 20:07:52 ET | G0 | receipt-not-delivered | SPOOL_ONLY | e5aadfdf0ea89fa0 |
| U-M-0897 | IR.G0.20261005T140608Z.raw | 2026-10-05 10:06:08 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 064dc502a69b634c |
| U-M-0898 | IR.G0.20261005T145827Z.PEACH.raw | 2026-10-05 10:58:27 ET | G0 | no-receipt | - | 66842e3624c302a9 |
| U-M-0899 | IR.G0.20261005T145941Z.raw | 2026-10-05 10:59:41 ET | G0 | receipt-not-delivered | SPOOL_ONLY | fb58ec8d4e3d6986 |
| U-M-0900 | IR.G0.20261005T153414Z.raw | 2026-10-05 11:34:14 ET | G0 | no-receipt | - | 1e190d4ce4b2a8e3 |
| U-M-0901 | IR.G0.20261005T153417Z.raw | 2026-10-05 11:34:17 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 1e190d4ce4b2a8e3 |
| U-M-0902 | IR.G0.20261005T163204Z.raw | 2026-10-05 12:32:04 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 3c54a0ae3f024c85 |
| U-M-0903 | IR.G0.20261005T163235Z.raw.write | 2026-10-05 12:32:35 ET | G0 | no-receipt | - | 74db0989d0f8c90c |
| U-M-0904 | IR.G0.20261005T174317Z.raw | 2026-10-05 13:43:17 ET | G0 | no-receipt | - | dfdf6be5f47f678a |
| U-M-0905 | IR.G0.20261005T174323Z.raw | 2026-10-05 13:43:23 ET | G0 | receipt-not-delivered | SPOOL_ONLY | dfdf6be5f47f678a |
| U-M-0906 | IR.G0.20261005T200542Z.raw | 2026-10-05 16:05:42 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 80f85dc1bdddbfb0 |
| U-M-0907 | IR.G0.20261005T203750Z.raw | 2026-10-05 16:37:50 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 8b93a88415e60a75 |
| U-M-0908 | IR.G0.20261005T203937Z.raw | 2026-10-05 16:39:37 ET | G0 | no-receipt | - | 8b93a88415e60a75 |
| U-M-0909 | IR.G0.20261005T204254Z.raw | 2026-10-05 16:42:54 ET | G0 | no-receipt | - | 8b93a88415e60a75 |
| U-M-0910 | IR.G0.20261005T204454Z.raw | 2026-10-05 16:44:54 ET | G0 | no-receipt | - | 61be973be5a13bc2 |
| U-M-0911 | IR.G0.20261005T204941Z.raw | 2026-10-05 16:49:41 ET | G0 | no-receipt | - | 843870feeb9afd77 |
| U-M-0912 | IR.G0.20261005T211911Z.raw | 2026-10-05 17:19:11 ET | G0 | no-receipt | - | ac428b473f71b2b8 |
| U-M-0913 | IR.G0.20261005T212105Z.raw | 2026-10-05 17:21:05 ET | G0 | no-receipt | - | ac428b473f71b2b8 |
| U-M-0914 | IR.G0.20261006T114121Z.raw | 2026-10-06 07:41:21 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 568aaf1c9b089dfb |
| U-M-0915 | IR.G0.20261006T121556Z.raw | 2026-10-06 08:15:56 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 45049299854ac044 |
| U-M-0916 | IR.G0.20261006T124413Z.raw | 2026-10-06 08:44:13 ET | G0 | receipt-not-delivered | SPOOL_ONLY | e2315dc99899f539 |
| U-M-0917 | IR.G0.20261006T130419Z.raw | 2026-10-06 09:04:19 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 5b7ce50ed48d5d91 |
| U-M-0918 | IR.G0.20261006T135845Z.raw | 2026-10-06 09:58:45 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 6ca9912e7503cf6c |
| U-M-0919 | IR.G0.20261006T141627Z.raw | 2026-10-06 10:16:27 ET | G0 | receipt-not-delivered | SPOOL_ONLY | c51119ee74d298c0 |
| U-M-0920 | IR.G0.20261006T142657Z.raw | 2026-10-06 10:26:57 ET | G0 | receipt-not-delivered | SPOOL_ONLY | c35612733fb293eb |
| U-M-0921 | IR.G0.20261006T143709Z.raw | 2026-10-06 10:37:09 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 9d3ad2956b1fb1e4 |
| U-M-0922 | IR.G0.20261006T144547Z.raw | 2026-10-06 10:45:47 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 957754f1e4dc5e12 |
| U-M-0923 | IR.G0.20261006T161904Z.raw | 2026-10-06 12:19:04 ET | G0 | receipt-not-delivered | SPOOL_ONLY | bc73eb309f88fc5d |
| U-M-0924 | IR.G0.20261006T163122Z.raw | 2026-10-06 12:31:22 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 898a06d4996fe03e |
| U-M-0925 | IR.G0.20261006T163538Z.raw | 2026-10-06 12:35:38 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 23f44036f5d0b5a2 |
| U-M-0926 | IR.G0.20261006T175842Z.raw | 2026-10-06 13:58:42 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 8f23cbe5475cd9f7 |
| U-M-0927 | IR.G0.20261006T180609Z.raw | 2026-10-06 14:06:09 ET | G0 | receipt-not-delivered | SPOOL_ONLY | dfa312adcf871709 |
| U-M-0928 | IR.G0.20261006T181928Z.raw | 2026-10-06 14:19:28 ET | G0 | receipt-not-delivered | SPOOL_ONLY | f8b24705443d3b66 |
| U-M-0929 | IR.G0.20261006T182931Z.raw | 2026-10-06 14:29:31 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 198b27e63ddab49a |
| U-M-0930 | IR.G0.20261006T213917Z.raw | 2026-10-06 17:39:17 ET | G0 | receipt-not-delivered | SPOOL_ONLY | df6974274a422e17 |
| U-M-0931 | IR.G0.20261011T142814Z.SITUATIONSHIP_ADMISSION | 2026-10-11 10:28:14 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 0247d2fa0419c801 |
| U-M-0932 | IR.G0.20261011T171706Z.SITUATIONSHIP_SOURCE_RECEIPT | 2026-10-11 13:17:06 ET | G0 | receipt-not-delivered | SPOOL_ONLY | 76529c547ec615b2 |
| U-M-0933 | IR.G1.20260905T001906Z.card | 2026-09-04 20:19:06 ET | G1 | no-receipt | - | abad18b5c365cdd7 |
| U-M-0934 | IR.G1.20260905T002447Z.card | 2026-09-04 20:24:47 ET | G1 | no-receipt | - | 20a862e4fc090bd8 |
| U-M-0935 | IR.G1.20260905T002452Z.card | 2026-09-04 20:24:52 ET | G1 | no-receipt | - | 6434d1d4ce5360ce |
| U-M-0936 | IR.G1.20260905T002458Z.card | 2026-09-04 20:24:58 ET | G1 | no-receipt | - | f250b462e28fef22 |
| U-M-0937 | IR.G1.20260905T002702Z.card | 2026-09-04 20:27:02 ET | G1 | no-receipt | - | c7a1050d348e32a9 |
| U-M-0938 | IR.G1.20260905T004720Z.card | 2026-09-04 20:47:20 ET | G1 | no-receipt | - | 0b525df1b0f1e97e |
| U-M-0939 | IR.G1.20260905T004924Z.card | 2026-09-04 20:49:24 ET | G1 | no-receipt | - | 5c9d88ab6784894c |
| U-M-0940 | IR.G1.20260905T010100Z.card | 2026-09-04 21:01:00 ET | G1 | no-receipt | - | f830631bb674c0f4 |
| U-M-0941 | IR.G1.20260905T104550Z.card | 2026-09-05 06:45:50 ET | G1 | no-receipt | - | 736a6b8952ebf5cd |
| U-M-0942 | IR.G1.20260905T140238Z.card | 2026-09-05 10:02:38 ET | G1 | no-receipt | - | b02d26a7d20469d2 |
| U-M-0943 | IR.G1.20260905T165825Z.card | 2026-09-05 12:58:25 ET | G1 | no-receipt | - | 773d44cc21b401c7 |
| U-M-0944 | IR.G1.20260905T220610Z.card | 2026-09-05 18:06:10 ET | G1 | no-receipt | - | cf250a3aa542ff39 |
| U-M-0945 | IR.G1.20260905T220743Z.card | 2026-09-05 18:07:43 ET | G1 | no-receipt | - | 0259a8d40ed9bdcb |
| U-M-0946 | IR.G1.20260905T222002Z.card | 2026-09-05 18:20:02 ET | G1 | no-receipt | - | 7498ef14f3a14a9d |
| U-M-0947 | IR.G1.20260905T225815Z.card | 2026-09-05 18:58:15 ET | G1 | no-receipt | - | 3ad3a2107e66c94b |
| U-M-0948 | IR.G1.20260905T232918Z.card | 2026-09-05 19:29:18 ET | G1 | no-receipt | - | da9fe7a9c15d37ad |
| U-M-0949 | IR.G1.20260906T193610Z.card | 2026-09-06 15:36:10 ET | G1 | no-receipt | - | 5712a517584fcf82 |
| U-M-0950 | IR.G1.20260906T194555Z.card | 2026-09-06 15:45:55 ET | G1 | no-receipt | - | 7ccec146ee082cd1 |
| U-M-0951 | IR.G1.20260906T214245Z.card | 2026-09-06 17:42:45 ET | G1 | no-receipt | - | f48f2b5fe82ce026 |
| U-M-0952 | IR.G1.20260906T214252Z.card | 2026-09-06 17:42:52 ET | G1 | no-receipt | - | 503ec83cf6c6b29c |
| U-M-0953 | IR.G1.20260911T200443Z.card | 2026-09-11 16:04:43 ET | G1 | no-receipt | - | f8467941d06d8aad |
| U-M-0954 | IR.G1.20260913T140957Z.raw | 2026-09-13 10:09:57 ET | G1 | no-receipt | - | 922bbbc6d8e2857f |
| U-M-0955 | IR.G1.20260913T141501Z.raw | 2026-09-13 10:15:01 ET | G1 | no-receipt | - | 3ea8828178878a3b |
| U-M-0956 | IR.G1.20260913T142248Z.raw | 2026-09-13 10:22:48 ET | G1 | no-receipt | - | 4d1ce95475a86ace |
| U-M-0957 | IR.G1.20260913T152124Z.raw | 2026-09-13 11:21:24 ET | G1 | no-receipt | - | 789386a03a7e9990 |
| U-M-0958 | IR.G1.20260913T161944Z.raw | 2026-09-13 12:19:44 ET | G1 | no-receipt | - | 16d176af49b3ebc1 |
| U-M-0959 | IR.G1.20260913T171452Z.raw | 2026-09-13 13:14:52 ET | G1 | no-receipt | - | c7ff2e8166c04df3 |
| U-M-0960 | IR.G1.20260913T171646Z.raw | 2026-09-13 13:16:46 ET | G1 | no-receipt | - | 38d916bbc500ee23 |
| U-M-0961 | IR.G1.20260913T173951Z.raw | 2026-09-13 13:39:51 ET | G1 | no-receipt | - | 52c112c552275c2b |
| U-M-0962 | IR.G1.20260913T192418Z | 2026-09-13 15:24:18 ET | G1 | no-receipt | - | ece49db3d9e00667 |
| U-M-0963 | IR.G1.20260913T193117Z.raw | 2026-09-13 15:31:17 ET | G1 | receipt-not-delivered | TERMINAL_FAIL | ece49db3d9e00667 |
| U-M-0964 | IR.G1.20260913T202549Z.LANCE_DURABLE_AFTER_ADMIT.raw | 2026-09-13 16:25:49 ET | G1 | no-receipt | - | 23c91a5892420d64 |
| U-M-0965 | IR.G1.20260913T202636Z.G1_LANCE_DURABLE.raw | 2026-09-13 16:26:36 ET | G1 | no-receipt | - | e6d7e3bb97a98b7c |
| U-M-0966 | IR.G1.20260913T203327Z.GATE1_RENEW_ADMIT_LANCE.raw | 2026-09-13 16:33:27 ET | G1 | no-receipt | - | 101c6995f6dfd9e0 |
| U-M-0967 | IR.G1.20260915T141703Z.card | 2026-09-15 10:17:03 ET | G1 | no-receipt | - | 5f38df2b5d876701 |
| U-M-0968 | IR.G4.20260905T001907Z.card | 2026-09-04 20:19:07 ET | G4 | no-receipt | - | b89ff8668260f189 |
| U-M-0969 | IR.G4.20260905T002448Z.card | 2026-09-04 20:24:48 ET | G4 | no-receipt | - | a969f5a860d63b32 |
| U-M-0970 | IR.G4.20260905T002452Z.card | 2026-09-04 20:24:52 ET | G4 | no-receipt | - | 977e632c2b6ddcd0 |
| U-M-0971 | IR.G4.20260905T002458Z.card | 2026-09-04 20:24:58 ET | G4 | no-receipt | - | 1f62a2324e902312 |
| U-M-0972 | IR.G4.20260905T002703Z.card | 2026-09-04 20:27:03 ET | G4 | no-receipt | - | 5f5c530aa9f26d0e |
| U-M-0973 | IR.G4.20260905T004720Z.card | 2026-09-04 20:47:20 ET | G4 | no-receipt | - | 3ff3edc47bb61710 |
| U-M-0974 | IR.G4.20260905T004924Z.card | 2026-09-04 20:49:24 ET | G4 | no-receipt | - | 2c21b36afdde51fa |
| U-M-0975 | IR.G4.20260905T010100Z.card | 2026-09-04 21:01:00 ET | G4 | no-receipt | - | 5b91e4fd25f50b54 |
| U-M-0976 | IR.G4.20260905T104550Z.card | 2026-09-05 06:45:50 ET | G4 | no-receipt | - | b069403e70fea019 |
| U-M-0977 | IR.G4.20260905T165825Z.card | 2026-09-05 12:58:25 ET | G4 | no-receipt | - | effd0eb16487f60a |
| U-M-0978 | IR.G4.20260905T220610Z.card | 2026-09-05 18:06:10 ET | G4 | no-receipt | - | e05cf2414f2f3de4 |
| U-M-0979 | IR.G4.20260905T220743Z.card | 2026-09-05 18:07:43 ET | G4 | no-receipt | - | 5e52b450ae7b82e7 |
| U-M-0980 | IR.G4.20260905T222002Z.card | 2026-09-05 18:20:02 ET | G4 | no-receipt | - | f494d1987159a890 |
| U-M-0981 | IR.G4.20260905T225815Z.card | 2026-09-05 18:58:15 ET | G4 | no-receipt | - | ca527bad34255679 |
| U-M-0982 | IR.G4.20260905T232918Z.card | 2026-09-05 19:29:18 ET | G4 | no-receipt | - | fe39a4cbf5421a40 |
| U-M-0983 | IR.G4.20260906T193610Z.card | 2026-09-06 15:36:10 ET | G4 | no-receipt | - | a71c0361358b8329 |
| U-M-0984 | IR.G4.20260906T194555Z.card | 2026-09-06 15:45:55 ET | G4 | no-receipt | - | 44a111026bf82aa1 |
| U-M-0985 | IR.G4.20260906T214245Z.card | 2026-09-06 17:42:45 ET | G4 | no-receipt | - | 1dad4e8d4279a292 |
| U-M-0986 | IR.G4.20260906T214252Z.card | 2026-09-06 17:42:52 ET | G4 | no-receipt | - | 6934313846c0e391 |
| U-M-0987 | IR.G4.20260911T200443Z.card | 2026-09-11 16:04:43 ET | G4 | no-receipt | - | 0ad35ddf13656400 |
| U-M-0988 | IR.G4.20260913T140957Z | 2026-09-13 10:09:57 ET | G4 | receipt-not-delivered | FAIL | f03094f8af68706c |
| U-M-0989 | IR.G4.20260913T140957Z.raw | 2026-09-13 10:09:57 ET | G4 | no-receipt | - | f03094f8af68706c |
| U-M-0990 | IR.G4.20260913T141501Z | 2026-09-13 10:15:01 ET | G4 | receipt-not-delivered | FAIL | c4bc962bce98663b |
| U-M-0991 | IR.G4.20260913T141501Z.raw | 2026-09-13 10:15:01 ET | G4 | no-receipt | - | c4bc962bce98663b |
| U-M-0992 | IR.X.20260912T212809Z.raw | 2026-09-12 17:28:09 ET | X | receipt-not-delivered | TERMINAL_FAIL | c3b18576af2546b0 |
| U-M-0993 | OWNER_S12_5_B1_2_A3_BIND.C0.20260909T153603Z.txt | 2026-09-09 11:36:03 ET | C0 | no-receipt | - | 2802f3d25e0028c4 |
| U-M-0994 | OWNER_S12_5_B1_2_A4_AUDIT.A0.20260909T153751Z.txt | 2026-09-09 11:37:51 ET | A0 | no-receipt | - | 2ee44e2bc6c2c77b |
| U-M-0995 | OWNER_S12_B0_3_SATISFIED.A0.20260909T142500Z.txt | 2026-09-09 10:25:00 ET | A0 | no-receipt | - | 05e4b815015fba65 |
| U-M-0996 | OWNER_S12_B0_3_SATISFIED.C0.20260909T142500Z.txt | 2026-09-09 10:25:00 ET | C0 | no-receipt | - | aa89f7a5bb0d45e6 |
| U-M-0997 | OWNER_S12_B0_3_SATISFIED.G0.20260909T142500Z.txt | 2026-09-09 10:25:00 ET | G0 | no-receipt | - | fe579999f2e961e9 |
| U-M-0998 | OWNER_S12_B0_4_APPROVED_ACTIVE.A0.20260909T145400Z.txt | 2026-09-09 10:54:00 ET | A0 | no-receipt | - | 37c0dcaa08f66d43 |
| U-M-0999 | OWNER_S13A_B3_3_DEST_AUDIT.A0.20260909T164424Z.txt | 2026-09-09 12:44:24 ET | A0 | no-receipt | - | df3ccf5e51e4ff57 |
| U-M-1000 | OWNER_S13A_B3_3_DEST_BIND.C0.20260909T164125Z.txt | 2026-09-09 12:41:25 ET | C0 | no-receipt | - | 00f659583bb5bd17 |
| U-M-1001 | OWNER_S13B_A0_S13B09_AFTER_C0_SUCCESSOR_BLOCK.20260908T235337Z.txt | 2026-09-08 19:53:37 ET | unknown | no-receipt | - | d7abb8e27bce0846 |
| U-M-1002 | OWNER_S13B_A0_S13B09_AFTER_MEASUREMENT_MISS.20260909T001924Z.txt | 2026-09-08 20:19:24 ET | unknown | no-receipt | - | c925ba8a2a9f672e |
| U-M-1003 | OWNER_S13B_A0_S13B09_AFTER_PRODUCER_DRY_MISS.20260909T111520Z.txt | 2026-09-09 07:15:20 ET | unknown | no-receipt | - | 85d8a18e79204931 |
| U-M-1004 | OWNER_S13B_A0_S13B09_AFTER_SUCCESSOR.20260908T233355Z.txt | 2026-09-08 19:33:55 ET | unknown | no-receipt | - | 1a16640185614345 |
| U-M-1005 | OWNER_S13B_A0_S13B09_PACKAGE_HOLE.20260908T222230Z.txt | 2026-09-08 18:22:30 ET | unknown | no-receipt | - | 5282cc5cd2059038 |
| U-M-1006 | OWNER_S13B_A0_S13B09_PACKAGE_HOLE.20260908T222907Z.txt | 2026-09-08 18:29:07 ET | unknown | no-receipt | - | 2b029c1719db34ca |
| U-M-1007 | OWNER_S13B_C0_EXECUTE_OWED_PROFILES.20260908T221207Z.txt | 2026-09-08 18:12:07 ET | unknown | no-receipt | - | e21b77ae8fb3bc5d |
| U-M-1008 | OWNER_S13B_C0_FIVE_ISOLATED_PROFILES.20260908T213649Z.txt | 2026-09-08 17:36:49 ET | unknown | no-receipt | - | c66408d8d42d5804 |
| U-M-1009 | OWNER_S13B_C0_S13B08_AGAINST_SUCCESSOR.20260908T233355Z.txt | 2026-09-08 19:33:55 ET | unknown | no-receipt | - | 02eeda46a7fc9e0b |
| U-M-1010 | OWNER_S13B_C0_S13B08_ISOLATED_MEASUREMENT.20260909T000800Z.txt | 2026-09-08 20:08:00 ET | unknown | no-receipt | - | 4f2240984c80e1f9 |
| U-M-1011 | OWNER_S13_B2_2_RUNTIME_AUDIT.A0.20260909T161857Z.txt | 2026-09-09 12:18:57 ET | A0 | no-receipt | - | 9e13af8f07c42287 |
| U-M-1012 | OWNER_S13_B2_2_RUNTIME_BIND.C0.20260909T161715Z.txt | 2026-09-09 12:17:15 ET | C0 | no-receipt | - | 3e2b3287018b0485 |
| U-M-1013 | OWNER_T2490U_C0_PROCEED.txt | None | unknown | no-receipt | - | ef26e597b94bf8b3 |
| U-M-1014 | OWNER_T2504U_T2505U_C0_PROCEED.20261005T134317Z.txt | 2026-10-05 09:43:17 ET | unknown | no-receipt | - | 483811cc0d89eb00 |
| U-M-1015 | OWNER_T2505U_A0_PEACH_C0_IDENTITY.20261005T153414Z.txt | 2026-10-05 11:34:14 ET | unknown | no-receipt | - | f6ca6ce7f97ac051 |
| U-M-1016 | OWNER_T2505U_A0_PEACH_THEN_AUDIT.20261005T142831Z.txt | 2026-10-05 10:28:31 ET | unknown | no-receipt | - | fcb6e9c122e073b2 |
| U-M-1017 | OWNER_T2505U_C0_CLAIM_AFTER_QUORUM.20261005T150350Z.txt | 2026-10-05 11:03:50 ET | unknown | no-receipt | - | 3c7349fd5966f805 |
| U-M-1018 | OWNER_T2505U_C0_PEACH_G0_PRESTART.20261005T142652Z.txt | 2026-10-05 10:26:52 ET | unknown | no-receipt | - | e8b7a7985c9b7219 |
| U-M-1019 | OWNER_T2505U_C0_PROCEED_IDENTITY_WP.20261005T145827Z.txt | 2026-10-05 10:58:27 ET | unknown | no-receipt | - | c49d583bdb7524b7 |
| U-M-1020 | OWNER_T2505U_G0_PEACH_A0_AUDIT.20261005T145827Z.txt | 2026-10-05 10:58:27 ET | unknown | no-receipt | - | 66842e3624c302a9 |
| U-M-1021 | OWNER_T2505U_G0_PEACH_A0_PASS_OFFLINE.20261005T163204Z.txt | 2026-10-05 12:32:04 ET | unknown | no-receipt | - | 3c54a0ae3f024c85 |
| U-M-1022 | OWNER_T2505U_G0_PEACH_C0_IDENTITY.20261005T153414Z.txt | 2026-10-05 11:34:14 ET | unknown | no-receipt | - | 1e190d4ce4b2a8e3 |
| U-M-1023 | OWNER_T2505U_G0_PEACH_PUBLISH_RETRY.20261005T155704Z.txt | 2026-10-05 11:57:04 ET | unknown | no-receipt | - | c1d411ba447b4ccd |
| U-M-1024 | OWNER_TWO_CALL_ATTEST.A0.20260908T174102Z.txt | 2026-09-08 13:41:02 ET | A0 | no-receipt | - | b93db877c3e7700a |
| U-M-1025 | OWNER_TWO_CALL_ATTEST.C0.20260908T174102Z.txt | 2026-09-08 13:41:02 ET | C0 | no-receipt | - | 574e0ce2591e0588 |
| U-M-1026 | OWNER_TWO_CALL_ATTEST.G0.20260908T174102Z.txt | 2026-09-08 13:41:02 ET | G0 | no-receipt | - | 9608c8975e00c942 |
