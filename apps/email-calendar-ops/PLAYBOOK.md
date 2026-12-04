# PLAYBOOK — Email & Calendar Operations

| Card | Trigger | Play |
|---|---|---|
| ECO-1 Four-day mail | Start of shift, or any new inbound | Sweep Gmail **and** iCloud Mail for the last 4 days. Queue every unanswered job inquiry and scheduling thread. Include LinkedIn InMail and job-portal messages. Reply; do not leave "queued" as a substitute for a send. |
| ECO-2 Portal exception | Notification email is non-repliable | Open the portal (LinkedIn / job board) and reply there. A no-reply notification is not the thread. |
| ECO-3 USPS Huntington | Informed Delivery digest | Log expected financial-institution pieces in the Huntington Bank category. Mark arrived only when the physical mail is in hand. Never commit scans, account numbers, or street images. |
| ECO-4 Book | Employer proposed a time, or Edgar asked to schedule | Find a non-overlapping slot on the 3–4 week horizon. Honor the 8 AM–9 PM ET window, the Tue/Fri 6–7 PM ET hard block, and 15-minute gaps. **No double-booking.** Create the Apple Calendar event, then send Edgar the calendar/meeting link. |
| ECO-5 Reminder | Meeting created or backfilled | Create one Apple Reminder **5 minutes before** start. Overrides Chaucer's 1-hour reminder. Past meetings get the calendar event only. |
| ECO-6 Zoom chase | Any video meeting without a link | Chase continuously (email, portal, thread). If a link lands, put it on the event **and** send Edgar the link itself. If still missing at **T−60**, delete the meeting and notify Edgar. |
| ECO-7 Phone exempt | Mode = employer calls you | GREEN by arrangement. Do not cancel for a missing Zoom link. Still book the calendar event and T−5 reminder. |
| ECO-8 Ledger | Any booking, reply, cancel, or arrival | Double-ledger: `execution-log.md` **and** `master-task-list` (`append-task.js --update`). Block-tag `[BLOCK:…]` when work cannot proceed. |
| ECO-9 Commit | Dirty tree | `./scripts/secret-scan.sh` then path-scoped commit. Never force-push. `--check` must pass. |
| ECO-10 Play launcher | Need a play command | `./run.exe --list` then `./run.exe <play>`. Nested ledger: `master-task-list/run.exe`. Every new app and nested sub-app ships its own `run.exe` (POSIX bash, `chmod +x`, Ollama Qwen). |
| ECO-11 Discern | Any chat prompt/response that might change the app | `./run.exe discern --prompt "…"`. Daemon `127.0.0.1:8795` else local Ollama. File write-forward into `discerner/` and, with `--apply`, into `INSTRUCTIONS.md` / `REFERENCE.md` / `PLAYBOOK.md` / `PLAY.html` / `master-task-list`. Never delete. |

Statuses: `blocked · awaiting-approval · in-progress · for-review · held · queued · done`.
Priority: P0 mail + Zoom + hard blocks, then P1 calendar/reminders/USPS, then P2 public-repo hygiene.

## Update 2026-12-03 afternoon

- ECO-4 Book now uses the **8 AM-9 PM ET** window with the **Tue/Fri 6-7 PM ET** hard block (not Tue/Thu), 15-minute buffers, and no overlaps.
- **Meeting existence:** no Zoom link or phone number = no meeting. Chase at T-60, then update the invite and resend the link to Edgar.
- **Never-idle:** a worker that finishes steals the next unblocked item from the longest queue (`SOP.md` section 13).
- **Handoff:** browser/GUI/host work goes to Grok Build TUI with the context package (`SOP.md` section 14).


## Update 2026-12-04 afternoon ET

| Card | Trigger | Play |
|---|---|---|
| ECO-12 Critical board | Start of shift, Friday review, or a standing-rule change | Read and refresh `CRITICAL-TASK-LIST.md`. File observed counts only. Follow `PM-PLAYBOOK.md` for the weekly metrics and V2MOM. |
| ECO-13 December financial pause | Any financial-industry meeting or quiz in December 2026 | Do not book new December financial slots. Draft a January 2027 move (Mon Jan 4 or Wed Jan 6, 10 AM or 2 PM ET) and send only on approval. Non-financial stays. |
| ECO-14 Grok TUI apply / quiz | Authorized applications, scholarships, or quizzes | Hand off on the Studio with the SOP §14 package plus `CRITICAL-TASK-LIST.md`. Ground answers in host-local context. Skip missing experience, fees, and AI-written-work bans. Do not start proctored or AI-disqualifying tests without a named go-ahead. |
| ECO-15 Outreach cadence | Indeed / LinkedIn prospecting | About 100 non-financial Indeed applications/day and 50 personalized LinkedIn messages/day. Drafts for approval (or a standing permission for a named batch). Not spam. |
| ECO-16 Ollama 70B test | Studio inference test | Follow `OLLAMA-RUN.md`. Record the observed model and result. Do not change the host default until success is observed. |
| ECO-17 Rhizome sync | After a commit, or when a host copy may have drifted | Mirror per `RHIZOME.md` and the canonical Applications SOP. Mini stays above the 5 GB floor. One git writer; no force-push. |
