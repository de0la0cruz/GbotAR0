# MEMORY — Email & Calendar Operations

Durable, public-safe operating memory. Newest dated entry wins. Append-only: supersede with a dated line, never delete. No personal emails, phone numbers, tokens, passwords, or private medical or family-court data belong here. Personal deliverables (contact files, sweep outputs) live in git-ignored paths on the hosts.

## Standing rules (as of 2026-12-03 afternoon)

| Rule | Value |
|---|---|
| Bookable window | 8 AM-9 PM ET, every day |
| Hard block | **Tue and Fri 6-7 PM ET** (supersedes the older Tue/Thu block) |
| Buffer | 15 minutes between meetings; no overlaps |
| Reminder | Apple Reminder at **T-5** minutes |
| Join-path rule | **T-60**: chase for a Zoom link or phone number. Without a Zoom link or phone number the meeting does not exist. When received, update the calendar invite and send Edgar the link again. |
| Phone interviews where the employer calls | Exempt from the Zoom chase; a phone number still must be on file |
| Sends | Draft first; send only on Edgar's explicit approval |
| Timezone | America/Detroit |
| Voice generation | **ElevenLabs AI Creator** tier, via Chrome; female/male, French or English as specified; for all videos and podcasts moving forward (added 2026-12-03 7:42 PM ET). Never store ElevenLabs credentials in git. |

## Priority order

1. **AI** quizzes, interviews, applications (AI+Health counts as AI)
2. **Healthcare / CRO / clinical research**
3. Finance / insurance outreach (Rowan Financial last of the quiz lanes)
4. Sunderland (continue-to-apply, low)
5. Fastweb scholarship (low; roughly a month of runway to the Dec 31 deadline)

Quiz states tracked per item: taken / not taken / passed / failed, follow-up status, interview info and time, calendar updated, Edgar notified with link, job outcome. See `QUIZ-LIFECYCLE-TRACKER.md` and `QUIZ-EXECUTION-CONTEXT.md` when present.

## Accounts and logins

Never stored in git. Use the host keychain or ask Edgar. Check whether an account already exists, or can be linked through the originating site (for example Indeed), before creating one; fall back to Gmail sign-in only if neither works. Indeed and LinkedIn are already signed in in Edgar's own browsers; use those sessions rather than asking for passwords.

## Host map

| Host | Role | App path |
|---|---|---|
| Mac Studio | canonical, git working tree, local Ollama, Grok Build TUI | `~/Desktop/GbotAR0/apps/email-calendar-ops/` |
| Linux Box | canonical, mirror, no Ollama binary | `/workspace/GbotAR0/apps/email-calendar-ops/` |
| Mac Mini | mirror (watch free disk; do not stage or buffer there) | `~/Desktop/GbotAR0/apps/email-calendar-ops/` |
| MacBook Air | mirror | `~/Desktop/GbotAR0/apps/email-calendar-ops/` |

Mirrors are byte-identical copies verified by `SHA256SUMS`. One git writer at a time.

## Tooling conventions

- `./run.exe` (POSIX bash) lists and runs plays; `master-task-list/run.exe` is the nested sub-app launcher. Plays call local Ollama at `127.0.0.1:11434` (default host Qwen model).
- `run.exe` finds Node on its own (PATH, Homebrew, `~/.local/bin`, `/usr/local/bin`); no `export NODE_BIN=...` is needed.
- Hygiene: `./scripts/secret-scan.sh` -> `SECRET-SCAN OK`; `node master-task-list/append-task.js --check` -> `CHECK OK`.
- Grok Build TUI lives at `~/.grok/bin/grok` on the Studio. Handoff protocol: `SOP.md` section 14.
- Git: this app is a path-scoped tree inside the GbotAR0 hub (`apps/email-calendar-ops/`); see `GIT-TREE.md` and `app.manifest.json`. A separate public repository `de0la0cruz/email-calendar-ops` is its public mirror. Never force-push.


## Standing voice generation (added 2026-12-03 7:42 PM ET)

All videos and podcasts moving forward use **ElevenLabs AI** (Creator tier) through Chrome. Voices are female or male, in French or English, as specified for the piece. Credentials stay out of git. See `SOP.md` section 15 and `MODUS-OPERANDI.md` section 11.

## Lessons

- A subshell cannot set a variable for its parent: resolve Node once at launcher start, not inside `$(...)`.
- Personal sweep and contact files must be git-ignored before anything stages the tree.
- Counts and statuses only come from observation; "Authored is not executed."

*Effective 2026-12-03. Companions: `SOUL.md`, `SOP.md`, `MODUS-OPERANDI.md`.*

- 2026-12-03 9:27 PM ET: Adopted the Cloudflare Durable Objects control-room plan (SOP §16, MO §12). Registry entry is `registry-entry.json`. The rhizome section is `/workspace/edgars-ai-applications/rhizome-sections/email.md`. The hub Worker is on workers.dev and the edgaraiapps.com purchase is still in progress, so the app is not LIVE.


- 2026-12-04 afternoon ET: December financial-industry scheduling is cancelled; remaining December financial meetings move to January 2027 (Mon Jan 4 or Wed Jan 6, 10 AM or 2 PM ET). Outreach targets: about 100 non-financial Indeed applications/day and 50 LinkedIn messages/day, as drafts unless a standing send permission is granted. Grok TUI on the Studio may run authorized apply and quiz lanes from host-local context files; proctored or AI-disqualifying tests still need a named go-ahead. One Studio Ollama test should use a ~70B-class model (`OLLAMA-RUN.md`); host defaults are unchanged until that test is observed successful. New public docs: `CRITICAL-TASK-LIST.md`, `RHIZOME.md`, `PLAY-CARD.md`, `OLLAMA-RUN.md`, `PM-PLAYBOOK.md`. Blackouts still Dec 11–13 and Dec 24–27. No contact, medical, disability, or family-court data in git.
