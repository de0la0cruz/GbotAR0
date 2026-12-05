# RHIZOME — How Email & Calendar Operations is connected

Public-safe map of this app's links. Pointers only: no history merges, no vendored trees, no secrets. Updated 2026-12-04 afternoon, America/Detroit (ET).

A rhizome here means many living copies and ledgers that stay in agreement by write-forward updates, not by one process silently rewriting another. This app never claims GREEN or LIVE.

## This app

- **Slug.** `email-calendar-ops` (agent name: EMAIL).
- **Hub path.** `apps/email-calendar-ops/` inside the public GbotAR0 repo (`https://github.com/de0la0cruz/GbotAR0`, branch `main`). No nested `.git` and no `.gitmodules`.
- **Public mirror.** `https://github.com/de0la0cruz/email-calendar-ops` (public-safe files only). Host copies of this folder are file mirrors, not separate clones.
- **Ledger.** `master-task-list/master-task-list.json`, checked with `node master-task-list/append-task.js --check`. Markdown under `master-task-list/` is regenerated, not hand-edited as the source of truth.
- **Registry.** This app feeds the hub only through `registry-entry.json`. It does not edit hub Worker files. `green` and `live` stay false until the domain and all four host heartbeats are verified end to end.

## GbotAR0 (parent hub)

GbotAR0 is the parent playable app and the **only writer and pusher** for the shared repos and for the canonical **Edgar's AI Applications** folders. This app is one path-scoped tree under that hub, same convention as the other per-chat apps.

- Hub SOP siblings used here: Git architecture, parallelism, sequentialism, work-stealing, four-host maximization, Ollama default, and canonical Applications paths (`docs/sops/SOP-CANONICAL-APP-LOCATIONS.md`).
- AGNG2 is pointer-only (external reference). Credentials and source files in that tree stay there and are never copied into this public folder.
- The box clone may have no GitHub credentials. In that case a commit is made locally, then GbotAR0 (or the signed-in Studio clone) pushes after a fast-forward. Never force-push.

## GbotQ1 (queue order)

`apps/gbotq1-queue-manager/` sets the order of work across lanes. It is a queue planner, not a second writer of this app's files.

- This app hands open email and calendar action items to Q1 as queue entries (see play-card `email.followup.queue`).
- Work-stealing (SOP §13) still applies inside this app: three or more workers share `master-task-list/master-task-list.json` and steal from the longest unblocked queue. Stealing is an append-only history row. It never means two git writers on the same tree.

## GbotS1 (status observer)

`apps/gbot-s1-status-monitor/` is a read-only status observer. It measures the same paths this app uses, posts counts and timestamps, and reports "heartbeat seen." It does not declare GREEN or LIVE.

- This app may send an unread or priority digest of counts (never message bodies) to S1 (`email.status.digest`).
- S1 writes forward only to its own files.

## master-task-list

The in-app ledger (`master-task-list/`) is the shared backlog for EMAIL. A second, hub-level `master-task-list/` may exist at the GbotAR0 root for fleet work; the two are linked by pointers and task titles, not by merging histories.

Sanitized actionable-email items are appended here. Identities, thread ids, and full drafts stay in git-ignored `private/`.

## Edgar's AI Applications folders

Every measurer scores completeness against these **same** paths and the shared `MANIFEST.json` (GbotAR0 `docs/sops/SOP-CANONICAL-APP-LOCATIONS.md`). Do not invent a second folder name for the count.

| Host | Canonical path |
|---|---|
| Linux box | `/workspace/edgars-ai-applications` |
| Mac Studio | `~/Desktop/Edgar's AI Applications` |
| Mac Mini | `~/Desktop/Edgar's AI Applications` |
| MacBook Air | `~/Desktop/Edgar's AI Applications` |
| iCloud Drive | `~/Library/Mobile Documents/com~apple~CloudDocs/Edgar's AI Applications` |

The box has no iCloud Drive copy; its tree is the `/workspace` path. The iCloud folder named **Edgar's AI Apps** is not this apps tree and is left out of the merge and the completeness count.

**Copy policy.** Studio and the box hold the full canonical copy. Mini and Air get a copy without the large media files, plus a note pointing to where those files live (Studio / iCloud / box). Nothing is deleted as a substitute for a verified copy. Mini stays above its 5 GB free-disk floor. One writer at a time; GbotAR0 copies and pushes.

This app's folder inside that Applications tree, when present, should stay byte-agreeable with `apps/email-calendar-ops/` in the hub (verified by checksums such as `SHA256SUMS`).

## Host roles for this app

| Host | Role | App path in the GbotAR0 clone |
|---|---|---|
| Mac Studio | Canonical working tree, local Ollama, Grok Build TUI | `~/Desktop/GbotAR0/apps/email-calendar-ops/` |
| Linux box | Canonical mirror / build box | `/workspace/GbotAR0/apps/email-calendar-ops/` |
| Mac Mini | Mirror (watch free disk; do not stage large buffers) | `~/Desktop/GbotAR0/apps/email-calendar-ops/` |
| MacBook Air | Mirror | `~/Desktop/GbotAR0/apps/email-calendar-ops/` |

## How work moves

1. Classify (Discerner at `127.0.0.1:8795`, else local Ollama).
2. File a ledger item (`append-task.js`) and, when it is a standing-rule change, a dated write-forward note in `SOP.md` or `MODUS-OPERANDI.md`.
3. Local plays run with `./run.exe` through Ollama (`OLLAMA-RUN.md`). Browser, GUI, or signed-in portal work hands off to Grok Build TUI on the Studio (`SOP.md` §14).
4. Q1 orders competing lanes when the fleet is busy. S1 observes. Hub registry and heartbeats stay in GbotAR0.
5. Secret-scan, `--check`, path-scoped commit, then a non-force push.

Companion files: `GIT-TREE.md`, `app.manifest.json`, `CRITICAL-TASK-LIST.md`.
