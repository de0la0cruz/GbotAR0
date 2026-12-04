# Studio reboot readiness (proposal only)

Surveyed read-only on Mac Studio `46e57831-ef46-426d-857d-81572bbb9e31` at 2026-12-04 1:45–1:46 PM America/Detroit (ET). Nothing was installed, loaded, unloaded, enabled, or disabled. This file is a proposal. Nothing here is GREEN or LIVE.

User LaunchAgents directory: `~/Library/LaunchAgents`. Login items (System Events): **Vibe** only. Official Ollama (`com.ollama.ollama`) is an SMAppService login job (submitted by `smd`, enabled), not a file in that folder.

## How to read the table

- **Loaded now** means `launchctl print gui/$(id -u)/<label>` found the job in this session.
- **RunAtLoad** is the key in the plist (or the launchd property for SMAppService jobs).
- **Survive a reboot?** For a plist that sits in `~/Library/LaunchAgents` and is not in the disabled map, launchd will load it at the next user login even if it is not loaded in this session. A StartInterval job with `RunAtLoad=false` is loaded at login but may wait until the first interval. A job in the disabled map will not start. A process running only in a Terminal session will not come back.

## Jobs that should restart (and what actually exists)

| Label | Role | Plist / source | Loaded now | RunAtLoad | Last exit (this session) | Survive a reboot? |
|---|---|---|---|---|---|---|
| `com.edgar.gbotar0.autocommit5m` | GbotAR0 5-minute auto-commit | `~/Library/LaunchAgents/com.edgar.gbotar0.autocommit5m.plist` → `~/Desktop/GbotAR0/00-Olympus/backend/auto-commit-push-5m.sh` (StartInterval 300) | yes (loaded, not running between ticks) | yes | 0 (351 runs) | yes, at login, then every 5 minutes |
| `com.edgar.icloud.sync` | iCloud-sync loop | `~/Library/LaunchAgents/com.edgar.icloud.sync.plist` → `/usr/bin/python3 ~/Desktop/GbotAR0/apps/icloud-sync-app/sync_icloud.py --apply` (StartInterval 300) | yes (loaded, not running between ticks) | yes | **2** (253 runs) | yes, the job is reloaded — but it is currently failing (see below) |
| `dev.agng.studio.ollama` | AGNG2 Studio Ollama serve (`OLLAMA_HOST=127.0.0.1:11434`) | `~/Library/LaunchAgents/dev.agng.studio.ollama.plist` (KeepAlive) | yes, running, pid 2604 | yes | never exited | yes |
| `com.ollama.ollama` | Official Ollama app | SMAppService, not a user plist; enabled in the disabled-map | yes, running, pid 3745 | yes (launchd property) | never exited | yes, as a login/SMAppService job |
| `com.edgar.aiapps.heartbeat` | Website heartbeat (`~/.edgar-ai-apps/heartbeat.sh --once`, every 60 s) | `~/Library/LaunchAgents/com.edgar.aiapps.heartbeat.plist` | yes (loaded, not running between ticks) | yes | 0 (955 runs) | yes |
| `com.edgar.agng2.app-heartbeat` | AGNG2 app heartbeat (`~/.edgar-ai-apps/agng2-app-heartbeat.sh`, every 300 s) | `~/Library/LaunchAgents/com.edgar.agng2.app-heartbeat.plist` | yes (loaded, not running between ticks) | **no** | 0 (78 runs) | loaded at login; first run may wait up to 5 minutes |
| `rhizome/beat.py` | Rhizome agent/sub-agent beats | **no plist** | not loaded (no job) | n/a | n/a | **no** — nothing will start it |
| Claude backend / Claude bridge | `apps/claude-backend-bridge` snapshot is invoked from the auto-commit script, not its own job. `com.edgar.gbotar0.mirrorbridge` exists in the repo only. A `claude` CLI process was running in Terminal (`~/.local/bin/claude`, started 8:31 AM ET in session `s000`). Anthropic `ShipIt` is an updater, not the bridge. | **no LaunchAgent for the bridge or the CLI** | bridge job not loaded; CLI is a terminal session only | n/a | n/a | **auto-commit snapshot would return with that job; the CLI session and an uninstalled mirror-bridge plist would not** |

At survey time two listeners were on port 11434: pid 2604 (`dev.agng.studio.ollama`, `127.0.0.1:11434`) and pid 13322 (IPv6 `*:11434`, under the official Ollama job). That overlap is recorded, not changed.

## Other user jobs found in `~/Library/LaunchAgents`

| Label | Role | Loaded now | RunAtLoad | Last exit | Survive a reboot? |
|---|---|---|---|---|---|
| `com.edgar.autocommit.all` | Scheduled autocommit for Chaucer and one other local tree (StartInterval 120) | yes | yes | 0 (27 runs) | yes |
| `com.edgar.botrepos.autocommit5m` | `~/Desktop/bot-repos` 5-minute autocommit | yes | yes | 0 (347 runs) | yes |
| `com.edgar.mastertasklist.autocommit5m` | Desktop master-task-list 5-minute autocommit | yes | yes | 0 (347 runs) | yes |
| `com.edgar.gitmesh.sync` | git-mesh `--once`, every 60 s | yes | yes | 0 (1004 runs) | yes |
| `com.edgar.fotosfam.daemon` | Fotos daemon (`KeepAlive`, interval 60, 5 GB floor) | **no** (plist present, disabled-map says enabled, `launchctl print` = not in domain) | yes | n/a this session | **probably yes at next login**, because the plist is in LaunchAgents and is not disabled — but it is not running now |
| `com.edgar.gbotar0.discerner` | Discerner (`KeepAlive`) | **no** (plist present, not in the disabled map, not in domain) | yes | n/a this session | **probably yes at next login**, same reason; not running now |
| `com.edgar.sapp0.french-podcasts` | Sapp0 podcast supervisor | loaded but **disabled** | yes | 0 (6 runs) | **no**, stays disabled across reboot until re-enabled |

Google Updater / Keystone plists in the same folder are third-party and are not part of this proposal.

## Repo plists that are not installed on the Studio

These exist under GbotAR0 and were **not** in `~/Library/LaunchAgents` at survey time, so they will not start after a reboot until someone copies and loads them (not done here):

- `00-Olympus/backend/launchagents/com.edgar.gbotar0.hub.plist` — Olympus hub (`backend/server.js` on port 8790), `RunAtLoad` + `KeepAlive`.
- `00-Olympus/backend/launchagents/com.edgar.gbotar0.inboxwatcher.plist` — inbox watcher, `RunAtLoad`.
- `00-Olympus/backend/launchagents/com.edgar.gbotar0.mirrorbridge.plist` — `mirror-bridge.js` (Chaucer REALTIME ↔ iCloud). A `node mirror-bridge.js` process was already running since Thursday 8:00 AM ET, started outside launchd; that process will not come back on its own after a reboot.
- `00-Olympus/backend/launchagents/com.edgar.gbotar0.autocommit5m.plist` — template; the live job is the one already in `~/Library/LaunchAgents`.
- `config/launchd/com.gbotar0.*.plist` (write-forward, lean-poll, aen-attest, wf-mcp, wf-drain, mirror-export, throughput-chase) — not installed in the user LaunchAgents folder.

## Problem already visible: iCloud-sync loop

`com.edgar.icloud.sync` is loaded and would be loaded again after a reboot, but every recent tick exits 2. The err log repeats:

`/Library/Developer/CommandLineTools/usr/bin/python3: can't open file '/Users/edgardelacruz/Desktop/GbotAR0/apps/icloud-sync-app/sync_icloud.py': [Errno 1] Operation not permitted`

That is a TCC / Full Disk Access (or similar) refusal of the Command Line Tools Python, not a missing plist. Proposal only: grant the launchd-launched Python Full Disk Access, or point `ProgramArguments` at a copy of the runner that the job is already allowed to read. Do not install that change from this survey.

## Proposed missing plists (do not install)

### 1. Rhizome beat (does not exist)

Suggested label: `com.edgar.rhizome.beat`. Suggested keys: `RunAtLoad=true`, `StartInterval=60`, `ProgramArguments` = `/usr/bin/python3`, `/Users/edgardelacruz/Desktop/GbotAR0/rhizome/beat.py` (plus the agent/host arguments Edgar wants), logs under `~/.rhizome/`. Leave unloaded until Edgar approves a host, agent id, and interval.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>com.edgar.rhizome.beat</string>
  <key>ProgramArguments</key>
  <array>
    <string>/usr/bin/python3</string>
    <string>/Users/edgardelacruz/Desktop/GbotAR0/rhizome/beat.py</string>
    <string>agent</string>
    <string>gbotar0</string>
    <string>--host</string>
    <string>studio</string>
    <string>--task</string>
    <string>studio-heartbeat</string>
  </array>
  <key>RunAtLoad</key><true/>
  <key>StartInterval</key><integer>60</integer>
  <key>StandardOutPath</key><string>/Users/edgardelacruz/.rhizome/beat.launchd.out</string>
  <key>StandardErrorPath</key><string>/Users/edgardelacruz/.rhizome/beat.launchd.err</string>
  <key>WorkingDirectory</key><string>/Users/edgardelacruz/Desktop/GbotAR0</string>
</dict>
</plist>
```

### 2. Claude backend bridge (no dedicated job)

The scheduled snapshot already rides inside `com.edgar.gbotar0.autocommit5m`. If a standing bridge process is also required, install (later, with Edgar's yes) the existing repo template `00-Olympus/backend/launchagents/com.edgar.gbotar0.mirrorbridge.plist` and, if the hub must be up for it, `com.edgar.gbotar0.hub.plist`. Do not treat the current Terminal `claude` session as a reboot-safe service.

### 3. Jobs that exist but are not loaded now

With Edgar's yes, `launchctl bootstrap` (or a logout/login) for `com.edgar.fotosfam.daemon` and `com.edgar.gbotar0.discerner`. Optionally set `RunAtLoad=true` on `com.edgar.agng2.app-heartbeat` so it fires immediately at login. None of that was done in this survey.

## Login items

System Events reported one login item: **Vibe**. Official Ollama is enabled via SMAppService (`com.ollama.ollama`). No other Edgar / GbotAR0 / heartbeat / bridge login items were listed.
