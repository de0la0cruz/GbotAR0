# SOP — Email & Calendar Operations (Effective 2026-12-03)

**Authority.** Consolidated operating procedure for Edgar de la Cruz. Merges Chaucer's meeting / Zoom-link doctrine (`SOP-CONSOLIDATED` / Interview Calendar & Reminder SOP) with the **updated rules in this app**. Where an older Chaucer or GbotAR0 entry conflicts, this newer dated entry wins. Operating mode: write-forward only, maximum rigor, no undo, zero deletions. Never force-push.

Timezone for every clock in this SOP: **America/Detroit** (Eastern Time).

## 0. What this SOP governs

1. Job-inquiry and scheduling mail (Gmail, iCloud Mail, LinkedIn, job portals).
2. Physical mail arrivals in the Huntington Bank category via USPS Informed Delivery.
3. Apple Calendar bookings on a 3–4 week horizon.
4. Apple Reminders attached to those bookings.
5. Zoom-link chase and auto-cancel for video meetings.

Live credentials never enter git. This public tree holds rules, schemas, and synthetic fixtures.

## 1. Four-day mail triage (NEW standing rule)

Check the **last 4 days** of **Gmail and iCloud Mail**.

- Respond to **all unanswered job inquiries and scheduling emails**.
- Include **LinkedIn InMail** and **job-portal** threads. If the mailbox only holds a non-repliable notification, open the portal and reply there.
- An interview or screen is not "handled" until the reply is sent (or Edgar explicitly parks it) **and** the thread is marked on the board.
- Do not paste private bodies, phone numbers, or employer identities into this repository. Log a non-secret summary plus a content hash or local pointer.

## 2. USPS Informed Delivery — Huntington Bank category (NEW standing rule)

- Watch USPS Informed Delivery for pieces in the **Huntington Bank** category (statements and other financial-institution mail).
- Track **expected vs arrived**. Mark arrived only when the physical piece is in hand.
- Never commit Informed Delivery images, account numbers, or street addresses.

## 3. Apple Calendar — no overlaps (OVERRIDES Chaucer)

Chaucer's 2026-11-30 "double-book until we have a Zoom link" rule is **rescinded** for this app.

- **No overlapping meetings** on Apple Calendar. A link-pending video hold does **not** share a slot.
- Hard blocks are never double-booked. Standing hard block: **Tue/Fri 6–7 PM ET** (was Tue/Thu until 2026-12-03 afternoon).
- Interviews sit at least **15 minutes** apart.
- Default length is **60 minutes** unless the other party set a different length.
- Availability: **8 AM–9 PM ET daily** except the Tue/Fri 6–7 PM ET hard block, with 15-minute buffers and no overlaps (updated 2026-12-03 afternoon; supersedes the older weekday 9–5 / Wednesday-from-11 rule).
- Schedule across the **next 3–4 weeks**. Do not leave the horizon empty when unanswered scheduling mail exists.
- Default interview calendar: iCloud (never a local-only or Google-only event as the system of record).

## 4. Send Edgar the calendar / meeting link (NEW standing rule)

For **every meeting created**, send Edgar the **calendar link and/or meeting link** in the operator channel. Do not report "booked" without the link itself.

When a Zoom (or other video) link later arrives on any channel, it goes into the calendar event's location/notes **immediately**, and Edgar is alerted **with the link itself**, never just "a link arrived."

## 5. Apple Reminder at T−5 minutes (OVERRIDES Chaucer)

Chaucer's "one iPhone reminder one hour before" rule is **rescinded** for this app.

- Create **one Apple Reminder per live meeting**, due **5 minutes before** start, high priority, titled with the meeting and time.
- Past meetings (historical record) get the calendar event only — no reminder for a time already gone.
- A meeting is not booked until the calendar event **and** the T−5 reminder exist, both read back.

## 6. Zoom-Link Chaser — T−60 auto-cancel (OVERRIDES Chaucer)

Chaucer's ladders used a 30-minute delete (later a T−5 delete) and allowed double-booking while a link was pending. **This app:**

1. Chase Zoom links **continuously** from booking (reach out 72–48 hours out and keep chasing).
2. If a **video** meeting still lacks a Zoom link **1 hour before start**, **delete the meeting and notify Edgar**.
3. If a link is present at T−60, **proceed**.
4. **Exempt:** phone interviews where **the employer calls you**. Those are GREEN by arrangement — never deleted for a missing link.
5. Before deleting, verify the employer's own thread (email / portal / text) for a link or phone arrangement that never reached the calendar. If one is found, update the event instead and mark it GREEN.

Color clock used by the dashboard:

| Code | When |
|---|---|
| GREEN | Link on file, or phone-employer-calls |
| CHASE | Video, no link, more than 60 minutes out |
| CANCEL | Video, no link, ≤ 60 minutes to start → delete + notify |
| CANCELLED | Already deleted under this rule |

## 7. Bookkeeping (double-ledger)

Each reply, booking, reminder, cancel, or mail arrival is logged the moment it lands:

- `execution-log.md` (this tree, append-only)
- `master-task-list/` via `append-task.js --update` (history appends; nothing is deleted)

No booking counts as done until both ledgers exist. Use `[BLOCK:…]` tags from `GIT-TREE.md` when a path cannot be written.

## 8. Public-repo hygiene

- Secret-pattern scan before every commit (`./scripts/secret-scan.sh`).
- `node master-task-list/append-task.js --check` must pass when the ledger changed.
- GbotAR0 / AGNG2 credentials are never used here. No `AG_NG_GITHUB_TOKEN`. No force-push.

## 9. Local model default

Autonomous classification or drafting on a host that runs GbotAR0/Chaucer-style local inference uses `http://127.0.0.1:11434` per `SOP-OllamaDefault.md`. `./run.exe` plays and `scripts/discern-update.js` use the same daemon and the host Qwen default. A cloud model is an exception that requires Edgar's explicit instruction for that run.

## 10. `run.exe` on every app and nested sub-app (NEW standing rule, 2026-12-03)

Every new app and nested sub-app created moving forward **must** include an executable `run.exe` at that folder's root.

- POSIX script: `#!/usr/bin/env bash`, `chmod +x`, filename `run.exe`.
- Supports `--list`, `--help`, and running any of that app's play commands directly.
- Play commands run via local Ollama at `http://127.0.0.1:11434`, defaulting to that host's Qwen model.
- This tree ships `./run.exe` (Email & Calendar Operations) and `master-task-list/run.exe` (ledger sub-app).

## 11. Discernment-update (NEW standing rule, 2026-12-03)

Every chat prompt and response that would change this app is **actively discerned**, not passively logged. Implementation: `scripts/discern-update.js` + `DISCERNER.md`, modeled on GbotAR0's Discerner Protocol.

1. Prefer the Discerner daemon at `http://127.0.0.1:8795`.
2. If it is down, classify through local Ollama (`http://127.0.0.1:11434`).
3. File write-forward into `discerner/events/` and `discerner/classifications/`.
4. Decide whether and how to update the app, worktree, `INSTRUCTIONS.md`, `REFERENCE.md`, `PLAYBOOK.md`, `PLAY.html`, and `master-task-list`. `--apply` appends only.
5. Low-confidence work is `(c) hold-skip`. Never invent GREEN or LIVE.

---

*End of SOP. Effective 2026-12-03. Supersedes Chaucer's 1-hour reminder, 30-minute (and later T−5) Zoom deletion points, and temporary double-book rule **for this app**. Sibling documents: `MODUS-OPERANDI.md`, `DISCERNER.md`, GbotAR0 `SOP-GitArchitecture.md`, GbotAR0 `SOP-AppCreationModusOperandi.md`.*

## 12. Availability, hard block, and meeting existence (updated 2026-12-03 afternoon)

Supersedes the earlier Tue/Thu 6-7 PM ET block in this file.

- Bookable window: **8 AM-9 PM ET daily**, except the hard block **Tue and Fri 6-7 PM ET**.
- **15-minute buffer** between meetings. No overlaps.
- Apple Reminder at **T-5** minutes.
- **A meeting without a Zoom link or a phone number does not exist.** At T-60 chase the sender (draft first; send on approval). When the link or number arrives, update the calendar invite and send Edgar the link again.
- Priority: AI (incl. AI+Health) -> Healthcare/CRO -> Rowan Financial last; Sunderland and Fastweb low.

## 13. Never-Idle Work-Stealing Backlog (NEW standing rule, 2026-12-03)

Sibling of GbotAR0 `SOP-WorkStealing`. Purpose: no lane sits idle while another has a long line.

1. **Three or more workers** run in parallel (the real concurrency cap is recorded in `master-task-list/reapportionment.md`; more hosts may add workers).
2. **One shared backlog** is the machine source of truth: `master-task-list/master-task-list.json`. Every item has an owner, lane, priority, dependencies, and a blocked flag.
3. Each worker keeps its own queue. When a worker **finishes or goes idle, it immediately steals** the next highest-priority **unblocked** item from the **longest** queue. Ties go to the higher priority lane (AI first).
4. Blocked items (login, OS permission, Edgar approval) are marked `blocked` with a `[BLOCK:<code>]` reason and are skipped, not waited on. The worker steals something else.
5. A steal is recorded as an append-only history entry on the task (who took it, from which queue, when). No deletions; reassignment is a new entry.
6. Only one git writer at a time; stealing never means two writers on the same tree. Writes go through `append-task.js`.
7. Review the queue lengths at every worker completion. If any worker is idle with work pending anywhere, that is a defect to log.

## 14. Ollama `run.exe` + Grok TUI Handoff Protocol (NEW standing rule, 2026-12-03)

1. **Local lane.** On the Mac Studio, `./run.exe <play>` runs plays through local Ollama (`127.0.0.1:11434`, default host Qwen). Use it for classification, briefs, and ledger work. It needs no GUI.
2. **When to hand off.** If a task needs the local browser, GUI, a signed-in session (Indeed, LinkedIn, DataAnnotation, Turing), keychain, or any host access beyond sandboxed tools, hand off to **Grok Build TUI** (`~/.grok/bin/grok`) on the Studio. The same applies to a Grok TUI attached to the GbotAR0 folder, or the AGNG2 project's Grok TUI pointed at `GbotAR0`.
3. **Context package** (hand off all of these, read-only for secrets): `SOUL.md`, `MEMORY.md`, `SOP.md`, `MODUS-OPERANDI.md`, `master-task-list/` (`MASTER-TASK-LIST.md`, `master-task-list.json`), `QUIZ-LIFECYCLE-TRACKER.md`, `QUIZ-EXECUTION-CONTEXT.md` (include the last two once they exist), plus the specific task id and acceptance test.
4. **Launch shape** (interactive or headless):
   `~/.grok/bin/grok --cwd ~/Desktop/GbotAR0/apps/email-calendar-ops "Read SOUL.md, MEMORY.md, SOP.md, MODUS-OPERANDI.md and master-task-list/MASTER-TASK-LIST.md, then execute task <id>. Draft before send. Never start proctored quizzes."`
   Use `--add-dir ~/Desktop/GbotAR0` to give it the hub, and `-p "<prompt>"` for headless runs.
5. **Guardrails for the receiving Grok.** Never read `.env`, `.credentials`, or token files. Never submit forms, send messages, or start proctored/no-AI quizzes without Edgar's explicit approval. Write-forward only; log every action in `execution-log.md` and the task history.
6. **Return path.** The receiver reports results by appending to the task's history and `execution-log.md`; the Ollama lane then regenerates the ledger (`--regen`) and runs `--check` and `secret-scan.sh`.

*Added 2026-12-03.*

## 15. Standing Voice Generation Rule (NEW standing rule, 2026-12-03 7:42 PM ET)

Effective 2026-12-03 7:42 PM ET. Applies to this app and every host copy (Mac Studio, Mac Mini, MacBook Air, Linux box).

From now on, **all voices for videos and podcasts** are generated with **ElevenLabs AI**:

1. **Subscription.** Edgar's ElevenLabs **Creator** tier.
2. **How.** Generate voices **through Chrome**, using the existing signed-in Creator session. Do not put ElevenLabs API keys, session cookies, or account credentials in this tree.
3. **Voices.** Female or male, as specified for the piece.
4. **Languages.** French or English, as specified for the piece.
5. **Scope.** All videos and podcasts moving forward. When this app, or a Grok TUI / Ollama handoff from this app, needs spoken audio for a video or podcast, use ElevenLabs Creator via Chrome rather than any other TTS path.

If a voice job needs the signed-in Chrome session, hand off per SOP §14 (Grok Build TUI or a 1:1 chat). Never invent a voice or substitute a different provider without Edgar's explicit instruction.

*Added 2026-12-03 7:42 PM ET.*

## §16 Application Structure & Live Control Room (adopted 2026-12-03, 9:27 PM ET)
- Edgar's app structure is a projection of the real Studio folders and Git trees. The hub control room runs on Cloudflare Workers Free with SQLite Durable Objects and the Agents SDK. It has HostStatusAgent for studio, mini, air and box, and AppRegistryAgent with group facets.
- The hub's generated registry (`build-registry.py` writes `src/registry.json`) is the single source of truth. This app feeds it only through `registry-entry.json` (name, slug, group `group/gbotar0-apps`, repo, ledger tip, `green` and `live` both false). This app never edits hub files.
- `/app/email-calendar-ops` and `/topology` are generated by the hub. The public status payload for this app holds counts and timestamps only, never emails, phone numbers, names or calendar contents.
- Heartbeats run every 5 minutes, with a host-local `state/LAST_EDGE.json` stamp so a host resumes after sleep without double-claiming work. They use launchd on the Macs and systemd on the box. The hub owns the clients and the `x-edgar-key`. The key is never written in this tree.
- AGNG2 stays pointer-only. Only the hub merges and pushes. Lanes write inside their own folders. Nothing is GREEN or LIVE until the domain is attached and all four heartbeats check out end to end.


## §17 December 2026 operating update (2026-12-04 afternoon ET)

Newest dated rules; they do not delete earlier sections.

1. **Financial scheduling.** No new financial-industry appointments in December 2026. Remaining December financial meetings are cancelled or moved to January 2027 (default offers: Mon Jan 4 or Wed Jan 6, 10 AM or 2 PM ET). Notices go out as drafts first. Non-financial meetings stay. Availability, hard block, buffers, and the Dec 11–13 / Dec 24–27 blackouts still apply (§12).
2. **Outreach targets.** About 100 non-financial Indeed applications per day, and about 50 personalized LinkedIn messages per day, as drafts for Edgar's approval (or under a standing permission he grants for a named batch). Not spam. Credentials never enter git.
3. **Grok TUI lanes.** Authorized apply and quiz work is handed to Grok Build TUI on the Studio with the §14 context package, plus `CRITICAL-TASK-LIST.md`. Timed, proctored, or AI-disqualifying assessments still need a named go-ahead for that test. Answers are grounded in host-local source and context files; experience is never invented.
4. **Ollama.** Local `./run.exe` remains the default inference path. One Studio test should use a ~70B-class model and be steered to a successful play (`OLLAMA-RUN.md`). Everyday default models are unchanged until that success is observed.
5. **Board and playbook.** Daily lanes live in `CRITICAL-TASK-LIST.md`. Connections live in `RHIZOME.md`. Commands live in `PLAY-CARD.md`. Project-management cadence lives in `PM-PLAYBOOK.md`.

*Added 2026-12-04 afternoon ET.*
