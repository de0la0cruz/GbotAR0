# SOP-model-mesh-bridge (Effective 2026-12-16)

**Authority.** Edgar de la Cruz, 2026-12-16 7:36 AM ET (t4401u): "Memorize all of this through SOP and modus operandi and updating the application in the Git tree. Can you canonize the bridge so that we can bring it up easily and we don't have to rebuild it at every time? ... And models call to the bridge. Yes, add model calls to the bridge."
Operating mode: write-forward only, zero deletions. Tailscale: DELACRUZ identity only; never create accounts/keys, never re-authenticate.

## 1. Architecture

    Box (Relay VM)                         Mac Mini (bridge host)                  Mac Studio / Mac Mini / MacBook Air
    Qwen 2.5 3B (qwen2.5-3b-hf)  --MCP-->  com.gbotar0.wf-mcp (launchd)   --HTTP-->  Ollama :11434 on each host
    calls the bridge                       127.0.0.1:8787                            over Tailscale (DELACRUZ identity)
                                           tailscale serve:
                                           https://edgars-mac-mini.tail9ff217.ts.net/mcp         -> Relay tools (narrow, 20 tools)
                                           https://edgars-mac-mini.tail9ff217.ts.net/bridge/mcp  -> bridge tools incl. model calls

- The box has no tailnet IP of its own (Grok Bot Tailscale plugin), so the bridge cannot call the box. The box calls the bridge.
- The model tools live on the **bridge** endpoint (/bridge/mcp, lib/bridge/mcp_http.py), not on the Relay endpoint (/mcp, lib/wf/mcp_http.py). bridge_status flags RELAY_WIDENED if ping/bridge tools appear on /mcp; the Relay connector stays narrow.
- Auth: Bearer token in state/wf/mcp.bearer (mode 600). Never print, paste, or commit it.

## 2. Model tools (bridge endpoint)

| Tool | Arguments | What it does |
|---|---|---|
| models_list | host optional (mini, studio, air; aliases mac-mini, mac-studio, macbook-air) | Per host: ONLINE / OFFLINE / DISABLED, Ollama version, models (size, params, quant), largest_model, default_model. Unreachable hosts report OFFLINE; the call never fails because one host is down. |
| model_generate | host, prompt, model optional, max_tokens optional, timeout_s optional, system optional | Generates text on that host's Ollama. model empty = the host's default (preferred_model if installed, else largest generation model by size). max_tokens default 256, cap 2048. timeout_s default 300 (cold 70B), cap 600. Returns text, model, latency_s, load_s, eval_tokens. |

Errors come back as {"ok": false, "code": ..., "fix": ...}: UNKNOWN_HOST, HOST_DISABLED, HOST_OFFLINE, OLLAMA_FORBIDDEN, MODEL_NOT_FOUND, BAD_PROMPT, BAD_MODEL, TIMEOUT, OLLAMA_ERROR, NO_MODELS, REGISTRY_MISSING.

Existing bridge tools are unchanged: ping_cursor, ping_from_cursor, ping_grok, bridge_status, read_cursor_ping, read_from_cursor.

### Host registry: config/model-mesh.hosts.json

One place for hosts, URLs, Host header, enabled flag and preferred (default) model. Edit the registry, not code.

| Host | URL | Default model (preferred_model) | Other models / role |
|---|---|---|---|
| mini | http://127.0.0.1:11434 | gemma4:12b | qwen2.5-coder:7b for coding (coding_model). Bridge host, local. |
| studio | http://edgars-mac-studio.tail9ff217.ts.net:11434 | llama3.3:70b (coordinator) | llama3.3:70b-32k; papa-sancho-abuelito-edgar:latest, with backup tag papa-sancho-abuelito-edgar:20261209. |
| air | http://agng-aen-rpc.tail9ff217.ts.net:11434 (100.85.12.105) | bonsai-2:9b | Backup qwen2.5:3b (backup_model). bonsai needs think:false; without it the reply has no response field. Tailnet name is agng-aen-rpc. |
| box | none from the bridge | qwen2.5-3b-hf:latest | Reference only, enabled=false: the box has no tailnet IP, so it calls the bridge and the bridge cannot call it. All 8 Qwen models (see section 8). |

Final defaults recorded 2026-12-16 8:17 AM ET per parent update. Mesh run 3 (about 8:16 AM ET) passed on all six models and on Mini to Studio and Air to Mini, all with Host: localhost and think:false.

## 3. Rules for Ollama calls over Tailscale

1. **Host: localhost.** Ollama returns 403 when the HTTP Host header is the MagicDNS name. Every registry host sets "host_header": "localhost"; lib/bridge/models.py sends it.
2. **think: false.** Sent on every generate call, so reasoning models (e.g. gemma4, bonsai-2:9b) do not spend the token budget on hidden thinking. bonsai-2:9b without think:false returns no response field.
3. Only registered hosts and models installed on that host are callable. No arbitrary URLs, no shell.
4. Tailscale: DELACRUZ identity only. If Tailscale is down or signed out, report to Edgar; do not re-authenticate.

## 4. Bring-up (canon)

On the Mac Mini, in the repo:

    bin/bridge-up              # check and repair
    bin/bridge-up --check      # read-only status
    bin/bridge-up --reload     # also restart the launchd job (after changing bridge code)
    gbotar0 bridge up [flags]  # same script via bin/gbotar0-bridge

What bin/bridge-up does (idempotent):
1. Checks ~/Library/LaunchAgents/com.gbotar0.wf-mcp.plist points at this repo (python, mcp_http.py, GBOTAR0_HOME, WorkingDirectory). If wrong or missing, backs it up as .bak-<timestamp> and installs config/launchd/com.gbotar0.wf-mcp.mini.plist (the corrected template, no secrets).
2. Loads the job if not loaded (launchctl bootstrap gui/501), kickstarts it if unhealthy or with --reload (launchctl kickstart -k gui/501/com.gbotar0.wf-mcp). Otherwise leaves it running.
3. Waits for http://127.0.0.1:8787/bridge/health and checks the listener is the launchd pid.
4. Checks the bearer file exists with mode 600 (never prints it).
5. Checks tailscale is connected and tailscale serve maps / to 127.0.0.1:8787. Read-only: reports if missing, never changes serve/funnel.
6. Reads the public /bridge/mcp and /mcp tool lists with the bearer: model tools present, Relay still narrow.
7. Runs bridge doctor.
8. Probes Ollama on mini, studio and air through the registry.
9. Prints a one-screen status and RESULT OK or the problem count.

Do **not** use "gbotar0 bridge reload" or "mcp_ctl start" for bring-up: bridge reload pkills mcp_http.py and starts a hand-run copy outside launchd (it fought the launchd job on 2026-12-15/16), and mcp_ctl start touches Funnel.

### launchd details

- Job: com.gbotar0.wf-mcp, ~/Library/LaunchAgents/com.gbotar0.wf-mcp.plist, RunAtLoad + KeepAlive, so it starts at login and restarts if it exits.
- Runs <repo>/lib/wf/.venv/bin/python <repo>/lib/wf/mcp_http.py on 127.0.0.1:8787; lib/wf/mcp_http.py mounts the bridge at /bridge (lib/bridge/mount.py).
- Log: ~/.gbotar0-launchd/wf-mcp.log.
- Corrected 2026-12-16 7:21 AM ET after the repo moved to "Desktop/Desktop - Edgar's Mac mini/GbotAR0"; old plist kept as com.gbotar0.wf-mcp.plist.bak-20261216. Template in repo: config/launchd/com.gbotar0.wf-mcp.mini.plist. (config/launchd/com.gbotar0.wf-mcp.plist still has the old ~/Desktop/GbotAR0 path; kept unchanged.)
- Other jobs with the old path (com.edgar.gitmesh.sync, com.gbotar0.aen-attest) are out of scope; left alone.

## 5. Verify model calls

    bin/bridge-up --check
    # or MCP tools/call on https://edgars-mac-mini.tail9ff217.ts.net/bridge/mcp with the bearer:
    #   models_list {}
    #   model_generate {"host": "studio", "prompt": "..."}

Verified 2026-12-16 about 7:56 AM ET through the public bridge URL: mini gemma4:12b 1.3 s, air bonsai-2:9b 1.5 s, studio llama3.3:70b 1.8 s warm (22 s cold load earlier).

## 6. Troubleshooting (bridge_status fix codes and bring-up)

| Code / symptom | Fix |
|---|---|
| NOT_LISTENING, DAEMON_STALE, MOUNT_MISSING | bin/bridge-up (launchd). Not "gbotar0 bridge reload". |
| TOOLS_MISSING | lib/bridge/mcp_http.py tool list / lib/bridge/http.py TOOLS |
| RELAY_WIDENED | remove ping/model tools from lib/wf/mcp_http.py (Relay /mcp stays narrow) |
| GET_MCP_NOT_FINITE | lib/bridge/http.py: GET without a session must finish JSON |
| BEARER_MISSING / BEARER_MODE | state/wf/mcp.bearer mode 0600; do not paste it |
| plist points at old path | bin/bridge-up repairs it from the template |
| port 8787 held by a pid other than the launchd pid | a hand-started copy; bin/bridge-up --reload brings launchd back |
| model tools absent after code change | bin/bridge-up --reload |
| HOST_OFFLINE | host off, asleep, off the tailnet, or Ollama not running/listening on that host |
| OLLAMA_FORBIDDEN (403) | Host header: keep "host_header": "localhost" in the registry |
| serve mapping missing | report to Edgar; do not change tailscale serve/funnel |

## 7. Adding or re-enabling the Air

The Air is enabled (2026-12-16 morning, Ollama listening on *:11434 via LaunchAgent com.gbotar0.ollama-host-env with OLLAMA_HOST=0.0.0.0:11434). If it drops off:
1. Edgar brings the Air up and it joins the tailnet (DELACRUZ identity).
2. Check from the Mini: curl -s -H 'Host: localhost' http://agng-aen-rpc.tail9ff217.ts.net:11434/api/tags
3. In config/model-mesh.hosts.json set hosts.air.enabled = true and keep preferred_model = bonsai-2:9b (backup qwen2.5:3b). The registry is read on every call, so no reload is needed.
4. models_list {"host": "air"} should show ONLINE; model_generate {"host": "air", "prompt": "..."}.

## 8. Box (Relay VM) Ollama

Set up by another worker on the box (its notes: /workspace/model-mesh/SOP-box-ollama.md, 2026-12-16). Summary:
- Binary /home/box/.local/ollama/bin/ollama (v0.40.19); models in ~/.ollama/models; env ~/.config/ollama/env (OLLAMA_HOST=127.0.0.1:11434).
- No real boot hook on the box (PID 1 is tini, no systemd/cron). Autostart is a guarded hook near the top of ~/.bashrc that runs /home/box/.local/ollama/bin/ollama-autostart.sh ensure-quiet in the background, only for shells that read ~/.bashrc. So after a box restart Ollama stays down until the first such shell, or until someone runs the script. The hook's guards (OLLAMA_AUTOSTART_DONE, unsetting BASH_ENV) stop a fork storm seen 07:42-07:50 ET; do not remove them.
- Check: /home/box/.local/ollama/bin/ollama-autostart.sh status ; curl -s http://127.0.0.1:11434/api/version
- Models (8): qwen2.5-3b-hf:latest (main), qwen2.5:3b, qwen2.5-coder:7b, qwen2.5-coder:0.5b, qwen2.5:1.5b-instruct, qwen2.5:1.5b-instruct-registry, qwen2.5:0.5b, qwen2.5:0.5b-registry. ollama pull does not work on the box (registry blob host refused); blobs were fetched with curl and registered.
- Five zero-filled *-partial files (about 8.4 GB) remain in ~/.ollama/models/blobs. Do not delete without Edgar's approval.
- The box reaches the bridge at https://edgars-mac-mini.tail9ff217.ts.net/bridge/mcp with the bearer.

## 9. Files

- lib/bridge/models.py — model-mesh logic
- lib/bridge/mcp_http.py — registers models_list, model_generate on the bridge
- lib/bridge/http.py — advertised bridge tool list (health / sessionless GET)
- lib/bridge/test_models.py — offline unit tests (Ollama mocked)
- config/model-mesh.hosts.json — host registry
- bin/bridge-up — idempotent bring-up; lib/bridge/ctl.py "up" subcommand
- config/launchd/com.gbotar0.wf-mcp.mini.plist — corrected launchd template
