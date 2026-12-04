# PLAY-CARD — Email & Calendar Operations (EMAIL)

Human-readable play card for this app. Machine form: `playcard.json` (schema `gbotar0.playcard/v1`). Updated 2026-12-04 afternoon, America/Detroit (ET).

**Repo (hub):** `https://github.com/de0la0cruz/GbotAR0/tree/main/apps/email-calendar-ops`  
**Public mirror:** `https://github.com/de0la0cruz/email-calendar-ops`  
**Visibility:** public — no secrets, contact data, or private records.  
**Inference:** local Ollama at `http://127.0.0.1:11434`; Discerner at `http://127.0.0.1:8795/discern`.

Load order before acting: `SOUL.md` → `MEMORY.md` → `SOP.md` → `MODUS-OPERANDI.md` → this card → `CRITICAL-TASK-LIST.md` → `master-task-list/`.

## Owner commands

| Command | What it does |
|---|---|
| `EMAIL: triage` | Sweep the last 4 days of Gmail, iCloud Mail, and USPS Informed Delivery (Huntington Bank category). Surface unanswered job and scheduling threads as draft cards. Never auto-send. |
| `EMAIL: schedule & chase` | Book non-overlapping Apple Calendar slots on a 3–4 week horizon, add T−5 Apple Reminders, and chase a join path at T−60 (phone interviews where the employer calls you are exempt from Zoom cancel). December financial meetings are not newly scheduled; they are cancelled or moved to January 2027. |
| `EMAIL: sync` | Run the secret-scan, write-forward commit, and mirror to box, Studio, Mini (only if above the 5 GB floor), and Air. Verify `./run.exe --list` on each host. Push is a separate, non-force step. |
| `EMAIL: apply & quiz (TUI)` | Hand authorized non-financial apply and quiz work to Grok Build TUI on the Studio with the SOP §14 context package. Stop at sign-in, fees, or proctored / AI-disqualifying tests that lack a named go-ahead. |
| `EMAIL: outreach` | Draft up to about 100 Indeed applications and 50 LinkedIn messages per day (non-financial, not spam). Send only after approval or a standing permission for a named batch. |
| `EMAIL: ollama-test` | On the Studio, run the 70B-class Ollama test in `OLLAMA-RUN.md` and record the observed result. |

## Bot commands

| Id | Command | Mode | Summary |
|---|---|---|---|
| 85 | `email.inbox.triage` | read | Last 4 days of Gmail + iCloud Mail + USPS Informed Delivery (Huntington category). |
| 86 | `email.search <query>` | read | Search threads by sender, subject, or workstream. |
| 87 | `email.thread.read <id>` | read | Read a thread and extract commitments and deadlines (do not write bodies into git). |
| 88 | `email.draft.create <to> <subj>` | gate | Create a draft card. Never auto-send. |
| 89 | `email.draft.mailbox <id>` | write-forward | Save a draft in the mailbox when requested. |
| 90 | `email.attachments.fetch <id>` | write-forward | Download an attachment to a box staging folder (git-ignored if personal). |
| 91 | `email.receipt.extract` | write-forward | Extract order or verification receipts for the ledger (counts and hashes only in git). |
| 92 | `email.school.check` | gate | Flag school or private-app mail without leaking personal data into public repos. |
| 93 | `email.followup.queue` | relay | Hand open action items to GbotQ1. |
| 94 | `email.status.digest` | relay | Send unread or priority counts to GbotS1 (no bodies). |
| 95 | `email.unsub.audit` | read | List noisy senders for cleanup review. |
| 96 | `email.contacts.verify <addr>` | gate | Verify a recipient before drafting. |
| 97 | `email.ics.extract` | write-forward | Place invites into non-overlapping iCloud calendar slots; T−5 reminders; T−60 join-path chase. |
| 98 | `email.discern.emit` | relay | Send a non-secret actionable summary to Discerner `:8795`. |
| 99 | `email.pii.guard` | gate | Block private bodies, addresses, and medical or family-court data from public git. |
| 100 | `email.confirm.gate` | gate | Wait for explicit owner send approval before any outbound mail. |

## How to run a play

```bash
./run.exe --list
./run.exe --help
./run.exe <play>
./run.exe --model NAME <play>    # optional model override
```

Details: `OLLAMA-RUN.md`, `PLAYBOOK.md`, `INSTRUCTIONS.md`. Nested ledger: `master-task-list/run.exe --list`.
