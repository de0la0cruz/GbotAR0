# Email & Calendar Operations — Master Task List

Schema 1.1.0 · updated 2026-12-03 12:25 PM ET · write-forward only (no undo, zero deletions) · Git tree: `master-task-list/` in this public repository.

Sections: **1. Numbered Master Task List** (below) · **2. Modus Operandi** → [modus-operandi.md](modus-operandi.md) · **3. SOPs** → [sops.md](sops.md) · **Reapportionment** → [reapportionment.md](reapportionment.md). Root SOP / MO: [SOP.md](../SOP.md), [MODUS-OPERANDI.md](../MODUS-OPERANDI.md).

## Gleaning window
- **8-hour window:** 2026-12-03 public-repo stand-up through afternoon critical-task filing (synthetic fixtures plus write-forward task adds; no private mailbox payloads in git)
- **Longest bound (winner):** 2026-12-03 afternoon critical-task filing across the interview-sweep, quiz, and calendar lanes; no private mailbox or calendar store was ingested into git
- **Messages gleaned (observed):** 0 private messages; demo board uses synthetic threads only
- **Actions gleaned (observed):** public tree created (dashboard, SOP, modus operandi, eight numbered tasks, secret-scan); 2026-12-03 10:34 AM ET added task 9; 2026-12-03 afternoon write-forward added tasks 10–16 and appended updates to tasks 1, 2, 4, 5, 6, 7, 8, and 9
- **Caveats:** No live Gmail, iCloud Mail, USPS, or Apple Calendar payloads are stored in git. Demo Zoom URLs use example.com. Hard blocks are labeled by time, not by personal names. Pending send-approval calendar items are labeled by time only, not by personal names. Contacts, medical history, quiz contents, and email-split .txt outputs stay host-local and out of git.

## 1. Numbered Master Task List
16 tasks · 13 flagged parallel · 0 done.

| # | Task | Status | Owner | Dependencies | Parallel | Lane | Slots | Last updated (ET) |
|---:|---|---|---|---|---|---|---:|---|
| 1 | [Gmail triage last 4 days](tasks/001-gmail-triage-last-4-days.md) | in-progress | EmailOps | — | yes | P0 | 1 | 2026-12-03 12:25 PM ET |
| 2 | [iCloud Mail triage last 4 days](tasks/002-icloud-mail-triage-last-4-days.md) | in-progress | EmailOps | — | yes | P0 | 1 | 2026-12-03 12:25 PM ET |
| 3 | [USPS Huntington Bank mail tracking](tasks/003-usps-huntington-bank-mail-tracking.md) | queued | EmailOps | — | yes | P1 | 1 | 2026-12-03 9:00 AM ET |
| 4 | [Apple Calendar sync no overlaps](tasks/004-apple-calendar-sync-no-overlaps.md) | in-progress | EmailOps | 1, 2, 7 | no | P1 | 1 | 2026-12-03 12:25 PM ET |
| 5 | [Apple Reminders T minus 5](tasks/005-apple-reminders-t-minus-5.md) | queued | EmailOps | 4 | no | P1 | 0 | 2026-12-03 12:25 PM ET |
| 6 | [Zoom-link chaser T minus 60](tasks/006-zoom-link-chaser-t-minus-60.md) | in-progress | EmailOps | 4 | yes | P0 | 0 | 2026-12-03 12:25 PM ET |
| 7 | [Portal and LinkedIn responses](tasks/007-portal-and-linkedin-responses.md) | queued | EmailOps | — | yes | P0 | 0 | 2026-12-03 12:25 PM ET |
| 8 | [Public repo and SOP maintenance](tasks/008-public-repo-and-sop-maintenance.md) | in-progress | EmailOps | — | yes | P2 | 0 | 2026-12-03 12:25 PM ET |
| 9 | [run.exe and discernment-update hook](tasks/009-run-exe-and-discernment-update-hook.md) | in-progress | EmailOps | — | yes | P2 | 0 | 2026-12-03 12:25 PM ET |
| 10 | [Email split txt interview continuation grants](tasks/010-email-split-txt-interview-continuation-grants.md) | in-progress | EmailOps | 1, 2, 7 | yes | P0 | 0 | 2026-12-03 12:25 PM ET |
| 11 | [Split quiz lists AI healthcare other](tasks/011-split-quiz-lists-ai-healthcare-other.md) | in-progress | EmailOps | 10 | yes | P0 | 0 | 2026-12-03 12:25 PM ET |
| 12 | [Persistent contacts and resume profile](tasks/012-persistent-contacts-and-resume-profile.md) | in-progress | EmailOps | — | yes | P0 | 0 | 2026-12-03 12:25 PM ET |
| 13 | [Pending send-approval calendar items](tasks/013-pending-send-approval-calendar-items.md) | awaiting-approval | EmailOps | 4, 6 | no | P0 | 0 | 2026-12-03 12:25 PM ET |
| 14 | [Apple Calendar Reminders OS permissions](tasks/014-apple-calendar-reminders-os-permissions.md) | blocked | EmailOps | 4, 5 | yes | P1 | 0 | 2026-12-03 12:25 PM ET |
| 15 | [Last three voice call transcripts](tasks/015-last-three-voice-call-transcripts.md) | in-progress | EmailOps | — | yes | P1 | 0 | 2026-12-03 12:25 PM ET |
| 16 | [run-lib.sh empty NODE_BIN in run_play](tasks/016-run-lib-sh-empty-node-bin-in-run-play.md) | queued | EmailOps | 9 | yes | P2 | 0 | 2026-12-03 12:25 PM ET |

### Verified notes
- **1. Gmail triage last 4 days** — Sweep Gmail for the last 4 days. Reply to every unanswered job inquiry and scheduling email. Synthetic demo threads ship in PLAY.html; live mail stays behind git-ignored config. [2026-12-03 12:25 PM ET] Expand sweep to main inbox plus junk and spam. Produce a numbered categorized .txt split into Interview Requests, Continuation Forms/Quizzes, and Scholarships and Grants. Cross-check Indeed and LinkedIn links. No private bodies in git.
- **2. iCloud Mail triage last 4 days** — Same 4-day unanswered rule on iCloud Mail. Parallel with Gmail because the mailboxes are disjoint; do not paste private bodies into git. [2026-12-03 12:25 PM ET] Same expanded split on iCloud Mail: main inbox plus junk and spam, into Interview Requests, Continuation Forms/Quizzes, and Scholarships and Grants. Parallel with Gmail; no private bodies in git.
- **3. USPS Huntington Bank mail tracking** — Track USPS Informed Delivery pieces in the Huntington Bank category. Expected vs arrived. No account numbers, street addresses, or scan images in this repository.
- **4. Apple Calendar sync no overlaps** — 3–4 week horizon. No overlapping meetings (overrides Chaucer's temporary double-book rule). Hard block Tue/Thu 6–7 PM ET. Send Edgar the calendar/meeting link for every meeting created. [2026-12-03 12:25 PM ET] Newest dated instruction (2026-12-03 afternoon): bookable window is 8 AM–9 PM ET daily except Tue/Fri 6–7 PM ET (supersedes the earlier Tue/Thu 6–7 PM ET hard-block label). Enforce a 15-minute break between meetings, no overlaps, and T−5 Apple Reminders (task 5). Send the calendar/meeting link after every invite create or update.
- **5. Apple Reminders T minus 5** — One Apple Reminder five minutes before every live meeting. Overrides Chaucer's 1-hour reminder rule. Past meetings do not get a new reminder. [2026-12-03 12:25 PM ET] T−5 Apple Reminders remain required for every live meeting. Creation is gated on OS Calendar and Reminders permissions on Mac Studio, Mac Mini, and MacBook Air (see task 14).
- **6. Zoom-link chaser T minus 60** — Chase Zoom links continuously. If a video meeting still lacks a Zoom link 1 hour before start, delete it and notify Edgar (overrides Chaucer's 30-minute / later T−5 ladders). Phone interviews where the employer calls you are exempt. [2026-12-03 12:25 PM ET] Newest dated instruction: a scheduled interview without a Zoom link or a phone number does not exist. Chase until a Zoom link or phone number is received, then update the calendar invite and resend the invite link. Keep the T−60 auto-cancel rule for video meetings that still lack a link one hour before start. Phone interviews where the employer calls you remain exempt from auto-cancel.
- **7. Portal and LinkedIn responses** — Reply to LinkedIn InMail and job-portal threads. A non-repliable notification email is not the thread — open the portal. Tag [BLOCK:PORTAL] when a browser pass is required. [2026-12-03 12:25 PM ET] Include Indeed.com and LinkedIn.com profile and posting checks in the portal sweep. Feed resulting interview requests, continuation forms, scholarships/grants, and quizzes into the categorized .txt splits (tasks 10 and 11). Tag [BLOCK:PORTAL] or [BLOCK:CREDENTIAL] when a browser pass or credentials are required.
- **8. Public repo and SOP maintenance** — Keep SOP.md, MODUS-OPERANDI.md, GIT-TREE.md, and this ledger in sync. Run append-task.js --check and scripts/secret-scan.sh before every commit. No PII, no secrets. [2026-12-03 12:25 PM ET] Ledger expanded write-forward to tasks 10–16. Run append-task.js --check and scripts/secret-scan.sh after this filing. No PII, no secrets.
- **9. run.exe and discernment-update hook** — POSIX run.exe at app root and nested sub-apps; discern-update.js via Discerner :8795 or local Ollama. Every new app/sub-app must ship run.exe. [2026-12-03 12:25 PM ET] Related fix filed as task 16: scripts/run-lib.sh run_play uses NODE_BIN without calling find_node first, so an empty NODE_BIN breaks play execution. Do not treat that fix as already done.
- **10. Email split txt interview continuation grants** — Produce a numbered categorized .txt (private chat / host-local; not committed) splitting every interview-related item into Interview Requests, Continuation Forms/Quizzes, and Scholarships and Grants. Sources: Gmail and iCloud Mail main inboxes, junk, and spam, plus Indeed and LinkedIn. Prioritize AI-related items first, then finance, insurance, and healthcare. No private bodies, addresses, or personal emails in this public tree.
- **11. Split quiz lists AI healthcare other** — Produce split quiz .txt lists (host-local / private chat; not committed): AI Quizzes first (AI plus Health counts as AI), Healthcare and CRO / clinical-trial quizzes, and Other Quizzes. Use the shared resume profile and the host-local contacts file as source material for answers. Hold timed, proctored, or AI-disqualifying assessments for review. No quiz contents or credentials in this public tree.
- **12. Persistent contacts and resume profile** — Harvest and keep a persistent host-local contacts-and-history file on Mac Studio (working name edgar-contacts-and-history.md) plus the box resume profile (working name edgar-authoritative-profile.md). Sources include AI-usage contacts and clinical-trial contacts. Shared read-only across the interview-sweep, quiz, and calendar lanes. Medical history and contact PII stay host-local and git-ignored — never copy those contents into this public tree.
- **13. Pending send-approval calendar items** — Four pending send-approval calendar items, labeled by time only in this public tree: Thu 4 PM ET; Thu 7 PM ET; Fri 4 PM ET vs Fri 6 PM ET conflict; Mon 2026-12-07 4:15 PM ET confirmation. Do not send until explicit approval. After approval, enforce the 8 AM–9 PM ET window, Tue/Fri 6–7 PM ET hard block, 15-minute gaps, and no overlaps. A meeting without a Zoom link or phone number does not exist — chase, then update the invite and resend the link. No personal names, phones, or emails in this public tree.
- **14. Apple Calendar Reminders OS permissions** — Observed 2026-12-03: Apple Calendar read/write and Reminders read/write device tools report needs_permission on Mac Studio, Mac Mini, and MacBook Air. This blocks live calendar writes and T−5 reminder creation on those hosts. File [BLOCK:PERMISSION] until OS permission is granted on each host. No credentials in git.
- **15. Last three voice call transcripts** — Extract the last three voice calls from beginning to end as readable text for the private chat. Host-local / private-chat delivery only — do not commit transcripts or private bodies into this public tree.
- **16. run-lib.sh empty NODE_BIN in run_play** — Minor fix: scripts/run-lib.sh initializes NODE_BIN empty and defines find_node, but run_play invokes "$NODE_BIN" without calling find_node first, so plays fail when NODE_BIN is unset. Call find_node (or otherwise resolve node) before any run_play use of NODE_BIN. Keep this as a tracked item until the fix is verified with --check.

## 2. Modus Operandi
- **Write-forward only, no undo.** Move forward; never destroy the path behind. Status changes append a history row.
- **Secret-pattern scan before every commit.** scripts/secret-scan.sh must exit 0. Hits halt the commit. No tokens, keys, .env, phones, or personal emails.
- **Double-ledger every action.** execution-log.md plus a master-task-list history entry. Authored is not executed.
- **Block tags instead of silent stalls.** When a path cannot be written, file [BLOCK:…] with a non-secret reason.
- **Newest dated instruction wins.** This app's T−5 reminder, T−60 Zoom cancel, and no-overlap calendar rules supersede older Chaucer ladders.
- **Zero fabrication.** Never invent GREEN or LIVE. Report only observed statuses and hashes.
- **run.exe on every app and nested sub-app.** POSIX #!/usr/bin/env bash, chmod +x, --list / --help / direct plays via local Ollama Qwen. Required at every new app and nested sub-app root.
- **Discern then file.** Every chat prompt/response is classified by scripts/discern-update.js (Discerner 127.0.0.1:8795 or Ollama fallback) before write-forward updates.
- **Calendar availability and meeting existence (2026-12-03 afternoon).** Bookable window is 8 AM–9 PM ET daily except Tue/Fri 6–7 PM ET; enforce a 15-minute break between meetings; no overlaps; T−5 Apple Reminders. A scheduled interview without a Zoom link or a phone number does not exist — chase until received, then update the calendar invite and resend the link. Newest dated instruction wins over the earlier Tue/Thu hard-block label.

Full text: [modus-operandi.md](modus-operandi.md)

## 3. SOPs
- **Email & Calendar Operations SOP** (SOP.md (repo root)) — 4-day Gmail/iCloud/portal triage; USPS Huntington tracking; no-overlap Apple Calendar; T−5 reminders; T−60 Zoom auto-cancel with phone-employer-calls exempt.
- **Modus Operandi** (MODUS-OPERANDI.md (repo root)) — Write-forward git, secret scan, double-ledger, block tags, BioLama playable contract.
- **Ollama default** (SOP-OllamaDefault.md (repo root)) — Local inference at http://127.0.0.1:11434; pin 127.0.0.1 not localhost.
- **Git architecture (sibling, not copied)** (GbotAR0 SOP-GitArchitecture.md (external pointer)) — Separate repos, no force-push, GbotAR0-only credentials, AGNG2 quarantine stays out of this tree.
- **Discernment-update** (DISCERNER.md (repo root)) — Classify every chat prompt/response via Discerner :8795 or local Ollama; write-forward filing only.

Full text: [sops.md](sops.md)
