# latest-in-ai — Latest in AI (GbotL1)

Sub-app of the GbotAR0 hub (`apps/latest-in-ai/`). Created/updated 2026-12-02 (America/Detroit) under GAR-53 at Edgar's approved directive.

| Field | Value |
|---|---|
| Agent | GbotL1 (`10b4b87c-776b-4ccf-b1d8-1e1be2b48e8b`) |
| Role | Primary-source tracker for OpenAI/Codex, xAI/Grok, Mistral/Vibe and Cursor (Claude omitted for now). Rhizombics podcast + social rollout. Hunt is not an act. Upstream to GbotAR0. |
| Git tree | Own path-scoped tree `apps/latest-in-ai/` in `https://github.com/de0la0cruz/GbotAR0.git` (`main`). Standalone app repo: https://github.com/de0la0cruz/latest-in-ai (`main` @ `0374e7c`, v1.0.0, approved by Edgar Dec 3, 2026). |
| Rhizomic link | AGNG2 (`https://github.com/de0la0cruz/agng-corpus-architect.git`) by manifest/external reference only: zero merged history, no vendored files, no shared working directory or `.git`. Recorded in root `EXTERNAL-REPOS.md`. |
| Hosts | Canonical Mac Studio + Linux box; mirrors Mac Mini + MacBook Air. Mini is below its 5 GB floor: never stage there. |
| Ollama | Directive: runs on the Linux box. Verified 2026-12-02: binary NOT found on the box shell; present on Studio (running), Mini, Air. See `app.manifest.json` `hostTopology.ollama`. |
| SOPs | SOP-GitArchitecture, SOP-Parallelism, SOP-Sequentialism, SOP-WorkStealing, SOP-Four-Host-Maximization, SOP-NativeMCP-BrowserFallback |

## Playable manifest

`app.manifest.json` lists entrypoints, SOPs, rhizomic links and host topology. An autonomous runner loads `README.md`, then the manifest, runs only `read`/`verify` entrypoints freely, and asks Edgar before any external or gated act.

Entrypoints: `hunt-morning` (local-write); `critic` (local-write); `search` (local-write); `ship` (local-write).

## Rules

- Zero secrets, tokens or keys in this folder; secret-pattern scan before every commit.
- Zero deletions on any host until verified. One git writer per repo at a time. No force-push.

## Standalone app

`standalone.manifest.json` describes the app on its own (version 0.3.4-micro-wed, `bin/hunt-morning`, `bin/hunt`, `bin/ship`) independent of GbotAR0; it is also linked inside GbotAR0 as this sub-app. Hunt is not an act; acts route through GbotAR0.

## Standalone app v1.0.0 (2026-12-03)

| Field | Value |
|---|---|
| Repo | https://github.com/de0la0cruz/latest-in-ai (`main` @ `0374e7c`) |
| Ledger | `latest-in-ai-ledger-1` (`ledger/cosmos_chain.jsonl`; `python3 ledger/chain_cli.py verify` → `VALID`) |
| Docs | `MODUS_OPERANDI.md`, `SOP.md`, `SOURCES.md`, `CONTEXT_DUMP.md`, `MASTER_TASK_LIST.md`, `TASKS.json` |
| App | `python3 app.py status` · `python3 app.py serve` · `PLAY.html` |
| Host paths | box `/workspace/bot-repos/latest-in-ai`; Studio, Mini, Air `~/Desktop/bot-repos/latest-in-ai` |
