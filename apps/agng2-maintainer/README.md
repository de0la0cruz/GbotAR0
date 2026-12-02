# agng2-maintainer — AGNG2 Maintainer

Sub-app of the GbotAR0 hub (`apps/agng2-maintainer/`). Created/updated 2026-12-02 (America/Detroit) under GAR-53 at Edgar's approved directive.

| Field | Value |
|---|---|
| Agent | AGNG2 Maintainer (`1d92dae8-6f69-4f39-b45c-54503c008e78`) |
| Role | Maintains the AGNG2 repo for Edgar (canonical: Mac Studio). This sub-app is a GbotAR0-side pointer ONLY: no AGNG2 history, files, or secrets live here. |
| Git tree | Own path-scoped tree `apps/agng2-maintainer/` in `https://github.com/de0la0cruz/GbotAR0.git` (`main`). No standalone repo created (needs Edgar's approval). |
| Rhizomic link | AGNG2 (`https://github.com/de0la0cruz/agng-corpus-architect.git`) by manifest/external reference only: zero merged history, no vendored files, no shared working directory or `.git`. Recorded in root `EXTERNAL-REPOS.md`. |
| Hosts | Canonical Mac Studio + Linux box; mirrors Mac Mini + MacBook Air. Mini is below its 5 GB floor: never stage there. |
| Ollama | Directive: runs on the Linux box. Verified 2026-12-02: binary NOT found on the box shell; present on Studio (running), Mini, Air. See `app.manifest.json` `hostTopology.ollama`. |
| SOPs | SOP-GitArchitecture, SOP-Parallelism, SOP-Sequentialism, SOP-WorkStealing, SOP-Four-Host-Maximization, SOP-NativeMCP-BrowserFallback |

## Playable manifest

`app.manifest.json` lists entrypoints, SOPs, rhizomic links and host topology. An autonomous runner loads `README.md`, then the manifest, runs only `read`/`verify` entrypoints freely, and asks Edgar before any external or gated act.

Entrypoints: `read-instruction-card` (read); `read-realtime-sop` (read); `chain-verify` (verify).

## Rules

- Zero secrets, tokens or keys in this folder; secret-pattern scan before every commit.
- Zero deletions on any host until verified. One git writer per repo at a time. No force-push.

## Separation from AGNG2

This folder is a pointer only. The AGNG2 Maintainer works inside the AGNG2 tree (canonical: Mac Studio); none of that history or content is copied here.
