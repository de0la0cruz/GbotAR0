# LLM Master Skill

**When to use:** when installing or configuring Ollama models on any of Edgar's four hosts, connecting them over Tailscale or the Mini MCP bridge, syncing or deduplicating models, opening Ollama log-follower terminals, building, launching or checking the steering dashboard, running or resuming the coordination loop, validating or swapping the Abraham OpenAI key, or checking or repairing restart automation after a boot.

| Field | Value |
|---|---|
| File | LLM-Master-Skill.md |
| Owner / maintainer | Edgar de la Cruz / GbotAR0 (Relay) |
| Effective | 2026-12-16 (America/Detroit, ET) |
| Locations | edgars-ai-apps (Studio): docs/LLM-Master-Skill.md · GbotAR0 mirror: docs/LLM-Master-Skill.md · box copy: /workspace/sop-mesh-master/LLM-Master-Skill.md |
| Companions | docs/SOP-model-mesh-master.md (master SOP, GbotAR0 b533b24 / edgars-ai-apps 099c2e9), docs/SOP-mesh-restart.md (GbotAR0 871db41, c7548b3 / edgars-ai-apps 42a3116), docs/SOP-model-mesh-bridge.md, tools/llm-coord/README.md (GbotAR0 1353baa) |
| Mode | Documentation only. Writing this skill changed no host: nothing was started, stopped, loaded or installed, and launchd, Ollama and Tailscale state were not touched. |
| Verification basis | Read-only inspection of the files above and of live read-only state (launchctl list/print, /api/tags, /api/ps, file modes, process lists) at about 8:42–8:45 AM ET on 2026-12-16. Facts that could not be confirmed from files are marked **unverified**. |

---

## 0. Scope and roles

### 0.1 Scope

- **In scope:** the four hosts (Relay's computer = the box, Mac Studio, Mac Mini, MacBook Air); Ollama on each; the DELACRUZ Tailscale tailnet; the Mini MCP bridge; model placement and deduplication; log-follower terminals; the steering dashboard and box logging proxy; the coordination loop; the Abraham OpenAI key; restart automation.
- **Out of scope / not authorized by this skill:** any host change. Each procedure below describes how a change is made *when Edgar directs it*. Deletions, model reinstalls, key swaps, launchd changes and any Tailscale change need Edgar's explicit word.

### 0.2 Roles

| Role | Who / what |
|---|---|
| Owner and final authority | Edgar de la Cruz |
| Operator, reader-of-record | GbotAR0 (Relay): steers, reviews, verifies, documents, reports |
| Coordinator model | Mac Studio llama3.3:70b (pinned) |
| Worker models | Mini gemma4:12b, Mini qwen2.5-coder:7b (on demand), Air bonsai-2:9b, box qwen2.5-3b-hf |
| Bridge host | Mac Mini, com.gbotar0.wf-mcp |
| Dashboard host | Mac Studio, com.gbotar0.llm-dashboard |

### 0.3 Host inventory

| Host | Tailnet name | Ollama | Log |
|---|---|---|---|
| Box (Relay's computer) | none (not a tailnet Ollama endpoint; no tailscale or ping binaries) | v0.40.19 at /home/box/.local/ollama/bin/ollama, 127.0.0.1:11434, started by a guarded ~/.bashrc hook; no systemd | ~/.local/share/ollama/ollama-serve.log |
| Mac Studio | edgars-mac-studio.tail9ff217.ts.net (100.82.160.85) | launchd dev.agng.studio.ollama (agng2 bundled ollama 0.40.13), 127.0.0.1:11434 | ~/Library/Application Support/agng2 Studio/ollama/logs/stderr.log (+ stdout.log) |
| Mac Mini | edgars-mac-mini.tail9ff217.ts.net (100.127.206.115 per SOP-mesh-restart) | Homebrew ollama (sh.brew.ollama, 0.33.0 per SOP-mesh-restart), 127.0.0.1:11434 | /opt/homebrew/var/log/ollama.log |
| MacBook Air | agng-aen-rpc.tail9ff217.ts.net (100.85.12.105) | Ollama.app (com.ollama.ollama, 0.40.22 per SOP-mesh-restart), *:11434 via com.gbotar0.ollama-host-env | ~/.ollama/logs/server.log |

---

## 1. Install and configure Ollama models on any host

### 1.1 Purpose
Keep each host's Ollama serving its assigned models, installed and configured the same way every time, within each host's memory limits.

### 1.2 Prerequisites
- Edgar's direction for any install, pull, copy or removal.
- Disk space above the floors in §3.2.
- Know which server owns port 11434 on the Studio (see §8.4).

### 1.3 Model targets

| Host | Models | Role / note |
|---|---|---|
| Studio | llama3.3:70b | Coordinator, pinned (keep_alive -1) by com.gbotar0.ollama-warm |
| Studio | llama3.3:70b-32k | Kept; not pinned |
| Studio | papa-sancho-abuelito-edgar:latest (+ :20261209 backup tag) | Held (8:35 AM ET decision: papa-sancho stays held, full 70B stays coordinator) |
| Mini | gemma4:12b | Pinned |
| Mini | qwen2.5-coder:7b | On demand only; the Mini's scheduler evicts it for memory, so the warm agent does not pin it (c7548b3) |
| Air | bonsai-2:9b (pinned), qwen2.5:3b (backup) | |
| Box | 8 Qwen models: qwen2.5-3b-hf:latest, qwen2.5:3b, qwen2.5-coder:7b, qwen2.5-coder:0.5b, qwen2.5:1.5b-instruct, qwen2.5:1.5b-instruct-registry, qwen2.5:0.5b, qwen2.5:0.5b-registry | qwen2.5-3b-hf kept warm |
| Nowhere | llama2:7b-chat-q4_K_M (Q4 7B Llama) | Deleted from the Studio 2026-12-15 8:28 PM ET. May only ever be reinstalled on the Studio, and only on Edgar's word. **Never install it on the box, Mini or Air.** |

Read-only /api/tags at about 8:43 AM ET matched these targets on all four hosts (Studio listed its four tags, Mini two, Air two, box eight).

### 1.4 Configuration per host

**Box**
- Binary: /home/box/.local/ollama/bin/ollama (v0.40.19, confirmed).
- Environment: ~/.config/ollama/env sets OLLAMA_HOST=127.0.0.1:11434 and OLLAMA_CONTEXT_LENGTH=32768.
- Start / check: \`~/.local/ollama/bin/ollama-autostart.sh [start|status|ensure-quiet]\`. It is idempotent (flock, exits if /api/version answers) and logs to ~/.local/share/ollama/ollama-serve.log.
- Boot: guarded ~/.bashrc hook "ollama-autostart" (lines 5–10) runs it with ensure-quiet. Do not remove the guards.
- Models live under ~/.ollama/models (seen in the llama-server command line).

**Studio**
- launchd dev.agng.studio.ollama: RunAtLoad, KeepAlive SuccessfulExit=false.
- Environment: OLLAMA_HOST=127.0.0.1:11434, OLLAMA_MAX_LOADED_MODELS=1, OLLAMA_NUM_PARALLEL=1, OLLAMA_NO_CLOUD=1, OLLAMA_NOPRUNE=1, OLLAMA_MODELS="/Users/edgardelacruz/Library/Application Support/agng2 Studio/ollama/models".
- Binary: ~/Desktop/"Desktop - Edgar’s Mac Studio"/agng2/"agng2 Studio"/runtime/studio-tools/ollama-0.40.13/ollama serve.
- Because MAX_LOADED_MODELS=1, loading any other model evicts the 70B; the warm agent re-pins the 70B within 10 minutes.

**Mini**
- Homebrew ollama, launchd sh.brew.ollama (RunAtLoad, KeepAlive).

**Air**
- Ollama.app; com.gbotar0.ollama-host-env sets OLLAMA_HOST=0.0.0.0:11434 at login so the Air is reachable over the tailnet. If Ollama.app starts first it binds 127.0.0.1 only (see SOP-mesh-restart §4).

### 1.5 Steps (only on Edgar's direction)
1. Check disk (§3.2) and list current models: \`curl -s -H 'Host: localhost' http://127.0.0.1:11434/api/tags\`.
2. Pull: \`<ollama binary> pull <model>\` on that host (the Studio binary path is in §1.4). Record name, digest and size.
3. Create a custom model from a Modelfile only with the Modelfile backed up in git first. The exact papa-sancho Modelfile procedure is **unverified** here.
4. Warm / pin: \`~/relay-work/boot/bin/ollama-warm --wait 600 <model>\` (Macs) or \`~/.local/ollama/bin/ollama-warm\` (box). It sends an empty prompt with keep_alive -1 and think:false and skips models already pinned.
5. Custom-model calls that reason (gemma4, papa-sancho): send \`"think": false\` (§2.4).

### 1.6 Studio memory math (96 GiB)

| Item | Value |
|---|---|
| Studio RAM | 103.1 GB = 96 GiB (hw.memsize 103079215104) |
| Metal GPU working set | about 83.5 GB (no wired-limit override; iogpu.wired_limit_mb = 0) |
| llama3.3:70b loaded | 86.6 GB (/api/ps showed size 86.61 GB, context_length 131072) |
| llama3.3:70b-32k loaded | 53.2 GB |
| papa-sancho-abuelito-edgar loaded | 25.1 GB (18.56 GB on disk; context adds the rest) |
| One 7B, Q4, small context | about 5–6 GB (estimate, not measured) |

- The two 70Bs (86.6 + 53.2 GB) cannot be loaded together.
- 32k + papa-sancho + a 7B ≈ 84 GB loaded, at or over the 83.5 GB GPU limit: does not fit as configured.
- The full 70B itself recommended option (c): 32k + papa-sancho + a 7B with shortened context windows, about 79 GB, with OLLAMA_MAX_LOADED_MODELS=3. **Not adopted unless Edgar says so.** It would leave macOS only a few GB and needs an Ollama restart; no 7B is installed.
- The 83.5 GB, 53.2 GB and 25.1 GB figures come from the 8:37 AM ET measurement reported on the call; they were not re-measured for this document.

### 1.7 Verification
- \`curl -s -H 'Host: localhost' http://127.0.0.1:11434/api/version\` and \`/api/tags\`; \`/api/ps\` shows pinned models with expires_at in year 2319.
- \`~/relay-work/boot/bin/mesh-boot-check\` (Macs) or \`~/.local/ollama/bin/mesh-boot-check\` (box).

### 1.8 Rollback
- Never delete a model without Edgar's explicit word.
- Restore a changed config or plist from its \`*.bak-YYYYMMDD\` copy, on Edgar's direction.

---

## 2. Connect hosts over Tailscale and the Mini MCP bridge

### 2.1 Purpose
Let the hosts and the bridge reach each other's Ollama servers safely over the existing tailnet.

### 2.2 Prerequisites and hard rules (standing, 2026-12-09)
1. Use only the existing **DELACRUZ** Tailscale identity (signed in on the Mac Studio).
2. Never create new Tailscale accounts, auth keys or logins.
3. Never re-authenticate. If Tailscale is down or signed out, report it to Edgar.
4. Never change \`tailscale serve\` or \`funnel\`.
5. Never run \`mcp_ctl start\`.
6. The box has no tailscale or ping binaries (confirmed: neither is on PATH), and no inbound tailnet address. It reaches the mesh through the public bridge URL and pushes its proxy state to the Studio dashboard.

### 2.3 Endpoints
- Ollama: http://edgars-mac-studio.tail9ff217.ts.net:11434, http://edgars-mac-mini.tail9ff217.ts.net:11434, http://agng-aen-rpc.tail9ff217.ts.net:11434.
- Mini MCP bridge: launchd com.gbotar0.wf-mcp on 127.0.0.1:8787, published at https://edgars-mac-mini.tail9ff217.ts.net/bridge/mcp. Bearer in state/wf/mcp.bearer (mode 600). **Never print, paste or commit it.** Health: https://edgars-mac-mini.tail9ff217.ts.net/bridge/health.
- Model tools models_list and model_generate are on /bridge/mcp only.
- Bridge bring-up (Mini, in the repo): \`bin/bridge-up --check\` (read-only), \`bin/bridge-up\` (repair), \`bin/bridge-up --reload\`.

### 2.4 Call rules
1. **Always send \`Host: localhost\`** on cross-host Ollama calls. Without it Ollama answers 403 when the Host header is the MagicDNS name.
2. **\`"think": false\`** for gemma4 and for papa-sancho (and other reasoning models such as bonsai-2:9b).
3. Only registered hosts and models installed on that host are callable through the bridge.

Example:

    curl -s -H 'Host: localhost' http://edgars-mac-mini.tail9ff217.ts.net:11434/api/generate \
      -d '{"model":"gemma4:12b","prompt":"Reply OK","stream":false,"think":false}'

### 2.5 Verification
- Macs: \`tailscale status\` lists the peers (or /Applications/Tailscale.app/Contents/MacOS/Tailscale status). Empty output: report to Edgar.
- \`curl -s -H 'Host: localhost' http://<magicdns>:11434/api/version\` from another Mac.
- \`curl -s https://edgars-mac-mini.tail9ff217.ts.net/bridge/health\` returns \`"ok":true\`.

### 2.6 Rollback
None by this skill: Tailscale serve/funnel is never changed here. Report problems to Edgar.

---

## 3. Sync models across the four hosts, with deduplication

### 3.1 Purpose
Keep each model on the host that uses it, without duplicates, accidental copies or deletions.

### 3.2 Prerequisites and rules
- Back up before editing (\`*.bak-YYYYMMDD\`); write forward only.
- Delete nothing without Edgar's explicit word. Do not copy a model to a second host without Edgar's approval.
- Disk floors: Mini 5 GB free; box 1.5 GB free on /workspace; Studio at least 20 GiB free.
- Never run recursive find, stat, du, rsync, grep or diff over iCloud Drive, ~/Library/Mobile Documents or "Desktop - Edgar’s …" folders. Use \`ls\`, or \`git ls-files\` inside a repo.
- The Q4 7B Llama is never synced to the box, Mini or Air (§1.3).

Read-only disk check at about 8:43 AM ET: Studio 171 GiB free, Mini 41 GiB, Air 24 GiB, box /workspace 14 GB. All above the floors.

### 3.3 Steps
1. Inventory each host: \`curl -s -H 'Host: localhost' http://<host>:11434/api/tags\` and record name, digest and size.
2. Compare digests. The same digest means the same weights; different tags of one digest are not duplicates to remove without Edgar.
3. Check the target against §1.3. A model that belongs on another host is not copied.
4. Check free space on the target against §3.2 before any copy.
5. Copy only on Edgar's direction, by pull on the target or by copying the manifest and blobs between model directories (exact copy procedure per host: **unverified**). Back up the target's manifest first.
6. Re-run the inventory and record the result.

Digests observed at about 8:43 AM ET (first 12 hex characters):

| Model | Digest | Size on disk | Hosts |
|---|---|---|---|
| llama3.3:70b | a6eb4748fd29 | 42.52 GB | Studio |
| llama3.3:70b-32k | 35adb000bad9 | 42.52 GB | Studio (same digest as llama3.3:70b: same weights, different context) |
| papa-sancho-abuelito-edgar:latest | 58a9946c52a6 | 18.56 GB | Studio |
| papa-sancho-abuelito-edgar:20261209 | eecd688f0882 | 18.56 GB | Studio |
| gemma4:12b | 6114515d63c1 | 8.02 GB | Mini |
| qwen2.5-coder:7b | dae161e27b0e | 4.68 GB | Mini, box |
| bonsai-2:9b | c8b5462f8688 | 3.18 GB | Air |
| qwen2.5:3b | 357c53fb659c | 1.93 GB | Air, box |
| qwen2.5-3b-hf:latest | 86831d7932df | 2.10 GB | box |

qwen2.5-coder:7b (Mini and box) and qwen2.5:3b (Air and box) are the known cross-host duplicates; they stay as they are unless Edgar decides otherwise.

### 3.4 Verification
Inventory matches §1.3; disk floors respected.

### 3.5 Rollback
Restore manifests from backups. Never delete to "undo" a copy; report to Edgar.

---

## 4. Open Ollama log-follower terminals on each desktop

### 4.1 Purpose
Keep one visible terminal on each desktop following that host's Ollama log.

### 4.2 Prerequisites
A logged-in graphical session (Aqua on the Macs; X display :2, fallback :1, on the box).

### 4.3 Per host

| Host | Mechanism | Follows |
|---|---|---|
| Studio | launchd com.gbotar0.ollama-logterm (RunAtLoad, Aqua) → ~/relay-work/boot/bin/ollama-logterm | ~/Library/Application Support/agng2 Studio/ollama/logs/stderr.log and stdout.log |
| Mini | com.gbotar0.ollama-logterm | /opt/homebrew/var/log/ollama.log |
| Air | com.gbotar0.ollama-logterm | ~/.ollama/logs/server.log |
| Box | ~/.bashrc hook box-boot-ensure → ~/.local/ollama/bin/box-boot-ensure.sh daemon → xfce4-terminal "ollama log" on display :2 (fallback :1) | ~/.local/share/ollama/ollama-serve.log |

ollama-logterm waits 25 s, skips if \`tail -n 20 -F <log>\` already runs, otherwise writes ~/relay-work/boot/ollama-log.command and opens it with \`open -a Terminal\`. Its log: ~/relay-work/boot/logs/ollama-logterm.log.

### 4.4 Steps (on Edgar's direction)
- Macs: \`launchctl kickstart gui/$(id -u)/com.gbotar0.ollama-logterm\` (opens after 25 s).
- Box: \`~/.local/ollama/bin/box-boot-ensure.sh once\`.

### 4.5 Verification
mesh-boot-check row "log terminal (tail -F)" GREEN; box: \`~/.local/ollama/bin/box-boot-ensure.sh status\`. At about 8:43 AM ET the box "ollama log" xfce4-terminal was running.

### 4.6 Rollback
Close the terminal window by hand. To stop the agent reopening it: \`launchctl bootout gui/$(id -u)/com.gbotar0.ollama-logterm\` and move the plist aside as \`.disabled-YYYYMMDD\` (nothing deleted), only on Edgar's direction.

---

## 5. Build and launch the steering dashboard

### 5.1 Purpose
One place to observe and control the mesh. **Observe and control only. No chat UI. No Open WebUI.**

### 5.2 Components
- Studio: ~/relay-work/llm-dashboard/ (dashboard.py, index.html, README-for-dashboard.md, logs/dashboard.log, secrets/dash.token mode 600).
- launchd com.gbotar0.llm-dashboard: RunAtLoad + KeepAlive; LLM_DASH_PORT=8797; LLM_DASH_BINDS=127.0.0.1,100.82.160.85.
- URL: http://edgars-mac-studio.tail9ff217.ts.net:8797/ (also http://127.0.0.1:8797/ and http://100.82.160.85:8797/).
- Mini bridge routes: GET /bridge/llm/state and POST /bridge/llm/control (dash token).
- Box logging proxy: ~/.local/llm-dashboard/box_llm_proxy.py on 127.0.0.1:11435, started by ~/.local/ollama/bin/llm-proxy-autostart.sh; logs to ~/.local/share/llm-dashboard/llm-calls-YYYYMMDD.jsonl (secrets redacted). It pushes state to the dashboard (POST /api/push/box) every 2 s and receives box control commands in the reply.
- Dashboard endpoints: GET / and /api/state, GET /healthz, POST /api/control (requires header X-Dash: 1), POST /api/push/box and /api/push/box-results (bearer dash token).
- Controls: cancel, pause, resume, redirect, unload.

Read-only at about 8:43 AM ET: dashboard returned HTTP 200 on 127.0.0.1:8797; the box proxy was running.

### 5.3 Steps (on Edgar's direction)
1. Back up any file to be edited (\`*.bak-YYYYMMDD\`).
2. Load: \`launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.gbotar0.llm-dashboard.plist\`.
3. Box proxy: \`~/.local/ollama/bin/llm-proxy-autostart.sh\` (exits if the proxy already answers).

### 5.4 Verification
- \`curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8797/\` → 200; \`/healthz\` → ok.
- Box: \`curl -s http://127.0.0.1:11435/_llm/health\`.
- Note: bin/mesh-boot-check still checks port **8790** and so reports the dashboard RED; it should check 8797 (§8.5).

### 5.5 Rollback
\`launchctl bootout gui/$(id -u)/com.gbotar0.llm-dashboard\`; restore dashboard.py or the plist from \`*.bak-YYYYMMDD\`. Only on Edgar's direction.

---

## 6. Coordination loop: 70B coordinator, local models as workers

### 6.1 Purpose
An always-on, read-only loop in which the Studio llama3.3:70b plans and summarizes and the local worker models do the work. It flags anomalies and never acts on them.

### 6.2 Components

| Role | Host | Model |
|---|---|---|
| Coordinator | Studio | llama3.3:70b |
| Worker: anomaly summarizer | Mini | gemma4:12b |
| Worker: log reviewer | Mini | qwen2.5-coder:7b |
| Worker: Air status checker | Air | bonsai-2:9b |
| Worker: grader / digest | Box | qwen2.5-3b-hf:latest via /workspace/llm-coord/box_worker.py (pulls jobs from the Studio at :8795) |

- Daemon: ~/relay-work/llm-coord/bin/llm_coord.py (same file as GbotAR0 tools/llm-coord/llm_coord.py), launchd com.gbotar0.llm-coord (RunAtLoad, KeepAlive).
- Cycle every 300 s: health → 70B plan → workers in parallel → 70B summary → keep-alive re-warm. On start it waits up to 15 min for the Studio Ollama and the bridge.
- **PAUSE file** ~/relay-work/llm-coord/PAUSE holds the loop: while it exists the daemon sets state "paused" and checks again every 30 s.
- Logs: ~/relay-work/llm-coord/state/coord-YYYYMMDD.jsonl and state/status.json; logs/daemon.log.
- Queue: drop a JSON task in ~/relay-work/llm-coord/queue/; results in queue/done/.
- Secrets (600): ~/relay-work/llm-coord/secrets/bridge.bearer and coord.token; box /workspace/llm-coord/secrets/. Never print or commit.

### 6.3 Current state
Paused pending Edgar's go. At about 8:43 AM ET: PAUSE existed (created 8:32 AM ET), and com.gbotar0.llm-coord was **not loaded** in launchd and no llm_coord.py process was running. The box worker was not running either (its log ends at 8:29 AM ET). So resuming needs both the PAUSE removal and the bootstrap below.

### 6.4 Resume (only when Edgar says go)

    # Studio
    rm ~/relay-work/llm-coord/PAUSE
    launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.gbotar0.llm-coord.plist
    # Box
    cd /workspace/llm-coord && setsid nohup python3 box_worker.py >/dev/null 2>&1 &

(Note: \`rm\` here removes only the hold file, on Edgar's go.)

### 6.5 Pause / stop
- Pause: \`touch ~/relay-work/llm-coord/PAUSE\`.
- Stop: \`launchctl bootout gui/$(id -u)/com.gbotar0.llm-coord\`; box worker: \`kill $(cat /workspace/llm-coord/box_worker.pid)\`.

### 6.6 Verification
state/status.json has a recent \`updated\` and advancing \`cycle\`; coord-YYYYMMDD.jsonl shows cycle_end entries; mesh-boot-check "coord heartbeat" GREEN (status.json younger than 15 min). While paused or unloaded, a stale heartbeat is expected.

### 6.7 Token metering (gap)
- Ollama responses carry prompt_eval_count and eval_count.
- The coordination loop does **not** record them: llm_coord.py has no reference to eval_count, and none of the 22 lines in state/coord-20261216.jsonl has a token field (job records hold latency_s only).
- The box logging proxy does record token counts for calls that pass through it: llm-calls-20261216.jsonl had 75 lines, with \`tokens\` on 71 and \`eval_tokens\` (from eval_count) on its 4 "end" events; prompt_eval_count was not present.
- The Mini bridge log state/wf/llm-calls-YYYYMMDD.jsonl was **not found** in the Mini repo's state/wf/ at about 8:43 AM ET, so its token fields are **unverified**.
- No baseline of prior OpenAI API usage (RA1 key era) was found; an OpenAI usage export would be needed.

### 6.8 Rollback
Recreate PAUSE to hold the loop; bootout to stop it. Restore llm_coord.py from backup if edited.

---

## 7. Abraham-style key validation and swap

### 7.1 Purpose
Validate and install the OpenAI API key on all four hosts without exposing it.

### 7.2 Prerequisites and rules
- The key enters only through the secure vault env_secret form, as \`$OPENAI_API_KEY\`. **Never paste a key in chat.**
- Never print the key. Report only its length, a prefix/suffix mask and sha8 (first 8 hex characters of its SHA-256).
- Never touch Claude, AG_NG_HTTPS_TOKEN or AG_NG_GITHUB_TOKEN.
- Swaps write **only live configs**.

### 7.3 Steps (on Edgar's direction)
1. **Validate** the vault value with an OpenAI models-list call (GET https://api.openai.com/v1/models) using the environment variable, without echoing it. Expect HTTP 200. Also check the \`sk-\` prefix. If validation fails, do not swap; report to Edgar.
2. **Fingerprint** without disclosure: length, masked prefix/suffix, sha8.
3. **Back up** the existing file: \`cp -p ~/.config/openai/api_key ~/.config/openai/api_key.bak-YYYYMMDD\`.
4. **Write** \`~/.config/openai/api_key\` from the vault variable on each host (box, Studio, Mini, Air), mode 600, directory mode 700.
5. **Verify by read-back:** mode, size, length, mask, sha8, and a live models-list call with the installed file. Never print the value.
6. **Record** the result (no secret) and commit and push SOP/handoff updates upstream.

### 7.4 State at about 8:43 AM ET (read-only)
| Host | ~/.config/openai | api_key |
|---|---|---|
| Box | 700 | 600, 164 bytes |
| Studio | drwx------ | -rw-------, 164 bytes |
| Mini | drwx------ | -rw-------, 164 bytes |
| Air | drwx------ | -rw-------, 164 bytes |

Limitation (from SOP-model-mesh-master §6): no tool reads ~/.config/openai/api_key yet.

### 7.5 Rollback
Copy the \`*.bak-YYYYMMDD\` back over the live file, restore mode 600, verify by fingerprint.

---

## 8. Restart automation: everything comes back on boot

### 8.1 Purpose
After any reboot, the mesh returns with no manual steps: Ollama serving, key models resident, a log terminal on each desktop, dashboard up, bridge reachable, and the loop in its intended state.

### 8.2 Studio
| Order | Agent | Does |
|---|---|---|
| 1 | dev.agng.studio.ollama | Ollama on 127.0.0.1:11434 |
| 2 | com.gbotar0.ollama-warm | RunAtLoad + StartInterval 600; waits up to 600 s, pins llama3.3:70b (keep_alive -1) |
| 3 | com.gbotar0.ollama-logterm | Opens the log terminal (§4) |
| 4 | com.gbotar0.llm-dashboard | Port 8797 |
| 5 | com.gbotar0.llm-coord | Coordination loop, held by PAUSE |

### 8.3 Mini, Air, box
- Mini: sh.brew.ollama; com.gbotar0.wf-mcp (bridge); com.gbotar0.ollama-warm pins gemma4:12b only; com.gbotar0.ollama-logterm.
- Air: com.gbotar0.ollama-host-env; Ollama.app; com.gbotar0.ollama-warm pins bonsai-2:9b; com.gbotar0.ollama-logterm.
- Box: ~/.bashrc hooks "ollama-autostart" (lines 5–10) and "box-boot-ensure" (lines 11–16). Nothing runs until the first shell opens on the box. The proxy autostart (~/.local/ollama/bin/llm-proxy-autostart.sh) exists, but **no caller was found** in ~/.bashrc, ollama-autostart.sh or box-boot-ensure.sh, so whether the proxy restarts on boot is **unverified**.

### 8.4 Ollama.app login item on the Studio
Ollama.app also autostarts on the Studio as an SMAppService login item (com.ollama.ollama) and competes for port 11434. Edgar approved turning it off. It is an SMAppService item that cannot be toggled by command; it must be switched off in **System Settings > General > Login Items & Extensions**, or a quit-at-login job used. At about 8:43 AM ET com.ollama.ollama was still enabled, the Ollama.app process was running, and port 11434 was owned by the agng2 ollama (pid 1575).

### 8.5 Checker
Run \`~/relay-work/boot/bin/mesh-boot-check\` (Macs), \`~/.local/ollama/bin/mesh-boot-check\` (box) or \`bin/mesh-boot-check\` from a GbotAR0 checkout. Read-only GREEN/RED table; exit code = number of RED rows.

Known defect: mesh-boot-check still checks the dashboard at **port 8790**; the dashboard runs on **8797**, so that row is RED even when the dashboard is healthy. Not fixed by this document.

### 8.6 Verification
mesh-boot-check on each host; Mini \`bin/bridge-up --check\`; /api/ps on each host for the pinned models; dashboard /healthz.

### 8.7 Rollback
Per SOP-mesh-restart §9: bootout the added agent and move its plist aside as \`.disabled-YYYYMMDD\` (nothing deleted). Box: restore ~/.bashrc from ~/.bashrc.bak-20261216-boot. Only on Edgar's direction.

---

## 9. Standing rules

1. **"Stop all agents"** means Grok Bot agents, their subagents and routines only. Never kill Studio Ollama, Codex, river/tmux, launchd jobs or other non-Grok Bot sessions.
2. **Urgent orders** to lanes go out with the urgent wake flag (SendToAgent priority true). Verify within about two minutes by reading the lane's transcript; re-send once urgently; report any lane still silent.
3. **Git:** write forward only; back up before editing. Never force-push, reset, rebase, amend or use --no-verify. If a push is rejected, run \`git pull --no-rebase\`, then push again. Stage only the intended path.
4. **Secrets:** redact them. Never print, paste or commit a bearer token or API key.
5. Tailscale: DELACRUZ identity only (§2.2). Delete nothing without Edgar's explicit word.

---

## 10. Unverified items

- Whether the box logging proxy restarts on boot (no caller of llm-proxy-autostart.sh found) (§8.3).
- Mini bridge llm-calls JSONL and its token fields (§6.7).
- Exact model copy procedure between hosts (§3.3) and the papa-sancho Modelfile procedure (§1.5).
- Studio GPU working set 83.5 GB and loaded sizes of the 32k (53.2 GB) and papa-sancho (25.1 GB): from the 8:37 AM ET call measurement, not re-measured here (§1.6).
- Mini and Air Ollama versions (0.33.0, 0.40.22) and the Mini tailnet IP: taken from SOP-mesh-restart, not re-checked.

## 11. Change log

| Date | Change | By |
|---|---|---|
| 2026-12-16 | LLM Master Skill written (renamed from "SKILL-model-mesh-master" on Edgar's instruction). Documentation only; no host changes. | Relay (GbotAR0) |
