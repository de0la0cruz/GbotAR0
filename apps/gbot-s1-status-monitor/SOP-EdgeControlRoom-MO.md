# SOP-EdgeControlRoom-MO (GbotS1 · Status Monitor lane)

Adopted by Edgar: 2026-12-03, 9:27 PM ET. Write-forward only; zero secrets; zero deletions; AGNG2 pointer-only.

## The modus operandi (kept for our four hosts)
- Cloudflare Workers Free + SQLite Durable Objects + Agents SDK carry real-time host heartbeats and app status.
- `HostStatusAgent` named instances: `studio`, `mini`, `air`, `box`.
- `AppRegistryAgent`: one main instance plus optional group facets (`group/01-core-hubs`, `group/gbotar0-apps`, `group/chaucer-apps`, `group/02-independent-bot-apps`, `group/03-extraneous`) so each group page subscribes only to its slice.
- Public `/topology` (alias `/rhizome`): live graph hosts -> groups -> apps from the same WebSocket stream; projection only, no new storage.
- `build-registry.py` walks the real folders on Mac Studio and emits `src/registry.json`, the single source of truth on every deploy and every `/api/registry` call. AGNG2 entries carry name + pointer-only flag; never paths, content, or secrets.
- Heartbeats every 5 minutes; each host keeps `state/LAST_EDGE.json` so it resumes after sleep or network drop without double-claiming jobs. launchd plist on the Macs; equivalent systemd unit documented for the box.
- One public domain, the one actually purchased (prefer `edgaraiapps.com`); one project folder, never a second parallel tree.
- Public read-only to start; Cloudflare Access (Zero Trust) in front of `/` and `/topology` later; `/api/registry` and `/health` may stay public; writes always behind `x-edgar-key`.
- v1 UI is inline HTML + WebSocket in `src/index.ts`; the shell can move to Cloudflare Pages later without rewriting the Durable Object layer.
- Dynamic `/app/{slug}` pages generated from the registry (150-200 pages). The project lives inside `Edgar's AI Applications/` on every host.
- Deploy order: tooling -> domain -> deploy -> secret -> heartbeats -> verify.

## Dropped or adjusted for our hosts
- Mac Mini never stages builds or bulky assets while under its 5 GB free-disk floor.
- No second project tree; no restructuring or deletion of existing app folders.

## GbotS1 role
Strictly read-only observer of the control room. GbotS1 reports the control room as LIVE only when the domain is confirmed AND all four `HostStatusAgent` heartbeats are green. Never invent GREEN/LIVE.

## GbotS1 next commands (read-only)
- `220 s1.edge.health` — read `/health` and per-host heartbeat freshness.
- `221 s1.edge.topology` — read `/topology` and report missing or stale groups/apps.
- `222 s1.edge.registry.diff` — compare `src/registry.json` app count against the comprehensive rhizome `.md` list of all ~180 apps and report drift.
- `223 s1.edge.heartbeat.stale` — list hosts whose last heartbeat / `LAST_EDGE.json` is older than 10 minutes.

## Addendum 2026-12-03 9:50 PM ET — missed heartbeat = ASLEEP (Edgar, Master Team 2)
- When a host misses its 5-minute heartbeat because the Mac is asleep or off, show that host and its agents as **ASLEEP**, not "stale", not GREEN.
- An ASLEEP host is not LIVE; the LIVE gate (domain confirmed AND 4/4 heartbeats green) still requires every host awake and green.
- `s1.edge.heartbeat.stale` (command 223) reports such hosts with state `asleep`.
