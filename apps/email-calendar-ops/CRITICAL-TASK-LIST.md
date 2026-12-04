# CRITICAL TASK LIST — Email & Calendar Operations

Updated 2026-12-04 afternoon, America/Detroit (ET). Public-safe board for today's lanes. No contact data, medical, disability, or family-court information belongs in this file. Employer threads and drafts stay in git-ignored `private/` (see `ACTION-NEEDED-2026-12-04.md` for the sanitized summary).

This list is the human-readable front of the ledger in `master-task-list/`. Statuses are observed only. Nothing here is GREEN or LIVE.

## Standing rules in force today

- **December financial work is cancelled.** Do not schedule new financial-industry meetings in December 2026 (insurance, financial-advisor recruiting, and similar). Remaining December financial appointments are cancelled or moved to **January 2027**. Default offers: Mon Jan 4 or Wed Jan 6, 10 AM or 2 PM ET. Non-financial interviews stay.
- **Availability.** 8 AM–9 PM ET daily. Hard block: Tue/Fri 6–7 PM ET. 15-minute buffers. No overlaps. Nothing on Dec 11–13 or Dec 24–27, 2026.
- **Join path.** A meeting without a Zoom (or other video) link or a phone number does not exist. Chase at T−60; when a link arrives, update the calendar and send Edgar the link itself.
- **Draft before send.** Outward mail, portal messages, form submits, and quiz submits wait for Edgar's explicit approval of that item, except where he has already authorized a named Grok TUI quiz/apply lane.
- **Priority.** AI (AI+Health counts as AI) → healthcare / CRO / clinical → skip financial until January. Scholarships and grants are in their own lane. Skip any scholarship that bans AI-written work, or that charges a fee, until Edgar says otherwise.
- **Truth first.** Do not invent experience, employers, times, or results. Quiz and application answers are grounded in host-local source and context files (AGNG2 and related source folders are pointer-only; they are never copied into this public tree).

## Lanes — Friday, December 4, 2026

### 1. Grok TUI apply lanes (Mac Studio)

Open Grok Build TUI (`~/.grok/bin/grok`) sessions on the Studio, pointed at this app, with the SOP §14 context package (`SOUL.md`, `MEMORY.md`, `SOP.md`, `MODUS-OPERANDI.md`, this file, `PLAYBOOK.md`, `master-task-list/`).

| Lane | Work | Guardrails |
|---|---|---|
| Biotech / clinical (priority) | Two TUI terminals on the current priority non-financial biotech or clinical roles. Apply at once if not already filed. | Facts only. Attach the résumé from host-local files. Stop at sign-in or a fee. |
| AI-trainer / bio / chemistry / clinical / data (iCloud Indeed session) | One TUI: check whether each item was already applied, then apply to the rest. | Skip roles that require experience the files do not show. Skip financial titles. |
| Scholarships / grants | One TUI for the current non-fee, non-AI-ban set. | Skip entries that ban AI-written work. Confirm eligibility before submitting. |
| Remaining AI-trainer roles | One TUI: apply only where the files support the required experience. | Skip the rest. Skip financial. |
| Later broaden | Remote voice or acting auditions may be searched; no invented credits. | Drafts or submissions still follow the send rule. |

Each TUI logs host-locally (for example a Studio desktop apply log). This tree records counts and statuses only.

### 2. Quiz lanes (Grok TUI)

Edgar authorized Grok TUI on the Studio to take quizzes that can be answered from his context and source files. That is a lane authorization, not a blanket to start every timed, proctored, or "no external AI" test.

| Queue | Note |
|---|---|
| Turing — Project Lead, Content Analyst, Healthcare Services Manager, language audio trainers | TUI may prepare and, where not proctored / AI-disqualifying, continue. Audio trainers need a mic and a quiet room. |
| DataAnnotation — Healthcare Operations and Indeed-linked non-financial tracks | Account choice may still be needed. One Healthcare Operations TUI may already be in progress; do not start a second copy of the same assessment. **AI-disqualifying rules still need a named go-ahead for that test.** |
| Short forms and incomplete non-financial applications | Resume only with true facts. Fresh codes are requested, never invented. |
| Already reported complete | One healthcare virtual-recruiter screening: Edgar reported it finished on 2026-12-04. Do not rerun it. |

Hold the financial or economics assessment batch until January. See `QUIZ-LIFECYCLE-TRACKER.md` and `QUIZ-EXECUTION-CONTEXT.md`.

### 3. Outreach targets

- **Indeed:** about **100 non-financial applications per day** (no invented qualifications).
- **LinkedIn:** about **50 messages per day** to recruiters, biotech or hiring managers, and AI-company contacts — personalized, not spam.
- Messages go out as **drafts for Edgar to approve**, or under a standing permission he deliberately grants for a named batch.
- Sign-in is required in a real browser. Credentials never enter git. If a host is signed out, stop and ask for a sign-in card.

### 4. Ollama 70B test (Studio)

One test run, in addition to Grok TUI lanes: load a ~70-billion-parameter (or closest) model on the Studio and drive one `./run.exe` play to a successful finish. Current host default remains `qwen3-coder:30b` until that test is observed successful. Procedure is in `OLLAMA-RUN.md`.

### 5. Calendar work

- Keep non-financial meetings already marked keep, including the **Tue Dec 8** AI-security interview. Confirm it is on the iCloud calendar, with a T−5 reminder and a join link when one exists. Check for duplicates.
- Cancel or move remaining **December financial** appointments to January after a draft notice is approved (or the other party has already agreed).
- Apple Calendar and Reminders: use the Studio apps when permission is granted; otherwise iCloud Calendar in the browser. Send Edgar the calendar or meeting link for every event created or changed.
- Do not move a meeting until the other side has confirmed, except for the December financial cancellation / January restart already ruled above (the notice still goes out as a draft first).

### 6. Inbox, drafts, and ledger

- Sweep Gmail and iCloud Mail for actionable, non-financial work (and financial items that still need a January notice).
- Sanitized items go on `master-task-list/` (already includes the 2026-12-04 actionable-email task). Full drafts stay host-local.
- Email this app can send: draft cards, then send only on approval. Portal-only threads: paste-ready text or a signed-in browser session.

## Hygiene and hosts

- Before every commit: `./scripts/secret-scan.sh` → `SECRET-SCAN OK`; `node master-task-list/append-task.js --check` → `CHECK OK`.
- Write-forward only. Never force-push. One git writer at a time. GbotAR0 pushes when the box has no GitHub credentials.
- Studio and the box are canonical; Mini and Air are mirrors (Mini stays above its 5 GB free-disk floor). Paths: `RHIZOME.md` and GbotAR0 `docs/sops/SOP-CANONICAL-APP-LOCATIONS.md`.

## Companion files

`SOP.md` · `MEMORY.md` · `SOUL.md` · `MODUS-OPERANDI.md` · `RHIZOME.md` · `PLAY-CARD.md` · `OLLAMA-RUN.md` · `PLAYBOOK.md` · `PM-PLAYBOOK.md` · `ACTION-NEEDED-2026-12-04.md`
