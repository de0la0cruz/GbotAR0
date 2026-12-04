# SOP — Edgar's AI Applications website (edgardaiappswebsite) modus operandi v2

Adopted by Edgar 2026-12-03 (t3882u). Write-forward only; zero deletions. Canonical app: `~/Desktop/Edgar's AI Applications/edgardaiappswebsite/`
(repo `de0la0cruz/edgardaiappswebsite`, linked from GbotAR0 via `apps/edgardaiappswebsite-link.json` + `RHIZOME-BRIDGE.json`). Full schematic: that repo's `SITE-SCHEMATIC.md`.

1. **Stack:** Cloudflare Workers Free + Agents SDK, SQLite Durable Objects. UI stays inline in the Worker for v1 (Pages shell later only if it gets heavy).
2. **Rhizomic DO topology:** HostStatusAgent `studio|mini|air|box`. AppRegistryAgent `main` + group facets `group-01-core-hubs`, `group-gbotar0-apps`, `group-chaucer-apps`, `group-02-independent-bot-apps`, `group-03-extraneous-desktop-and-icloud-apps`. JobQueueAgent `jobs` (one pen per job, 409 on another host's pen).
3. **Views are projections:** `/`, `/topology` (alias `/rhizome`), `/group/{facet}`, `/app/{slug}`. No new storage for views.
4. **Registry is authoritative:** `scripts/build-registry.py` → `src/registry.json` on every deploy. `/api/registry` serves it verbatim. Live status is an overlay for known slugs only. AGNG2 = name + pointer-only flag; no paths, contents, PII or secrets.
5. **Heartbeat + resume:** `~/.edgar-ai-apps/heartbeat.sh` (outside ~/Desktop) every 60 s via launchd (Macs) or systemd user timer (box), with a nohup fallback. Each success stamps `heartbeat.lastSuccess` (+ `heldJobs` after a >5 min gap) into `state/LAST_EDGE.json`. On resume, continue held pens and never claim another host's pen.
6. **Naming:** one domain, `edgaraiapps.com`; one folder, `edgardaiappswebsite/`; no parallel tree, no rename.
7. **Access:** after the domain, put Cloudflare Access (Zero Trust Free) on `/` and `/topology`. `/api/registry`, `/health` and `/agents/*` stay public. Writes always need `x-edgar-key` (secret never in git or chat).
8. **Deploy target:** iCloud Cloudflare account `08b8873b6ed5b7cd18453ed2d2abb796` (edgar.delacruz9@icloud.com). Use `wrangler login` as that user or an API token from that account, and only after the account is verified and Edgar says go. Agents never buy the domain.
9. **Tests before deploy:** `npm test` (28 local checks via wrangler dev). Tooling per project on all 4 hosts (Node, Wrangler 4.171.0, agents 0.34.1); Mini keeps its 5 GB floor.

Canonical Applications folder (every host, plus iCloud) and the shared 53-app measuring rule: `docs/sops/SOP-CANONICAL-APP-LOCATIONS.md`. The website tree stays at `edgardaiappswebsite/` inside that folder. The name **Edgar's AI Apps** is pending Edgar's word; any merge is a copy-in with zero deletions.
