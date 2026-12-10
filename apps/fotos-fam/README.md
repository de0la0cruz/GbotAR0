# fotos-fam — Fotos - Fam

Sub-app of the GbotAR0 hub (`apps/fotos-fam/`). Created/updated 2026-12-02 (America/Detroit) under GAR-53 at Edgar's approved directive.

| Field | Value |
|---|---|
| Agent | Fotos - Fam (`d19bcef1-e9c6-42f0-8f42-cf2e886c2cd5`) |
| Role | Family photo/art SOP app: Mom-SOP, Erick Paysages, Pap Lionel Chumbi. Images never repeated. Media stays OUT of git. |
| Git tree | Own path-scoped tree `apps/fotos-fam/` in `https://github.com/de0la0cruz/GbotAR0.git` (`main`). No standalone repo created (needs Edgar's approval). |
| Rhizomic link | AGNG2 (`https://github.com/de0la0cruz/agng-corpus-architect.git`) by manifest/external reference only: zero merged history, no vendored files, no shared working directory or `.git`. Recorded in root `EXTERNAL-REPOS.md`. |
| Hosts | Canonical Mac Studio + Linux box; mirrors Mac Mini + MacBook Air. Mini is below its 5 GB floor: never stage there. |
| Ollama | Directive: runs on the Linux box. Verified 2026-12-02: binary NOT found on the box shell; present on Studio (running), Mini, Air. See `app.manifest.json` `hostTopology.ollama`. |
| SOPs | SOP-GitArchitecture, SOP-Parallelism, SOP-Sequentialism, SOP-WorkStealing, SOP-Four-Host-Maximization, SOP-NativeMCP-BrowserFallback |

## Playable manifest

`app.manifest.json` lists entrypoints, SOPs, rhizomic links and host topology. An autonomous runner loads `README.md`, then the manifest, runs only `read`/`verify` entrypoints freely, and asks Edgar before any external or gated act.

Entrypoints: `status` (read); `ready` (read); `selftest` (verify); `play` (act-gated).

## Rules

- Zero secrets, tokens or keys in this folder; secret-pattern scan before every commit.
- Zero deletions on any host until verified. One git writer per repo at a time. No force-push.

## Media

No media is committed. App tree lives at the `appPaths` in the manifest; size audit in `MEDIA-AUDIT-2026-12-02.md`. Move/zip to Google Drive is gated behind GAR-37 (Gallery upload) and quota verification.
No media is committed. App tree lives at the `appPaths` in the manifest; size audit in `MEDIA-AUDIT-2026-12-02.md`. Move/zip to Google Drive is gated behind GAR-37 (Gallery upload) and quota verification.

## Tailscale network rule (standing, 2026-12-09)
All cross-host work (Mac Studio, MacBook Air, Mac Mini, Linux box) uses the existing Tailscale identity already signed in on the Mac Studio (DELACRUZ tailnet). Never create new Tailscale accounts, auth keys or logins. Shells on the Studio inherit the existing tailscale0/utun interface; invoke the Studio's tailscale CLI (/Applications/Tailscale.app/Contents/MacOS/Tailscale) for status and peer addressing. If Tailscale is down or signed out, report it to Edgar instead of re-authenticating.
