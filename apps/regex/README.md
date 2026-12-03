# regex — REGEX (GbotR1)

Sub-app of the GbotAR0 hub (`apps/regex/`). Created/updated 2026-12-02 (America/Detroit) under GAR-53 at Edgar's approved directive.

| Field | Value |
|---|---|
| Agent | GbotR1 (`3c31c5cf-37e4-47dc-9a5b-982f73aa9237`) |
| Role | Grok Bot REGEX: custody of CERG-R(ASe)LDLOMLAN coordinated via GbotAR0; WRITE_FORWARD pen on Mini; summons GbotAR0 as lens before every external act. |
| Git tree | Own path-scoped tree `apps/regex/` in `https://github.com/de0la0cruz/GbotAR0.git` (`main`). No standalone repo created (needs Edgar's approval). |
| Rhizomic link | AGNG2 (`https://github.com/de0la0cruz/agng-corpus-architect.git`) by manifest/external reference only: zero merged history, no vendored files, no shared working directory or `.git`. Recorded in root `EXTERNAL-REPOS.md`. |
| Hosts | Canonical Mac Studio + Linux box; mirrors Mac Mini + MacBook Air. Mini is below its 5 GB floor: never stage there. |
| Ollama | Directive: runs on the Linux box. Verified 2026-12-02: binary NOT found on the box shell; present on Studio (running), Mini, Air. See `app.manifest.json` `hostTopology.ollama`. |
| SOPs | SOP-GitArchitecture, SOP-Parallelism, SOP-Sequentialism, SOP-WorkStealing, SOP-Four-Host-Maximization, SOP-NativeMCP-BrowserFallback |

## Playable manifest

`app.manifest.json` lists entrypoints, SOPs, rhizomic links and host topology. An autonomous runner loads `README.md`, then the manifest, runs only `read`/`verify` entrypoints freely, and asks Edgar before any external or gated act.

Entrypoints: `read-profile-summary` (read); `summon-gbotar0` (coordination).

## Rules

- Zero secrets, tokens or keys in this folder; secret-pattern scan before every commit.
- Zero deletions on any host until verified. One git writer per repo at a time. No force-push.
