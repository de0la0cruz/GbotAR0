# Execution log

Append-only double ledger. Newest entry at the top. No secrets, phones, private emails, or employer identities.

## 2026-12-04 6:45 PM ET — 12-hour source and requirement list

- **Action.** Read iCloud bodies and Gmail for the last 12 hours. Rechecked Indeed messages and LinkedIn messages in Chrome. Did not start an AI interview, a timed quiz, or a voice screener. Did not send mail. Did not submit the open pharmacovigilance application. Did not enter a one-time application code.
- **Result.** In-scope items are either already finished, rejections, login-walled, or waiting on a fact that is not on file. Finance and sales were not answered. Public list: `SOURCE-REQUIREMENT-12H-2026-12-04.md`.
- **Evidence.** Secret scan is recorded with the commit. Indeed remained on a check page. LinkedIn and the tutor form remained on sign-in.

## 2026-12-04 6:40 PM ET — Mail sweep, quiz hold, calendar check

- **Action.** Read iCloud Mail subjects from Nov 30 through 5:50 PM ET. Checked Apple Calendar through Dec 25 and the Jan 13 row. Opened Gmail, LinkedIn messages, and Indeed messages in Chrome. Did not start, answer, or submit any quiz. Did not send mail. Did not delete or duplicate calendar events.
- **Result.** Fixed-time interviews already have calendar rows, including a T−5 on the Saturday morning video. One updated January invitation is already on the calendar. Gmail, LinkedIn, and Indeed stopped on sign-in or a bot check, so those three were not read. Quiz lanes stay prep-only.
- **Documentation.** Public list: `INTERVIEW-QUIZ-SWEEP-2026-12-04.md`. Host-local board: `private/live-chase-board-2026-12-04.md`. Tracker append below the EMA-4 lanes section.

## 2026-12-03 7:42 PM ET — Standing Voice Generation Rule (ElevenLabs Creator via Chrome)

- **Action.** Edgar issued a standing rule for all apps and hosts: all voices for videos and podcasts moving forward use ElevenLabs AI at the Creator tier, generated through Chrome; female or male, French or English as specified. No ElevenLabs credentials enter git.
- **Documentation.** Write-forward updates to `SOP.md` §15, `MODUS-OPERANDI.md` §11, `MEMORY.md`, `GIT-TREE.md`, and `master-task-list/` (new task plus MO note and SOP pointer). Mirrored to all four hosts. Nothing committed or pushed.
- **Evidence.** `./scripts/secret-scan.sh` and `node master-task-list/append-task.js --check` recorded after this filing.


## 2026-12-03 — live Ollama play runs (probe, gmail, zoom, icloud, calendar)

- **Action.** Ran `./run.exe probe`, `gmail`, `zoom`, `icloud`, `calendar` live against local Ollama (`127.0.0.1:11434`, v0.40.13) at 11:18 AM ET. All five exited 0 in about 12 s total. Probe selected `qwen3-coder:30b` (also present: qwen2.5:7b-instruct, qwen3.5, qwen2.5-coder:7b, qwen2.5:1.5b/0.5b, gemma4:12b, mistral).
- **Result.** Each play returned a DO NOW / DO NOT / REFER brief. These are advisory only: the plays still have no live Gmail / iCloud / Calendar adapter ("synthetic board"). Live data was read separately, read-only, by the operator.
- **Bug found.** On first run every play failed with `run-lib.sh: line 168: : command not found` because `NODE_BIN` is empty inside `run_play` (the resolver ran in a subshell). Workaround: `export NODE_BIN=$(command -v node)` before `./run.exe`. Proper fix: call the node resolver in `run_play` before the `$(...)` lookups. Not patched in this run.
- **Safety.** Nothing sent; no calendar events or reminders created, edited or deleted; no commit or push.

## 2026-12-03 12:25 PM ET — Job 3 live chase board filed


- **Action.** Job 3 read Apple Calendar (Dec 3–31) and the last 4 days of Gmail and iCloud Mail (read-only). Built a live Zoom-or-phone chase board and outreach packet. No mail was sent. No calendar or reminder writes were performed (`[BLOCK:APPROVAL]` / OS calendar and reminder permission still required).
- **Rule update applied.** A scheduled interview is tracked until a video join link or a phone number is on file. When either arrives, the calendar event is to be updated and the invite link resent to Edgar. Video meetings still get a T−60 flag if the join link is missing; they are not auto-deleted when a phone number is already on file.
- **Board location.** Gitignored `private/live-chase-board-2026-12-03.md` and workspace `/workspace/calendar-outreach-packet-2026-12-03.md`. Public Task 17 added as the durable pointer so items are not lost. Tasks 4, 5, and 6 received history notes (counts only).
- **Observed counts (no identities).** Today: 3 remaining video meetings with no join link and no usable phone; 1 video meeting with a contact phone but no confirmed join link; 1 Zoom-ID-only hold (no URL or passcode). Later horizon: additional link-pending holds, hard-block overlaps, and one AI-priority meeting that already has a Meet link and dial-in. New portal threads today: 3 (1 AI-adjacent). T−5 reminder gaps remain on several live meetings.
- **Evidence.** `node master-task-list/append-task.js --check` and `./scripts/secret-scan.sh` run after filing.


## 2026-12-03 — run.exe + discernment-update

- **Action.** Added root `run.exe` and nested `master-task-list/run.exe` (POSIX bash, chmod +x, `--list` / `--help` / direct plays via local Ollama Qwen). Added `scripts/discern-update.js` (Discerner `127.0.0.1:8795`, Ollama `127.0.0.1:11434` fallback) and write-forward `discerner/` archive. Documented the standing rule that every new app and nested sub-app must ship `run.exe`.
- **Documentation.** `DISCERNER.md`, `scripts/discern-update.md`, updates to INSTRUCTIONS / REFERENCE / PLAYBOOK / PLAY.html / SOP / MODUS-OPERANDI / GIT-TREE.
- **Evidence.** `./run.exe --list`, `node master-task-list/append-task.js --check`, `./scripts/secret-scan.sh` (recorded after this filing).

## 2026-12-03 — public repository stand-up

- **Action.** Built the public-safe Email & Calendar Operations tree from the Chaucer 6-file playable skeleton and the GbotAR0 master-task-list schema 1.1.0. Dashboard, SOP (updated T−5 reminder, T−60 Zoom cancel, no overlaps), modus operandi, eight numbered tasks, `append-task.js`, and `scripts/secret-scan.sh`.
- **Documentation.** This log; `GIT-TREE.md`; generated `master-task-list/*.md`.
- **Evidence.** `node master-task-list/append-task.js --check` → CHECK OK (8 tasks, 12 generated files in sync). `./scripts/secret-scan.sh` → SECRET-SCAN OK. Engine smoke: T−60 CANCEL, phone-employer-calls GREEN, overlap refused. CLI `--add` / `--update` / `--check` verified on a throwaway copy.
- **Browser verification (2026-12-03).** Tabs hide correctly; T−60 CANCEL is visible until watch runs; next-open-slot is in the future; weekend / Wednesday-before-11 / 5 PM end / 15-minute gap / Tue-Thu 6–7 PM hard block all refuse; mobile 390px does not overflow.
- **Not done.** Live Gmail / iCloud / USPS / Apple Calendar adapters (require git-ignored credentials and Edgar's approval). Demo board uses synthetic fixtures only.

- 2026-12-03 12:50 PM ET — t22u: added SOUL.md, MEMORY.md, app.manifest.json; SOP §12-14 (Tue/Fri block, never-idle work-stealing, Ollama + Grok TUI handoff); fixed run-lib.sh NODE_BIN; hub registry.json + EXTERNAL-REPOS.md rows added; ledger merged to 21 tasks (Studio + box). Nothing committed or pushed.

## 2026-12-04 ~2:20 PM ET — action sweep (read-only)
- Swept Gmail (inbox/Spam/Sent) and iCloud Mail (all folders) for Dec 1–4. Nothing sent, no calendar writes, no assessments started.
- Wrote sanitized `ACTION-NEEDED-2026-12-04.md`; full detail and drafts kept host-local in git-ignored `private/`.


## 2026-12-04 afternoon ET — operating docs bundle and PM playbook
- **Action.** Added public-safe `CRITICAL-TASK-LIST.md` (today's TUI apply and quiz lanes, LinkedIn 50/day and Indeed 100/day targets, Ollama 70B test, calendar work, December financial cancel / January restart), `RHIZOME.md`, `PLAY-CARD.md`, `OLLAMA-RUN.md`, and `PM-PLAYBOOK.md` (YC weekly goals, Salesforce V2MOM, OpenAI weekly / two-week / eight-week views, Anthropic monthly plans; sources linked). Dated write-forward notes on SOP, MEMORY, SOUL, MODUS-OPERANDI, PLAYBOOK, README, GIT-TREE, and INSTRUCTIONS. No mail sent, no calendar writes, no assessments started in this change.
- **Evidence.** `./scripts/secret-scan.sh` and `node master-task-list/append-task.js --check` run after filing (recorded with the commit).
