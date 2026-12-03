# master-task-list

GbotAR0's master task list as a **versioned Git-tree application**.

- **Cloud location:** https://github.com/de0la0cruz/GbotAR0/tree/main/apps/master-task-list (`de0la0cruz/GbotAR0`, branch `main`)
- **Hosts:** Linux box `/workspace/GbotAR0/apps/master-task-list/`; Mac Studio, MacBook Air, Mac Mini `~/Desktop/GbotAR0/apps/master-task-list/`
- **Rules:** write-forward only (no undo, zero deletions), no secrets, strictly separate from AGNG2.

## Layout
| Path | Purpose |
|---|---|
| `MASTER-TASK-LIST.md` | Index: gleaning window, numbered table, MO and SOP summaries |
| `tasks/NNN-<slug>.md` | One versioned file per numbered task (status, owner, deps, ET timestamp, append-only history) |
| `master-task-list.json` | Source of truth (`schemaVersion`, `updatedAt`, `writeForwardOnly`, `tasks`, `modusOperandi`, `sops`, `reapportionment`, `gleaning`) |
| `modus-operandi.md`, `sops.md`, `reapportionment.md` | Standalone sections, generated from the JSON |
| `ai-activity/` | Isolated room: GbotAR0 and other AI agents' gleaned messages/actions (counts, no bodies) |
| `edgar-messages/` | Isolated room: Edgar's gleaned messages index + `swear-word-counter.json` / `SWEAR-WORD-COUNTER.md` |
| `cosmos-ledger-proposals/` | Double-ledger schema and proposals. PROPOSAL ONLY: nothing is written to the live chain |
| `append-task.js` | Zero-dependency Node CLI (Node 16+) |
| `app.manifest.json` | App manifest (registered in `apps/registry.json`) |

## Usage
```
node append-task.js --check                       # validate JSON + generated Markdown in sync
node append-task.js --add --title "New thing" --status queued --owner GbotAR0 --deps 4 --parallel --commit
node append-task.js --update 8 --status done --note "Qwen ready on Mini" --commit
node append-task.js --regen
```
`--commit` stages only this app directory and makes a local commit when run inside a git worktree. It never pushes or forces; push after verification. Under 1 GiB free it refuses (Mini halt rule). Every new Edgar prompt should add or update a task.

## Honest limits
Concurrency is the real SOP-Parallelism cap of 4-6 active workstreams (45 is aspirational only). The box chat store and audit log end on 2026-09-14; the Dec 2 window is covered from git, file mtimes and saved transcripts. Live-call audio is not on disk until the call ends.
