# SOP-model-mesh-master — Canonical SOP: LLM Model Mesh, Tailscale, MCP Bridge, Restart Automation, Steering Dashboard, Key Management and Standing Rules

| Field | Value |
|---|---|
| Document | docs/SOP-model-mesh-master.md (GbotAR0) |
| Status | Canonical master SOP. Companion SOPs stay in force for their own detail (see §1.3). |
| Effective | 2026-12-16 |
| Authority | Edgar de la Cruz, live voice call, 2026-12-16 8:29 AM ET: "Write a formal Standard Operating Procedure (SOP) document based on everything established in this voice call", with the scope expanded at 8:29 AM ET to fold in standing rules from Dec 11–16. |
| Written by | Relay (GbotAR0), document-only job: no host changes were made while writing it. |
| Operating mode | Write-forward only. Back up before editing. Delete nothing unless Edgar says so. |

---

## 1. Purpose, scope, roles

### 1.1 Purpose

Put in one place everything established on 2026-12-16 for the four-host local-LLM model mesh (Ollama over Tailscale, the Mini MCP bridge, restart automation, the steering dashboard and the Abraham OpenAI key), together with the standing rules from Dec 11–16 that govern how Relay and the lanes operate it, so the mesh can be understood, checked, restarted and handed off without rebuilding it from memory.

### 1.2 Scope

- In scope: the four hosts (Relay's computer/box, Mac Studio, Mac Mini, MacBook Air); Ollama on each; the Tailscale tailnet (DELACRUZ identity); the Mac Mini MCP bridge; boot/restart automation; the coordination loop; the steering dashboard; the Abraham OpenAI key procedure; model placement and deduplication; git rules for SOPs and handoffs; the listed standing rules.
- Out of scope: changing hosts. This document describes procedure; it does not authorize any change. Any host change needs Edgar's direction and follows the procedures here.

### 1.3 Related documents

| Document | Covers |
|---|---|
| docs/SOP-model-mesh-bridge.md (GbotAR0, from ea34bb1ca / c1b08d8f1, main f99194fba) | Bridge architecture, model tools, bring-up, troubleshooting, box Ollama detail. |
| config/model-mesh.hosts.json | Host registry for the bridge (URLs, Host header, default models, roles). |
| docs/SOP-mesh-restart.md | Restart/boot automation detail. **Not present in GbotAR0 main as of 8:30 AM ET 2026-12-16** (a concurrent job was writing it). If it exists, it is the reference for §5 and this SOP does not duplicate it. |
| SOP-relay-80-20-q4-7b.md | 2026-12-15 7:43 PM ET 80/20 delegation to the Q4 7B. |
| SOP-TOKEN-REFRESH-UPSTREAM.md (edgars-ai-apps) | Commit and push upstream on token refresh. |
| SOP-relay-centralized-monitoring.md | Relay as reader-of-record for all lanes (2026-12-10). |
| /workspace/model-mesh/SOP-box-ollama.md (box) | Box Ollama install, autostart and models. |

### 1.4 Roles

| Role | Who / what |
|---|---|
| Owner and final authority | Edgar de la Cruz. Approves deletions, key swaps, posts, reinstalls and any change to Tailscale. |
| Operator / reader-of-record | Relay (GbotAR0). Steers, reviews, verifies, commits SOPs, relays status to Edgar. |
| Coordinator model | Mac Studio llama3.3:70b. |
| Worker models | Qwen (box qwen2.5-3b-hf; Mini qwen2.5-coder:7b), Gemma (Mini gemma4:12b), Bonsai (Air bonsai-2:9b). |
| Bridge host | Mac Mini, com.gbotar0.wf-mcp. |
| Caller | The box (Relay's computer) calls the bridge; the bridge cannot call the box (the box has no tailnet IP). |

---

## 2. Four-host Ollama model mesh over Tailscale

### 2.1 Tailscale rules (standing, 2026-12-09)

1. Use only the existing **DELACRUZ** Tailscale identity (signed in on the Mac Studio) for cross-host work.
2. Never create new Tailscale accounts, auth keys or logins.
3. If Tailscale is down or signed out, report it to Edgar. Never re-authenticate.
4. Never change \`tailscale serve\` or \`funnel\`. bin/bridge-up only reads the serve mapping.
5. Never run \`mcp_ctl start\` (it touches Funnel), and do not use "gbotar0 bridge reload" for bring-up (it starts a hand-run copy outside launchd).

### 2.2 Hosts and models

| Host | Address | Ollama | Models kept | Default model |
|---|---|---|---|---|
| Relay's computer (box) | local only, 127.0.0.1:11434 | v0.40.19 at /home/box/.local/ollama/bin/ollama | Its 8 Qwen models: qwen2.5-3b-hf:latest, qwen2.5:3b, qwen2.5-coder:7b, qwen2.5-coder:0.5b, qwen2.5:1.5b-instruct, qwen2.5:1.5b-instruct-registry, qwen2.5:0.5b, qwen2.5:0.5b-registry | qwen2.5-3b-hf (warm model) |
| Mac Studio | edgars-mac-studio.tail9ff217.ts.net (100.82.160.85), :11434 | launchd dev.agng.studio.ollama | llama3.3:70b, llama3.3:70b-32k, papa-sancho-abuelito-edgar:latest, papa-sancho-abuelito-edgar:20261209 | llama3.3:70b (coordinator) |
| Mac Mini (bridge host) | edgars-mac-mini.tail9ff217.ts.net, :11434 | Homebrew ollama | gemma4:12b, qwen2.5-coder:7b | gemma4:12b |
| MacBook Air | agng-aen-rpc.tail9ff217.ts.net (100.85.12.105), :11434 | LaunchAgent com.gbotar0.ollama-host-env (OLLAMA_HOST=0.0.0.0:11434) | bonsai-2:9b, qwen2.5:3b (backup) | bonsai-2:9b |

Read-only check at about 8:31 AM ET 2026-12-16, after the Studio restart: Studio /api/tags listed exactly the four Studio models above, and /api/ps showed llama3.3:70b loaded. Box /api/ps showed qwen2.5-3b-hf:latest and qwen2.5:0.5b loaded. Box Ollama version 0.40.19 confirmed.

### 2.3 Call rules

1. **Host: localhost.** Send the header \`Host: localhost\` on every cross-host Ollama call over Tailscale. Without it, Ollama answers 403 when the Host header is the MagicDNS name. Every registry host sets \`"host_header": "localhost"\`.
2. **think:false.** Send \`"think": false\` for gemma4, and for other reasoning models (e.g. bonsai-2:9b, which returns no response field without it). The registry default is \`"think": false\`.
3. Only registered hosts and models installed on that host are callable through the bridge. No arbitrary URLs, no shell.

Example:

    curl -s -H 'Host: localhost' http://edgars-mac-mini.tail9ff217.ts.net:11434/api/generate \
      -d '{"model":"gemma4:12b","prompt":"Reply OK","stream":false,"think":false}'

---

## 3. MCP bridge architecture

1. **Bridge process.** Mac Mini launchd job com.gbotar0.wf-mcp runs \`<repo>/lib/wf/.venv/bin/python <repo>/lib/wf/mcp_http.py\` on 127.0.0.1:8787, with RunAtLoad + KeepAlive. Log: ~/.gbotar0-launchd/wf-mcp.log.
2. **Publication.** Existing tailscale serve mapping on the Mini:
   - \`https://edgars-mac-mini.tail9ff217.ts.net/mcp\`: Relay tools (narrow).
   - \`https://edgars-mac-mini.tail9ff217.ts.net/bridge/mcp\`: bridge tools, including the model calls.
3. **Model tools** \`models_list\` and \`model_generate\` live on **/bridge/mcp only**, never on Relay's /mcp. bridge_status flags RELAY_WIDENED if bridge tools appear on /mcp.
4. **Auth.** Bearer token in state/wf/mcp.bearer (mode 600). Never print, paste or commit it.
5. **Registry.** config/model-mesh.hosts.json holds hosts, URLs, Host header, enabled flag and preferred model. Edit the registry, not code. The box is listed with enabled=false (reference only).
6. **Bring-up (on the Mini, in the repo).**
   - \`bin/bridge-up --check\` (same as \`gbotar0 bridge up --check\`): read-only status.
   - \`bin/bridge-up\`: check and repair. \`bin/bridge-up --reload\`: also restart the launchd job.
7. **Coordinator and workers.** The Studio llama3.3:70b is the **coordinator**. Qwen, Gemma and Bonsai are **workers**. In the coordination loop (com.gbotar0.llm-coord, Studio), the 70B plans and summarizes; Mini gemma4:12b (anomaly summarizer), Mini qwen2.5-coder:7b (log reviewer), Air bonsai-2:9b (Air status checker) and box qwen2.5-3b-hf (grader/digest) do the work. The box worker pulls jobs from the Studio (100.82.160.85:8795). The loop is read-only: it flags anomalies and never acts on them.
8. Verified 2026-12-16 about 7:56 AM ET through the public bridge URL (per SOP-model-mesh-bridge): mini gemma4:12b 1.3 s, air bonsai-2:9b 1.5 s, studio llama3.3:70b 1.8 s warm. Mesh run 3 (about 8:16 AM ET) passed on all six models. Public /bridge/health returned 200 at about 8:31 AM ET.

---

## 4. Deduplication: which models live where, and why

| Model | Host | Reason |
|---|---|---|
| llama3.3:70b, llama3.3:70b-32k | Mac Studio only | The Studio is the only host with the RAM for the 70B. It is the coordinator. |
| papa-sancho-abuelito-edgar (:latest, :20261209 backup tag) | Mac Studio | Edgar's custom model; kept with its backup tag. |
| gemma4:12b, qwen2.5-coder:7b | Mac Mini | The Mini's default and coding workers, next to the bridge. |
| bonsai-2:9b, qwen2.5:3b (backup) | MacBook Air | The Air's worker and its backup (after the approved 08:09 cleanup). |
| 8 Qwen models, warm qwen2.5-3b-hf | Box | The box is the caller and Qwen worker. |
| The Studio's 12 smaller models | Deleted | Deleted on Edgar's approval (2026-12-16), so small models are not duplicated on the Studio. |
| llama2:7b-chat-q4_K_M (Q4 7B Llama) | Nowhere (deleted) | Deleted from the Studio on 2026-12-15 at 8:28 PM ET, so no host runs it and bin/q7 has no model until Edgar says to reinstall. If reinstalled, it goes **only on the Mac Studio, never on the box, Mini or Air** (order of 2026-12-15 8:06 PM ET). |

Rules: do not copy a model to a second host without Edgar's approval. Do not delete any model without Edgar's explicit word.

---

## 5. Automatic startup on every restart

> If docs/SOP-mesh-restart.md exists, it is the detailed reference for this section. At 8:30 AM ET 2026-12-16 it was not yet in GbotAR0 main. The summary below comes from the boot artifacts staged on the box (/workspace/mesh-restart/repo/boot) and on the Studio (~/relay-work/boot).

| Component | Macs (Studio, Mini, Air) | Box |
|---|---|---|
| Ollama as a service | Studio: dev.agng.studio.ollama. Mini: Homebrew ollama. Air: com.gbotar0.ollama-host-env. Exact start-at-boot behavior per host: see SOP-mesh-restart.md (not verified here). | No systemd/cron. A guarded ~/.bashrc hook starts it on the first shell that reads ~/.bashrc after a restart. Do not remove the hook guards. |
| Model warm-load and keep-alive | ~/relay-work/boot/bin/ollama-warm via LaunchAgent com.gbotar0.ollama-warm (RunAtLoad + StartInterval 600): waits for Ollama, then loads each key model with keep_alive -1 and think:false. | box-boot-ensure.sh re-warms qwen2.5-3b-hf:latest with keep_alive -1 every 10 minutes. |
| Log-follower terminal on the desktop | ~/relay-work/boot/bin/ollama-logterm via LaunchAgent com.gbotar0.ollama-logterm (RunAtLoad, Aqua session): opens one Terminal window following the host's Ollama log, and skips if one is already running. | box-boot-ensure.sh opens the "ollama log" xfce4-terminal once per boot. |
| Coordination loop | Studio LaunchAgent com.gbotar0.llm-coord (RunAtLoad + KeepAlive). On start it waits up to 15 min for the Studio Ollama and the bridge before cycle 1. | /workspace/llm-coord/box_worker.py |
| Bridge and Tailscale mesh | Mini com.gbotar0.wf-mcp (RunAtLoad + KeepAlive). Tailscale must come up under the DELACRUZ identity; if not, report to Edgar. | Box calls the public bridge URL. |
| Steering dashboard | com.gbotar0.llm-dashboard on the Studio (§7). Boot behavior not verified. | Box logging proxy 127.0.0.1:11435 (llm-proxy-autostart.sh). |

Observed after the Studio restart (about 8:30 AM ET): Studio up about 3 minutes; launchctl listed com.gbotar0.llm-coord, com.gbotar0.ollama-warm and com.gbotar0.ollama-logterm loaded (warm and logterm showed last exit 0, no pid, which is normal for interval/one-shot jobs), and dev.agng.studio.ollama running. Whether the boot agents existed before the 8:26 AM restart was not verified.

### 5.1 Post-restart verification procedure

1. On each host run \`mesh-boot-check\` (staged at ~/relay-work/boot/bin/mesh-boot-check on the Studio; read-only GREEN/RED table). Exit code = number of RED rows.
2. On the Mini run \`bin/bridge-up --check\`.
3. Check /api/ps on each host (with Host: localhost) for the warm models.
4. Report one short line per host; details in writing.

---

## 6. Abraham OpenAI key procedure

1. **Intake.** The key goes into the secure vault only, through the vault env_secret form. Never paste a key into chat, and never use a chat secret-request.
2. **Validate before any swap.**
   - Format: the value starts with \`sk-\`. (An earlier candidate failed with HTTP 401 because it was the wrong format.)
   - Live test: a request to the OpenAI API returns HTTP 200.
   - If either check fails, do not swap; report to Edgar.
3. **Back up before each write.** Copy the existing file to \`*.bak-YYYYMMDD\` (add a time suffix if one exists that day).
4. **Write.** Write \`~/.config/openai/api_key\` with mode 600 in a directory with mode 700, on all four hosts (box, Studio, Mini, Air).
5. **Verify by read-back.** Record length, prefix, first 8 hex characters of the SHA-256 (sha8) and a live API test. Never print the value.
6. **Record.** Commit and push the SOP/handoff update upstream (no secret in git).

Status on 2026-12-16: the validated key (164 characters, sk- prefix, live 200) was written at about 8:24 AM ET. Box: ~/.config/openai is 700 and api_key is 600, 164 bytes. Studio after restart: directory drwx------ and file -rw-------, 164 bytes. Mini and Air: reported OK in the 8:27 AM ET snapshot (not re-checked for this document).

**Honest limitation:** as of 2026-12-16, no tool reads ~/.config/openai/api_key yet. Codex auth.json is null, and the Studio .zshrc uses the environment variable. The file is stored, but nothing consumes it until a reader is wired up on Edgar's direction.

---

## 7. Steering dashboard

1. Location (as specified): ~/relay-work/llm-dashboard on the Mac Studio; LaunchAgent com.gbotar0.llm-dashboard; port 8790.
2. Purpose: **observation and control only**. It is not a chat interface.
3. **No chat UI. No Open WebUI.**
4. Control means the call registry's controls: cancel a running generation (closes the upstream connection so Ollama stops), and pause, which holds *new* requests for a host or host/model; a running generation keeps going until it ends or is cancelled (per llm_calls.py).
5. It reads the coordination loop's ~/relay-work/llm-coord/state/status.json and coord-YYYYMMDD.jsonl, and the bridge's llm-calls JSONL. Secrets are redacted in the call log.
6. Status at about 8:31 AM ET: ~/relay-work/llm-dashboard was not found on the Studio and port 8790 did not answer (locally or over the tailnet). Source files are staged on the box at /workspace/llm-dashboard/src. **Deployment and boot behavior of the dashboard are unverified.**

---

## 8. Standing rules folded in (Dec 9–16)

### 8.1 80/20 directives

- **2026-12-09:** 80% of effort is operations work that extends to AI work; the remaining 20% (the part that matters most) is creative research and development done with AI that benefits the app, and moves to local Ollama models on the Studio, Air, Mini and box whenever possible.
- **2026-12-15, 7:43 PM ET:** Relay delegates 80% of all work to the local Q4-quantized 7B Llama (llama2:7b-chat-q4_K_M) and personally steers the remaining 20% (directing, reviewing and synthesizing the 7B output).
- **2026-12-15, 8:28 PM ET:** that model was deleted from the Studio, so bin/q7 has no model until Edgar says to reinstall. Until then the 80/20 delegation to it cannot run.
- **2026-12-15, 8:06 PM ET:** if reinstalled, it is hosted only on the Mac Studio, never on the Mini, Air or box.

### 8.2 Stop-all-agents (2026-12-15, 4:23 PM ET)

A "stop all agents" order is bounded to Grok Bot agents, their subagents and routines. Never stop Studio Ollama, Codex, river/tmux, launchd jobs or other non-Grok Bot sessions on any host, and resume any such non-Grok Bot session that was closed.

### 8.3 Urgent relays (2026-12-15, 7:49 PM ET)

Every order a lane must act on (stop orders, assignments, anything actionable) goes out with the urgent wake flag (SendToAgent priority true). Verify within about two minutes, by reading the lane's transcript, that the lane acknowledged it; re-send once urgently; then report any lane still silent.

### 8.4 Voice-memo posting (2026-12-11)

1. Each platform resumes from the last memo that platform itself posted, not from a later memo reached elsewhere, so lagging platforms catch up. Lagging platforms reuse videos already created and posted elsewhere, with the transcription as the caption; platforms already caught up use the newly created videos. Nothing posts until Edgar explicitly says go.
2. Mute the source video's own audio so only the memo audio plays, and burn in captions of the memo's spoken words.
3. AI picks library footage that fits each memo thematically. Footage may be any non-sexual, non-nude video in Edgar's library (from 2026-12-11 3:43 PM ET). Keep cropping from the same fitting videos, continuing from unused segments.
4. Use each source only for the length the memo needs. Log exact start/end timestamps and the fraction used in data/footage-usage-log.jsonl. No reuse and no skips.
5. Exclusions: Edgar's son (mask Lionel as [child]), Samantha, Christine Stevens, Judge Tricia Dare and Joy Dominick.
6. Apple Podcasts gets every memo as video only through the Apple-only RSS feed, with memo 1 excluded.
7. Post voice memos to every social platform.

### 8.5 VM mirroring (2026-12-11)

1. The box VM mirrors the Mac Studio, Mac Mini and MacBook Air exactly (compressed if needed), essentials only, skipping the gallery (the hosts keep it), with Ollama on the VM.
2. Once mirrored, the folder is copied as a dated GbotAR0 relay snapshot and updates Edgar's AI Applications.
3. Canonical copies are on the Studio and the box, mirrored to the Mini and Air (2026-12-02 rule).
4. Status: the box mirror was left partial because the disk was nearly full.
5. Disk floors: Mini 5 GB; box 1.5 GB free on /workspace; Studio at least 20 GiB.
6. Never run recursive find/stat/du/rsync/grep/diff over iCloud Drive, ~/Library/Mobile Documents or "Desktop - Edgar's …" folders.

### 8.6 12-hour handoffs (2026-12-11)

Every bot's 12-hour handoffs are provided to GbotAR0 and committed as they are shared. Edgar said they will go public. Existing handoffs are under handoffs/ in GbotAR0.

### 8.7 Chrome on Edgar's desktop (2026-12-11)

Never type the destination URL directly (it triggers a passkey prompt). Open a new tab, choose the site from Chrome History, and sign in with the saved account from there.

### 8.8 Tailscale (2026-12-09)

See §2.1. DELACRUZ identity only.

---

## 9. Git rules for SOPs and handoffs

1. Write forward only. Back up before editing (\`*.bak-YYYYMMDD\`). Delete nothing unless Edgar says so explicitly.
2. Never force-push, reset, rebase, amend or use --no-verify.
3. If a push is rejected, run \`git pull --no-rebase\`, resolve forward, and push again.
4. Commit and push upstream whenever tokens are refreshed (2026-12-09).
5. SOPs are canonical in the GbotAR0 git tree and mirrored as handoffs to the edgars-ai-apps repo (on the Studio at ~/Desktop/"Desktop - Edgar's Mac Studio"/"Edgar's AI Apps"/, remote github.com/de0la0cruz/edgars-ai-apps). That repo has no docs/ or handoffs/ folder as of 2026-12-16; its SOPs sit at the repo root.
6. Stage only the intended paths (\`git add <path>\`), never \`git add -A\` in a shared tree.
7. Never touch Claude, AG_NG_HTTPS_TOKEN or AG_NG_GITHUB_TOKEN. Never change GitHub repo visibility; sensitive and court repos stay private and untouched. Redact secrets; never commit or print a bearer token or API key.

---

## 10. Verification checklist

| Check | Command (read-only) | Expected |
|---|---|---|
| Box Ollama | \`/home/box/.local/ollama/bin/ollama-autostart.sh status\`; \`curl -s http://127.0.0.1:11434/api/version\` | version 0.40.19 |
| Studio / Mini / Air Ollama | \`curl -s -H 'Host: localhost' http://<magicdns>:11434/api/tags\` and \`/api/ps\` | models per §2.2; warm models loaded |
| Bridge | \`curl -s https://edgars-mac-mini.tail9ff217.ts.net/bridge/health\`; on the Mini \`bin/bridge-up --check\` | 200; RESULT OK |
| Model tools | MCP tools/call models_list on /bridge/mcp with the bearer | hosts ONLINE; model tools not on /mcp |
| Boot | \`mesh-boot-check\` | all GREEN |
| Coordination loop | ~/relay-work/llm-coord/state/status.json on the Studio | recent \`updated\`, cycles advancing |
| Dashboard | \`curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8790/\` on the Studio | 200 once deployed (not answering at 8:31 AM ET) |
| Key file | \`stat\` mode and size; sha8; live test | 600 file, 700 dir, 164 bytes, 200 |
| Disk | \`df -h\` | above the floors in §8.5 |

---

## 11. Rollback

1. Nothing is deleted. Every edited file keeps a \`*.bak-YYYYMMDD\` copy.
2. Config or key rollback: copy the backup back over the live file (after backing up the current one), restore modes (600/700), and verify by read-back without printing secrets.
3. Git rollback: never reset or force-push. Revert forward with a new commit (\`git revert <sha>\`) or restore the file from its backup and commit it.
4. launchd rollback: restore the plist's \`.bak\` copy and reload the job, only on Edgar's direction.
5. Tailscale serve/funnel is never changed by this SOP, so it has no rollback here; report problems to Edgar.

---

## 12. Unverified items

- docs/SOP-mesh-restart.md did not exist in GbotAR0 main at 8:30 AM ET; its content was not reviewed.
- Steering dashboard deployment, path and boot behavior (§7).
- Per-host Ollama start-at-boot mechanism on the Mini and Air.
- Mini and Air key file modes after the swap (taken from the 8:27 AM ET snapshot).
- Exact time of the deletion of the Studio's 12 smaller models (stated as approved by Edgar on 2026-12-16).

---

## 13. Change log

| Date | Change | By |
|---|---|---|
| 2026-12-16 | Initial canonical master SOP written from the 8:29 AM ET voice call and the 8:29 AM ET scope expansion; folds in standing rules dated 2026-12-02 to 2026-12-16. Document-only; no host changes. Grounded in docs/SOP-model-mesh-bridge.md and config/model-mesh.hosts.json at GbotAR0 main f99194fba. | Relay (GbotAR0) |
