# Email & Calendar Operations

> **START HERE — [`ACTION-NEEDED-2026-12-04.md`](ACTION-NEEDED-2026-12-04.md)** (sanitized action list, Fri Dec 4 2026). Full detail with drafts: host-local `private/ACTION-NEEDED-2026-12-04.private.md` (git-ignored).


Public-ready operations app for **Edgar de la Cruz**: a four-day Gmail + iCloud Mail triage board, USPS Informed Delivery tracking for Huntington Bank category mail, a non-overlapping Apple Calendar scheduler (3–4 week horizon), a five-minute-before Apple Reminder checklist, and a Zoom-link chaser that auto-cancels video meetings still missing a link one hour before start.

Part of Edgar's open bot family, built on the **Chaucer / BioLama pattern**: every app is instruction-and-reference based and *playable*. Run `./run.exe --list` or open `PLAY.html` and operate the board offline. Demo data is synthetic. No private mail, phones, addresses, recruiter names, or credentials live in this repository.

**Standing rule:** every new app and nested sub-app ships an executable `run.exe` (POSIX bash, `chmod +x`) that lists and runs that app's plays through local Ollama.

## Open for peer review

This repository is **public** and open for review. Issues and pull requests are welcome — see [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Files

| File | Purpose |
|---|---|
| `INSTRUCTIONS.md` | How to run and operate the app |
| `REFERENCE.md` | Role, rules, data model, glossary |
| `PLAYBOOK.md` | Operator cards for each watch |
| `PLAY.html` | Playable dashboard (loads `app/`) |
| `TASKS.json` | Machine-readable BioLama task hook |
| `execution-log.md` | Append-only execution history |
| `GIT-TREE.md` | Canonical tree and write rules |
| `SOP.md` | Consolidated operating procedure (newest dated rules win) |
| `MODUS-OPERANDI.md` | Write-forward git, secret scan, double-ledger, block tags |
| `run.exe` | POSIX bash play launcher (`--list`, `--help`, any play via Ollama Qwen) |
| `master-task-list/` | Schema 1.1.0 task ledger + `append-task.js` + nested `run.exe` |
| `scripts/secret-scan.sh` | Tokens, keys, `.env`, phones, personal emails |
| `scripts/discern-update.js` | Discerner hook (`127.0.0.1:8795` / Ollama fallback) |
| `DISCERNER.md` | Classify-then-file protocol |
| `SOP-OllamaDefault.md` | Local model default: `http://127.0.0.1:11434` |
| `CRITICAL-TASK-LIST.md` | Today's lanes and daily targets (public-safe board) |
| `RHIZOME.md` | Links to GbotAR0, GbotQ1, GbotS1, ledgers, and Applications folders |
| `PLAY-CARD.md` | Human-readable play card (`playcard.json` is the machine form) |
| `OLLAMA-RUN.md` | How to run `./run.exe` through local Ollama, including the Studio 70B test |
| `PM-PLAYBOOK.md` | Project-management cadence adapted from YC, OpenAI, Anthropic, and Salesforce |

## Run it

```bash
./run.exe --list
./run.exe serve
# dashboard: http://127.0.0.1:43173
```

Or open `PLAY.html` directly in a browser. Progress is stored only in that browser.

```bash
node master-task-list/append-task.js --check
./scripts/secret-scan.sh
./run.exe --list
```

## Principles

- Write-forward only: append, never rewrite or delete history.
- Newest dated instruction wins.
- No overlapping meetings. Hard block: Tue/Fri 6–7 PM ET.
- Apple Reminder at **T−5 minutes**. Zoom-link cancel at **T−60 minutes** (phone interviews where the employer calls you are exempt).
- Local-first: model calls go to a local Ollama daemon by default.
- No secrets and no personal data ever live in this repo.
- December 2026 financial-industry scheduling is cancelled; January 2027 is the restart (see `CRITICAL-TASK-LIST.md`).

## License

MIT — see [`LICENSE`](LICENSE).
