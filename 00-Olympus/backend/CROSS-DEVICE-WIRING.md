# Cross-device real-time action-update wiring (GAR-78) — status as of 2026-12-03 ~08:40 ET

Write-forward only. Hub = Studio `:8790/api/event` (GAR-63). Everything below ends in the same append-only ledgers:
`GbotAR0/00-Olympus/state/events.ndjson` (hub, gitignored) -> `mirror-bridge.js` -> `~/Desktop/Chaucer/REALTIME/olympus-events.ndjson`
and `iCloud Drive/Chaucer/REALTIME/olympus-events.ndjson` (iCloud then carries it to Mini / Air / iPhones, eventually).

## Truth table
| Device | Path | Class | Verified |
|---|---|---|---|
| Mac Studio | local POST `127.0.0.1:8790/api/event` -> hub -> mirror-bridge (PID 50790) -> Chaucer + iCloud | LIVE, instant (~0.04 s) | yes, 3/3 targets |
| MacBook Air | `~/.olympus/emit-event.sh` -> `http://STUDIO_TAILSCALE_IP:8790` over Tailscale | LIVE, instant | yes (hub accepted, mirrored) |
| MacBook Air (read side) | iCloud `olympus-events.ndjson` | iCloud, eventual (~4 s measured) | yes |
| Mac Mini (read side) | iCloud `olympus-events.ndjson` | iCloud, eventual — measured ~181 s (Mini under load 5.5; iCloud I/O intermittently hangs) | yes |
| Mac Mini (write side) | `~/.olympus/emit-event.sh` -> `http://STUDIO_TAILSCALE_IP:8790` (Tailscale came up 08:41 ET; was "stopped" earlier) -> else iCloud `inbox-mini/` -> Studio inbox-watcher | LIVE when Tailscale is up (verified, hub accepted + mirrored); iCloud fallback eventual (not exercised) | yes (live path) |
| Box (Linux) | `emit-event.sh` — box is NOT on the tailnet (`gbotar0-box` offline 72 d) and cannot reach Studio | LOCAL-ONLY (spools to `/workspace/.olympus-spool`, flushes when hub reachable) | spool verified, hub unreachable |
| Muse `MUSE_TAILSCALE_IP` | tailnet node present, but no pong and nothing listening on :8790 | NOT live-linked | staged recipe only |
| iPhone 12 / 16 | Apple Shortcuts -> HTTP POST to hub (if on tailnet) or JSON file into iCloud `inbox-iphone/` | Shortcut path: instant if Tailscale on; iCloud path: eventual | iCloud inbox simulated; real Shortcut not run |

## Components on Studio
- `server.js` hub (PID 25514, `nohup`, bind 0.0.0.0:8790) and `mirror-bridge.js` (PID 50790, `nohup`): running, NOT yet LaunchAgents.
  `launchagents/com.edgar.gbotar0.{hub,mirrorbridge,inboxwatcher,autocommit5m}.plist` are staged. **macOS TCC blocks launchd-spawned
  processes from `~/Desktop`, `~/Documents` and iCloud Drive** (verified: `ls` denied from a launchd job; exit 126 for the autocommit agent).
  One-time user action: System Settings > Privacy & Security > Full Disk Access > add `/bin/bash` and `/opt/homebrew/bin/node`
  (Cmd-Shift-G to type the path). After that, `launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/<plist>` each hub/bridge/watcher
  plist (stop the nohup PIDs first so ports/targets don't collide).
- `inbox-watcher.js` (nohup): polls iCloud `Chaucer/REALTIME/inbox-*/` every 2 s, POSTs each new file to the hub, never moves/deletes
  files, local sha256 ledger `00-Olympus/state/inbox-watcher-ledger.ndjson`.
- `run-autocommit-loop.sh` (nohup): runs `auto-commit-push-5m.sh` every 300 s from a TCC-privileged process until FDA is granted.
  Each tick leaves out any file whose new lines match the secret patterns or, since 2026-12-06, add an email address
  (noreply, `git@` remotes and example/test/local domains are allowed) or a US-style phone number; it logs the file
  name and reason (`pii-email`, `pii-phone`) to `auto-commit-5m.log`, never the value.
  Since 2026-12-06 a tick that finds the shared lock held (the Chaucer/Capp0 runs of `com.edgar.autocommit.all` use the
  same script and lock) waits up to 240 s (`LOCK_WAIT_SECS`) instead of skipping. The main allowlist pushes only files
  this host changed since its last sync (merge-base of HEAD and origin/main) and never a file main changed after that,
  so a host whose working tree lags main can no longer revert newer main content (logged as `stale-host guard`).
  `auto-commit-push-5m-v2.sh` is the same code at a second path (the Studio's launchers run it). A host whose working
  tree cannot fast-forward runs stale code: check `git-mesh:parity/<host>.json` for `behind-ff-blocked-by-local-edits`.

## Emitter usage (any host with bash+curl+perl)
```
OLYMPUS_DEVICE=air OLYMPUS_HUB=http://STUDIO_TAILSCALE_IP:8790 ~/.olympus/emit-event.sh <type> "<text>" [device]
```
Order of attempts: flush spool -> POST hub -> iCloud `inbox-<device>/` file -> local spool.

## Apple Shortcuts recipe (iPhone 16 / iPhone 12)
Option A (instant, needs Tailscale VPN on): Shortcut "Olympus Event": `Ask for Input` (or pass Shortcut Input) ->
`Dictionary` {type: "iphone-action", device: "iphone16" (or "iphone12"), source: "Shortcuts", text: <input>} ->
`Get Contents of URL` `http://STUDIO_TAILSCALE_IP:8790/api/event`, Method POST, Request Body JSON = the dictionary.
Option B (works without Tailscale, eventual): `Text` = the same JSON -> `Save File` to iCloud Drive/Chaucer/REALTIME/inbox-iphone/
(name `Current Date` + `.json`, "Ask Where to Save" off). Studio's inbox-watcher ingests it within seconds of the file syncing.
Add either Shortcut to the Share Sheet / Action Button / Back Tap for one-tap logging.

## Muse
When Muse is back and Tailscale is up: either run `emit-event.sh` there (`OLYMPUS_DEVICE=muse`) or POST JSON to
`http://STUDIO_TAILSCALE_IP:8790/api/event`; fallback: drop a JSON file into iCloud `Chaucer/REALTIME/inbox-muse/`.

## Box
To make the box live-linked: install Tailscale on the box (`tailscale up`) and set `OLYMPUS_HUB=http://STUDIO_TAILSCALE_IP:8790`;
until then `emit-event.sh` only spools locally.
