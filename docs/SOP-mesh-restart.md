# SOP — Model-mesh restart (boot) procedure

**ID:** SOP-mesh-restart · **Owner:** Edgar de la Cruz · **Maintainer:** GbotAR0 · Relay · **Effective:** 2026-12-16 (America/Detroit)
**Companion SOP:** docs/SOP-model-mesh-bridge.md (bridge bring-up, `bin/bridge-up`)

## 1. Purpose
After any reboot of any mesh host (Mac Studio, Mac Mini, MacBook Air, Relay's box), the model mesh must come back with **no manual steps**: Ollama serving, key models resident, an Ollama log-follower terminal on each desktop, the Studio steering dashboard and coordination loop running, and the MCP bridge + Tailscale mesh reachable.

## 2. Scope
| Host | Tailnet name | Ollama service (owner) | Key model(s) pinned | Ollama log |
|---|---|---|---|---|
| Studio | edgars-mac-studio.tail9ff217.ts.net (100.82.160.85) | launchd `dev.agng.studio.ollama` (agng2 bundled ollama 0.40.13, 127.0.0.1:11434) | llama3.3:70b (coordinator) | ~/Library/Application Support/agng2 Studio/ollama/logs/stderr.log + stdout.log |
| Mini | edgars-mac-mini.tail9ff217.ts.net (100.127.206.115) | launchd `sh.brew.ollama` (Homebrew 0.33.0, 127.0.0.1:11434; tailnet TCP 11434 via existing tailscale serve) | gemma4:12b | /opt/homebrew/var/log/ollama.log |
| Air | agng-aen-rpc.tail9ff217.ts.net (100.85.12.105) | Ollama.app login item `com.ollama.ollama` (0.40.22, *:11434 via `com.gbotar0.ollama-host-env` → OLLAMA_HOST=0.0.0.0:11434) | bonsai-2:9b (needs think:false) | ~/.ollama/logs/server.log |
| Box | (Relay's computer; not a tailnet Ollama endpoint) | ~/.local/ollama/bin/ollama (0.40.19, 127.0.0.1:11434) via ~/.bashrc hooks | qwen2.5-3b-hf:latest | ~/.local/share/ollama/ollama-serve.log |

Out of scope: model installs/removals (llama2:7b-chat-q4_K_M is never installed anywhere), Tailscale identity changes, tailscale serve/funnel edits, `mcp_ctl start`.

## 3. Hard rules
- Never run `tailscale up/login/serve/funnel`, never create keys/accounts; if Tailscale is logged out, **report to Edgar**.
- Never restart or kill Ollama, Codex, river/tmux or other Terminal windows to "fix" boot; the agents below only *ask* Ollama to load models.
- Back up any edited file as `*.bak-20261216` (or dated equivalent). Delete nothing.
- No recursive find/du/grep/rsync over iCloud Drive or "Desktop - Edgar’s …" folders.

## 4. Boot order per host
**Mac Studio** (login as edgardelacruz)
1. Tailscale app (login item) reconnects with the DELACRUZ identity.
2. `dev.agng.studio.ollama` (RunAtLoad, KeepAlive SuccessfulExit=false) binds 127.0.0.1:11434.
   ⚠ Ollama.app's login item `com.ollama.ollama` also starts and tries 0.0.0.0:11434; today it loses ("address already in use" in ~/.ollama/logs/server.log). If it ever wins, the 70B is not in its model dir → checker shows RED "port 11434 owner". Decision pending with Edgar (disable Ollama.app login item on the Studio).
3. `com.gbotar0.ollama-warm` (RunAtLoad + every 600 s) waits ≤600 s for /api/version, then pins llama3.3:70b (keep_alive -1).
4. `com.gbotar0.ollama-logterm` (RunAtLoad, Aqua) waits 25 s, opens Terminal on the agng2 stderr/stdout logs unless a follower already runs.
5. `com.gbotar0.llm-coord` (RunAtLoad, KeepAlive) — coordination loop, 70B coordinator, workers Mini gemma4 / Mini coder / Air bonsai / box qwen; heartbeat ~/relay-work/llm-coord/state/status.json every ~300 s.
6. `com.gbotar0.llm-dashboard` (port 8790) — **owned by the dashboard worker; plist not yet present on 2026-12-16 08:31**. Must have RunAtLoad + KeepAlive.

**Mac Mini**
1. Tailscale (login item) → existing serve config persists (`/` → 127.0.0.1:8787 bridge, TCP 11434, :8443 → 8790, :10000 → 8795).
2. `sh.brew.ollama` (RunAtLoad, KeepAlive) on 127.0.0.1:11434.
3. `com.gbotar0.wf-mcp` (RunAtLoad, KeepAlive) — MCP bridge on 127.0.0.1:8787, public https://edgars-mac-mini.tail9ff217.ts.net/bridge/mcp.
4. `com.gbotar0.ollama-warm` pins gemma4:12b. qwen2.5-coder:7b is **not** pinned: the Mini's scheduler evicts it for memory (7.6 GiB predicted vs 4–6 GiB available); it loads on demand.
5. `com.gbotar0.ollama-logterm` opens Terminal on /opt/homebrew/var/log/ollama.log.

**MacBook Air**
1. Tailscale (login item).
2. `com.gbotar0.ollama-host-env` (RunAtLoad) → `launchctl setenv OLLAMA_HOST 0.0.0.0:11434`.
3. Ollama.app (`com.ollama.ollama`, runatload) serves *:11434. ⚠ Race: if Ollama.app starts before step 2 it binds 127.0.0.1 only; checker row "ollama bind" goes RED → quit/reopen Ollama.app (Edgar's OK).
4. `com.gbotar0.ollama-warm` pins bonsai-2:9b (think:false). 5. `com.gbotar0.ollama-logterm` opens Terminal on ~/.ollama/logs/server.log.

**Box (Relay's computer)** — no systemd/cron (PID 1 = tini) and no xfce4-session, so XDG autostart is **not** honored.
1. Box restarts; the box platform starts Xvfb :1/:2, xfwm4, panels, x11vnc.
2. First bash shell sources ~/.bashrc: hook `ollama-autostart` (line ~5) starts Ollama; hook `box-boot-ensure` (line ~11, before the non-interactive return) starts `~/.local/ollama/bin/box-boot-ensure.sh daemon` (flock single-instance).
3. Daemon opens xfce4-terminal "ollama log" on display :2 (fallback :1, retries ~10 min), then every 600 s: ensure Ollama, re-pin qwen2.5-3b-hf:latest.
   Limitation: nothing runs until the first shell opens on the box (any agent command does this).

## 5. Agents added by this SOP
| Host | Label | Installed path | Program | Does |
|---|---|---|---|---|
| Studio, Mini, Air | com.gbotar0.ollama-warm | ~/Library/LaunchAgents/com.gbotar0.ollama-warm.plist (repo: boot/launchd/com.gbotar0.ollama-warm.<host>.plist) | ~/relay-work/boot/bin/ollama-warm | RunAtLoad + StartInterval 600; waits for Ollama, pins host models with keep_alive -1, think:false, empty prompt; skips already-pinned; log ~/relay-work/boot/logs/ollama-warm.log |
| Studio, Mini, Air | com.gbotar0.ollama-logterm | ~/Library/LaunchAgents/com.gbotar0.ollama-logterm.plist | ~/relay-work/boot/bin/ollama-logterm | RunAtLoad (Aqua); sleeps 25 s; if no `tail -n 20 -F <log>` running, writes ~/relay-work/boot/ollama-log.command and `open -a Terminal` it (no Automation permission needed); log ~/relay-work/boot/logs/ollama-logterm.log |
| Box | box-boot-ensure (bashrc hook) | ~/.bashrc block ">>> box-boot-ensure", ~/.local/ollama/bin/box-boot-ensure.sh, ~/.local/ollama/bin/ollama-warm | — | see §4 Box; log ~/.local/share/ollama/box-boot-ensure.log and ollama-warm.log |
| all | mesh-boot-check | repo bin/mesh-boot-check; installed ~/relay-work/boot/bin/ (Macs), ~/.local/ollama/bin/ (box) | — | read-only GREEN/RED table |

Pre-existing agents this SOP depends on (not modified): dev.agng.studio.ollama, com.gbotar0.llm-coord, com.gbotar0.llm-dashboard (pending), sh.brew.ollama, com.gbotar0.wf-mcp, com.ollama.ollama, com.gbotar0.ollama-host-env.

## 6. Expected state after boot (≈3 min after login; 70B load can take longer)
- Every host: Ollama /api/version answers; key models in /api/ps with expires_at in year 2319 (keep_alive -1).
- A Terminal window titled "ollama log" following the host's log.
- Studio: :8790 HTTP 200; status.json younger than 15 min. Mini: /bridge/health `"ok":true` with 6 tools.
- `tailscale status` lists studio, mini, air active.

## 7. Verification
Run on each host (Mac: `~/relay-work/boot/bin/mesh-boot-check`; box: `~/.local/ollama/bin/mesh-boot-check`; or from a checkout: `bin/mesh-boot-check`). Exit code = RED count. Remote Ollama rows are checked over the tailnet with `Host: localhost`; terminal/agent/heartbeat rows are local-only. On the Mini it also runs `bin/bridge-up --check --no-models` (read-only).
Checklist: [ ] Ollama up ×4 [ ] key models pinned ×4 [ ] log terminal ×4 [ ] Studio port owner = agng2 0.40.13 [ ] dashboard 200 [ ] coord heartbeat < 15 min [ ] bridge health ok [ ] tailscale peers active [ ] Air bound on *:11434.

## 8. Troubleshooting
| Symptom | Check | Fix (no restarts of things we don't own without Edgar) |
|---|---|---|
| Model RED not-loaded | ~/relay-work/boot/logs/ollama-warm.log | `launchctl kickstart gui/$(id -u)/com.gbotar0.ollama-warm`. FAIL HTTP404 = model missing in that server's dir (Studio: Ollama.app owns port). |
| Coordinator keeps getting evicted (Studio) | /api/ps | Studio runs OLLAMA_MAX_LOADED_MODELS=1 and has 96 GB; 70B @131k ctx = 82 GB. Any other model (papa-sancho, 70b-32k) evicts it; the warm agent re-pins within 10 min. |
| No log window | ollama-logterm.log | `launchctl kickstart gui/$(id -u)/com.gbotar0.ollama-logterm` (25 s delay). On box: `~/.local/ollama/bin/box-boot-ensure.sh once`. Window may be behind other apps / other Space. |
| Bridge RED | `bin/bridge-up --check` on Mini | `bin/bridge-up` (repairs only com.gbotar0.wf-mcp). |
| Tailscale empty | `tailscale status` | **Report to Edgar.** Never re-auth. |
| Air not reachable | checker "ollama bind" | OLLAMA_HOST race; ask Edgar to quit/reopen Ollama.app. |

## 9. Rollback (per added agent; nothing is deleted — files are moved aside)
- Mac warm agent: `launchctl bootout gui/$(id -u)/com.gbotar0.ollama-warm && mv ~/Library/LaunchAgents/com.gbotar0.ollama-warm.plist ~/Library/LaunchAgents/com.gbotar0.ollama-warm.plist.disabled-YYYYMMDD`. Pinned models stay until Ollama restarts or another model evicts them.
- Mac logterm agent: same with `com.gbotar0.ollama-logterm`; close the Terminal window by hand if wanted.
- Mini warm plist previous version: ~/Library/LaunchAgents/com.gbotar0.ollama-warm.plist.bak-20261216 (listed gemma4 + coder).
- Box: restore ~/.bashrc from ~/.bashrc.bak-20261216-boot (state before the hook), then `pkill -f "box-boot-ensure.sh daemon"` (our own process only).

## 10. Change log
- 2026-12-16 08:24–08:40 ET — created on Edgar's live-call order while the Studio rebooted (~08:26). Studio baseline after reboot: agng2 Ollama owned 11434 (Ollama.app lost the bind race), /api/ps empty, :8790 down (no dashboard agent), llm-coord running, no log terminal, Tailscale up. After install: 70B pinned via warm agent (08:30:14), log window opened (08:30:16).
