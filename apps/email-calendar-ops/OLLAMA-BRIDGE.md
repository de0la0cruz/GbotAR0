# OLLAMA-BRIDGE: reaching the Studio's main Ollama from other machines

Written 2026-12-04 (America/Detroit). Write-forward doc; GbotAR0 commits it.

## Endpoint
- **`http://STUDIO_TAILSCALE_IP:11435`** (Tailscale IP of the Mac Studio, `edgars-mac-studio`). Same API as Ollama.
- Forwards to the **main** Ollama service `127.0.0.1:11434` (LaunchAgent `dev.agng.studio.ollama`, 0.40.13,
  models in `~/Library/Application Support/agng2 Studio/ollama/models`). `GET /api/version` returns `0.40.13`.
- Do NOT use `STUDIO_LAN_IP:11434` or `STUDIO_TAILSCALE_IP:11434`: those land on Ollama.app (0.40.19, only qwen2.5:7b-instruct).
- Port 11434 on the main service, Ollama.app, and ports 11450/11654 were not changed.

## Models (14, as of 2026-12-04)
qwen3:30b-a3b, llama3.3:70b-32k, llama3.3:70b, gemma4:latest, llama3.2:3b, qwen2.5:7b-instruct,
qwen3-coder:30b, qwen3.5:latest, qwen2.5-coder:7b, qwen2.5:1.5b-instruct, qwen2.5:0.5b, gemma4:12b,
mistral:latest, embeddinggemma:latest.

## How to call
```
export OLLAMA_HOST=http://STUDIO_TAILSCALE_IP:11435      # for the ollama CLI
curl -s http://STUDIO_TAILSCALE_IP:11435/api/tags
curl -s http://STUDIO_TAILSCALE_IP:11435/api/generate -d '{"model":"qwen3:30b-a3b","prompt":"hi","stream":false}'
curl -s http://STUDIO_TAILSCALE_IP:11435/api/chat -d '{"model":"llama3.3:70b-32k","messages":[{"role":"user","content":"hi"}],"stream":false}'
```
OpenAI-compatible: base URL `http://STUDIO_TAILSCALE_IP:11435/v1`, any api key string.
Notes: first call to a model loads it (70B cold load ~17 s; qwen3:30b-a3b ~12 s); the Studio keeps one big model
resident at a time, so switching models reloads. Warm 70B ping ~0.13 s. qwen3 emits `<think>` text; use
`/no_think` in the prompt for terse replies. Heavy work goes here, not to the Mini (Mini disk is near its floor).

## Hosts (verified 2026-12-04 ~7:37 PM ET)
| Host | Path | Status |
|---|---|---|
| Mac Mini (ec55850d) | Tailscale MINI_TAILSCALE_IP -> Studio | WORKS: /api/tags = 14 models; qwen3:30b-a3b generate OK; 70B ping OK |
| MacBook Air (9a4a92f7) | Tailscale AIR_TAILSCALE_IP -> Studio | WORKS: same checks + warm 70B ping 0.18 s |
| Linux box (GbotAR0 cloud box) | needs tailnet join | BLOCKED until Edgar creates a Tailscale auth key (see below) |

## Security notes
- Ollama has no authentication. The bridge binds **only** to `STUDIO_TAILSCALE_IP` (Tailscale interface); it is NOT on
  0.0.0.0, not on the LAN, not on the internet. It additionally rejects any peer outside 100.64.0.0/10.
- Do not enable Tailscale Funnel or Serve for port 11435, and do not add a router port-forward.
- Any device on Edgar's tailnet can call it (including phones). Tighten with a Tailscale ACL if needed.
- A public route (Cloudflare Tunnel) must have Cloudflare Access in front before it goes live. Edgar's Cloudflare
  account currently has **no domain/zone**, so a named Tunnel + Access is not possible yet; quick tunnels have no
  Access and must not be used. Tailscale is the chosen bridge, which costs nothing extra (existing free tailnet).
- Never put tokens or Tailscale auth keys in chat, git, or docs; keep them in `~/.secrets` style locations.

## Operate
- Files (Studio): `~/Library/Application Support/agng2 Studio/ollama-bridge/bridge.py` (stdlib Python forwarder),
  LaunchAgent `~/Library/LaunchAgents/dev.agng.studio.ollama-bridge.plist` (label `dev.agng.studio.ollama-bridge`,
  RunAtLoad + KeepAlive, retries binding until Tailscale is up), log `~/Library/Logs/ollama-bridge.log`.
- Status: `launchctl print gui/$(id -u)/dev.agng.studio.ollama-bridge | head`; `lsof -nP -iTCP:11435 -sTCP:LISTEN`.
- Restart: `launchctl kickstart -k gui/$(id -u)/dev.agng.studio.ollama-bridge`.
- Disable (no deletion): `launchctl bootout gui/$(id -u)/dev.agng.studio.ollama-bridge`.
- If the Studio's Tailscale IP ever changes, edit `BIND` in bridge.py and kickstart.

## Linux box: what Edgar must do (one step)
Tailscale 1.106.4 static binaries are already downloaded on the box at `/workspace/ollama-bridge-notes/tailscale/`
(no root needed; userspace networking). Joining needs an auth key only Edgar can create:
1. Edgar opens https://login.tailscale.com/admin/settings/keys, generates an auth key (reusable not required; ephemeral is fine).
2. The key goes into `/home/box/.secrets/tailscale-authkey` on the box (chmod 600), not into chat.
3. Run `/workspace/ollama-bridge-notes/box-join-tailnet.sh`, then call through the SOCKS proxy:
   `curl --socks5-hostname localhost:1055 http://STUDIO_TAILSCALE_IP:11435/api/tags`.
(The old tailnet node `gbotar0-box` has been offline 73 days and can't be reused.)
