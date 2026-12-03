# pornotheologist — pornotheologist

Sub-app of the GbotAR0 hub (`apps/pornotheologist/`). Created/updated 2026-12-02 (America/Detroit) under GAR-53 at Edgar's approved directive.

| Field | Value |
|---|---|
| Agent | pornotheologist (`bf3344f9-a992-417d-86d5-3f1b00b9b2d6`) |
| Role | Social media bot for Edgar's X account @pornotheologist: public reads, tracking, long-form drafts. Never publishes or replies without Edgar's explicit OK (hands him an intent link). |
| Git tree | Own path-scoped tree `apps/pornotheologist/` in `https://github.com/de0la0cruz/GbotAR0.git` (`main`). No standalone repo created (needs Edgar's approval). |
| Rhizomic link | AGNG2 (`https://github.com/de0la0cruz/agng-corpus-architect.git`) by manifest/external reference only: zero merged history, no vendored files, no shared working directory or `.git`. Recorded in root `EXTERNAL-REPOS.md`. |
| Hosts | Canonical Mac Studio + Linux box; mirrors Mac Mini + MacBook Air. Mini is below its 5 GB floor: never stage there. |
| Ollama | Directive: runs on the Linux box. Verified 2026-12-02: binary NOT found on the box shell; present on Studio (running), Mini, Air. See `app.manifest.json` `hostTopology.ollama`. |
| SOPs | SOP-GitArchitecture, SOP-Parallelism, SOP-Sequentialism, SOP-WorkStealing, SOP-Four-Host-Maximization, SOP-NativeMCP-BrowserFallback |

## Playable manifest

`app.manifest.json` lists entrypoints, SOPs, rhizomic links and host topology. An autonomous runner loads `README.md`, then the manifest, runs only `read`/`verify` entrypoints freely, and asks Edgar before any external or gated act.

Entrypoints: `read-account` (read); `draft-longform` (draft); `coordinate` (coordination).

## Rules

- Zero secrets, tokens or keys in this folder; secret-pattern scan before every commit.
- Zero deletions on any host until verified. One git writer per repo at a time. No force-push.

## Publishing rule

Reads and drafts only. Any post or reply goes to Edgar as a ready-made intent link; nothing is published without his explicit OK.

## Standalone repo (v1.0.0, 2026-12-03)
- Repo: [de0la0cruz/pornotheologist](https://github.com/de0la0cruz/pornotheologist) — SOUL, MODUS_OPERANDI, SOP, MEMORY,
  CONTEXT_DUMP, MASTER_TASK_LIST, `discern.py`, `runner/`, Cosmos double-ledger `pornotheologist-ledger-1`.
- Pointer files here: `standalone.manifest.json` (ledger tip mirror), `RHIZOME_BRIDGE.json` (GbotAR0 · Chaucer · AGNG2 pointers only).
- `run.exe` here is the shared GbotAR0 launcher file, byte-identical to the repo's `run.exe`.
