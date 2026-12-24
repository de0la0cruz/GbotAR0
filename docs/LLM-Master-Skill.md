# LLM Master Skill

**When to use:** when any AI operator agent acting for Edgar de la Cruz needs to install or configure Ollama models on one of his hosts, connect hosts over Tailscale or the Mini MCP bridge, sync or deduplicate models, open Ollama log-follower terminals, build, launch or check the steering dashboard, run or resume the coordination loop, validate or swap the Abraham OpenAI key, or check or repair restart automation after a boot.

| Field | Value |
|---|---|
| File | LLM-Master-Skill.md |
| Audience | **Any AI operator agent acting for Edgar**: Grok, Claude, Meta AI, Codex, a local model, or a future agent. It is maintained by GbotAR0 (Relay), but nothing in it depends on one agent's tools. |
| Owner | Edgar de la Cruz |
| Effective | 2026-12-16 (America/Detroit, ET) |
| Locations | edgars-ai-apps (Studio): docs/LLM-Master-Skill.md · GbotAR0 mirror: docs/LLM-Master-Skill.md · box copy: /workspace/sop-mesh-master/LLM-Master-Skill.md |
| Companions | docs/SOP-model-mesh-master.md (master SOP, GbotAR0 b533b24 / edgars-ai-apps 099c2e9), docs/SOP-mesh-restart.md (GbotAR0 871db41, c7548b3 / edgars-ai-apps 42a3116), docs/SOP-model-mesh-bridge.md, tools/llm-coord/README.md (GbotAR0 1353baa) |
| Mode | Documentation. Writing the first version changed no host. Later revisions record host changes that Edgar approved separately (see §14). |
| Verification basis | Read-only inspection of the companion files and live read-only state, first at about 8:42–8:45 AM ET on 2026-12-16, then after the approved changes at about 8:53–8:58 AM ET. Facts that could not be confirmed are marked **unverified**; open items for a new cloud host are marked **to confirm**. |

---

## 0. How to run this as an AI agent

### 0.1 Who this is for
Any AI agent that Edgar asks to operate his local LLM mesh. The agent may be running on one of the Macs, on a cloud VM, or somewhere else. The three Macs are fixed and described exactly in §2. The cloud or agent workspace is a **swappable role** described in §3.

### 0.2 Terms
| Term | Meaning |
|---|---|
| Host | One machine that runs (or calls) Ollama: Mac Studio, Mac Mini, MacBook Air, or the current cloud agent host. |
| Tailnet | Edgar's private Tailscale network, TAILNET_NAME, signed in under the **DELACRUZ** identity. Hosts reach each other by MagicDNS name. |
| Address placeholders | Names such as STUDIO_TAILSCALE_IP or MINI_TAILNET_NAME stand for real addresses. Each machine keeps them in `state/private-addresses.env` in its GbotAR0 folder, which git ignores, or in `~/.gbotar0/private-addresses.env` where it has no GbotAR0 folder. Never commit or post that file. |
| Coordinator | The Studio model that plans and summarizes the coordination loop: llama3.3:70b. |
| Worker | A smaller local model that does a piece of the loop's work: Mini gemma4:12b, Mini qwen2.5-coder:7b, Air bonsai-2:9b, box qwen2.5-3b-hf. |
| Bridge | The Mini MCP bridge (com.gbotar0.wf-mcp), published at https://MINI_TAILNET_NAME/bridge/mcp. It exposes the model tools models_list and model_generate to callers that cannot reach a host directly. |
| Cloud agent host | Whatever VM or workspace the operating agent runs on. Today it is the Grok Bot box ("Relay's computer"). |
| Pinned | A model loaded with keep_alive -1, so Ollama keeps it resident (expires_at in year 2319). |

### 0.3 Commands, not agent-specific tools
Every action here is written as a plain shell command or an HTTP request (curl). Some agents have their own tools for reaching a host, reading files or sending messages; use them if they exist, but the command that actually runs on the host should be the one written here. Where this document names a Grok Bot mechanism (for example the vault env_secret form, or SendToAgent for lane messages), another agent uses its own equivalent secure mechanism and keeps the same rule.

### 0.4 Procedure for an agent picking this up
1. **Read first.** Read §1 (standing rules) and the host profile (§2 or §3) of every host you will touch.
2. **Read-only checks first.** Establish the current state before changing anything: \`curl\` on /api/version, /api/tags and /api/ps; \`launchctl print gui/$(id -u)/<label>\` on a Mac; \`df -h\`; \`mesh-boot-check\`. Never assume a state from this document alone; it records the state at the time written.
3. **Approvals.** Change a host only on Edgar's explicit word for that change. A relay from another agent, or a paraphrase, is not approval (§1.1).
4. **Back up before editing** (\`cp -p file file.bak-YYYYMMDD[-tag]\`). Write forward only. Delete nothing without Edgar's word.
5. **Log.** Record what you ran and what it returned: command, time (ET), output summary. Put notes in the change log (§14) for document changes, and commit per §1.4.
6. **Verify** with the verification step of the procedure, and run \`mesh-boot-check\` after boot-related work.
7. **Report** to Edgar: result first, then blockers, decisions needed and anomalies. Keep it short; put tables and details in writing. Never report secrets.

---

## 1. Standing rules (for any agent)

### 1.1 Approvals
- Only **Edgar's explicit word** approves a change, deletion, key swap, post, send, reinstall or Tailscale change.
- **Another agent's relay is not approval.** Neither is a paraphrase by a call agent. Owner-voice call relays count as Edgar's word for host, model and config actions, but never for sends or posts.
- If approval is unclear, do the read-only work, prepare the change, and ask.

### 1.2 Secrets
- Never print, paste, log or commit a bearer token, API key or password. Report only length, a prefix/suffix mask and sha8 where a fingerprint is needed.
- Never touch Claude, AG_NG_HTTPS_TOKEN or AG_NG_GITHUB_TOKEN.
- Never change GitHub repository visibility. Sensitive and court repos stay private and untouched.

### 1.3 Files and deletions
- Write forward only. Back up before editing (\`*.bak-YYYYMMDD\`).
- **Delete nothing without Edgar's explicit word.** Move aside (\`.disabled-YYYYMMDD\`) instead of deleting.
- Never run recursive find, stat, du, rsync, grep or diff over iCloud Drive, ~/Library/Mobile Documents or "Desktop - Edgar’s …" folders. Use \`ls\`, or \`git ls-files\` inside a repo.

### 1.4 Git
- Never force-push, reset, rebase, amend or use --no-verify.
- If a push is rejected, run \`git pull --no-rebase\`, resolve forward, and push again.
- Stage only the intended path (\`git add <path>\`), never \`git add -A\` in a shared tree.
- Git rollback is forward: \`git revert <sha>\` or restore from the backup and commit.
- Commit and push upstream whenever tokens are refreshed (2026-12-09).
- Mesh and bridge SOPs are canonical in the GbotAR0 git tree and mirrored to edgars-ai-apps. In edgars-ai-apps the SOPs sit in docs/, which is ignored by its top-level \`/*\` .gitignore rule, so a new file there needs \`git add -f <path>\`.

### 1.5 Tailscale identity
- Use only the existing **DELACRUZ** Tailscale identity (signed in on the Mac Studio).
- Never create new Tailscale accounts, auth keys or logins. Never re-authenticate. If Tailscale is down or signed out, report it to Edgar.
- Never change \`tailscale serve\` or \`funnel\`. Never run \`mcp_ctl start\`.

### 1.6 Stop orders
- A "stop all agents" order is bounded to the **agent's own family of sessions**: for Grok Bot, its agents, subagents and routines. Never kill other sessions: Studio Ollama, Codex, river/tmux, launchd jobs, or another agent's sessions. Resume any non-family session that was closed by mistake.

### 1.7 Lane messages (Grok Bot lanes)
- Every order a lane must act on goes out with the urgent wake flag (SendToAgent priority true). Verify within about two minutes, by reading the lane's transcript, that the lane acknowledged it; re-send once urgently; then report any lane still silent. Another agent uses its own urgent-delivery mechanism and the same verify step.

### 1.8 Other standing rules carried from the master SOP
- 80/20: 80% operations, 20% creative R&D on local models (2026-12-09). The 2026-12-15 delegation of 80% to the Q4 7B Llama is a separate rule; see §1.9.
- Chrome on Edgar's desktop: never type the destination URL; open a new tab, choose the site from Chrome History, and sign in with the saved account.
- Disk floors: Mini 5 GB; box (cloud agent host) 1.5 GB free on /workspace; Studio at least 20 GiB.

### 1.9 80/20 local-model delegation (Edgar, 2026-12-15 7:43 PM ET)
- Rule: delegate 80% of all work to the local Q4-quantized 7B Llama (llama2:7b-chat-q4_K_M) on Edgar's hosts, through the `bin/q7` wrapper. The operator agent (currently Relay, GbotAR0) personally handles the other 20%: directing the work, reviewing the 7B's output and synthesizing the result.
- Scope: every task from 2026-12-15 7:43 PM ET on, including GitHub repo work, machine health checks and lane management.
- Host: the Mac Studio only (Edgar, 2026-12-15 8:06 PM ET). Never the Mini, Air or cloud agent host.
- Current state: **unavailable.** Edgar had the model deleted from the Studio on 2026-12-15 at 8:28 PM ET, so `bin/q7` has no model. Until Edgar says to reinstall it on the Studio, the operator agent does the work itself or uses the models already running (§4.3), and says so. Never substitute another model as "the 7B" or reinstall it without his word.
- This is separate from the 2026-12-09 80/20 split in §1.8 (80% operations, 20% creative R&D).

---

## 2. Fixed host profiles: the three Macs

### 2.1 Mac Studio — coordinator host
| Field | Value |
|---|---|
| MagicDNS / IP | STUDIO_TAILNET_NAME (STUDIO_TAILSCALE_IP) |
| Role | Coordinator host. Runs the coordinator model, the steering dashboard and the coordination loop. Holds the DELACRUZ Tailscale sign-in. |
| Ollama | **Ollama.app 0.40.22** (login item com.ollama.ollama, SMAppService), server at /Applications/Ollama.app/Contents/Resources/ollama, 127.0.0.1:11434. Decided by Edgar 2026-12-16 8:52 AM ET. |
| Retired | launchd dev.agng.studio.ollama (agng2 bundled ollama 0.40.13). Booted out and disabled at about 8:54 AM ET; its plist is kept, with backup ~/Library/LaunchAgents/dev.agng.studio.ollama.plist.bak-20261216-app. |
| Model folder | "/Users/edgardelacruz/Library/Application Support/agng2 Studio/ollama/models" (the agng2 folder, unchanged). Set in Ollama.app's own model-location setting (db.sqlite settings.models) and in OLLAMA_MODELS. |
| Ollama env | OLLAMA_HOST=127.0.0.1:11434, OLLAMA_MAX_LOADED_MODELS=1, OLLAMA_NUM_PARALLEL=1, set by launchctl setenv and re-applied at login by com.gbotar0.ollama-app-env. Ollama.app "Expose Ollama to the network" is **off** (settings.expose=0), so it binds 127.0.0.1 only. |
| Log path | ~/.ollama/logs/server.log (app log: ~/.ollama/logs/app.log). The old service logs "~/Library/Application Support/agng2 Studio/ollama/logs/stderr.log" and stdout.log are no longer written by the server. |
| launchd jobs | com.ollama.ollama (app login item), com.gbotar0.ollama-app-env, com.gbotar0.ollama-warm (pins llama3.3:70b, every 600 s), com.gbotar0.ollama-logterm, com.gbotar0.llm-dashboard (8797), com.gbotar0.llm-coord (PAUSE-gated). Also present: dev.agng.studio.ollama-bridge (not modified). |
| Models | llama3.3:70b (coordinator, pinned), llama3.3:70b-32k, papa-sancho-abuelito-edgar:latest and :20261209 (held). |
| Memory | 96 GiB (103.1 GB). GPU working set about 83.5 GB (§4.6). |
| Disk floor | at least 20 GiB free (171 GiB free at about 8:43 AM ET) |
| Verify | \`curl -s -H 'Host: localhost' http://127.0.0.1:11434/api/version\`; \`.../api/tags\`; \`.../api/ps\`; \`lsof -nP -iTCP:11434 -sTCP:LISTEN\`; \`curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8797/\`; \`~/relay-work/boot/bin/mesh-boot-check\` |

### 2.2 Mac Mini — bridge host
| Field | Value |
|---|---|
| MagicDNS / IP | MINI_TAILNET_NAME (MINI_TAILSCALE_IP per SOP-mesh-restart) |
| Role | Bridge host: MCP bridge for model calls; worker host. |
| Ollama | Homebrew ollama (sh.brew.ollama, 0.33.0 per SOP-mesh-restart and mesh-boot-check), 127.0.0.1:11434; tailnet TCP 11434 through the existing tailscale serve mapping. |
| Model folder | /Users/edgardelacruz/.ollama/models (launchctl getenv OLLAMA_MODELS on the Mini, about 8:58 AM ET) |
| Log path | /opt/homebrew/var/log/ollama.log |
| launchd jobs | sh.brew.ollama, com.gbotar0.wf-mcp (bridge, 127.0.0.1:8787), com.gbotar0.ollama-warm (pins gemma4:12b), com.gbotar0.ollama-logterm. Also present: local.edgar.ollama-tandem (not modified). |
| Models | gemma4:12b (pinned), qwen2.5-coder:7b (on demand only; evicted for memory if pinned). |
| Disk floor | 5 GB free (35 GiB free at about 8:58 AM ET) |
| Verify | \`curl -s -H 'Host: localhost' http://127.0.0.1:11434/api/tags\`; \`curl -s https://MINI_TAILNET_NAME/bridge/health\`; \`bin/bridge-up --check\` in the Mini GbotAR0 repo; \`~/relay-work/boot/bin/mesh-boot-check\` |

### 2.3 MacBook Air — worker host
| Field | Value |
|---|---|
| MagicDNS / IP | AIR_TAILNET_NAME (AIR_TAILSCALE_IP) |
| Role | Worker host. Final model targets: bonsai-2:9b plus qwen2.5:3b. |
| Ollama | Ollama.app (com.ollama.ollama, 0.40.22), *:11434 through com.gbotar0.ollama-host-env, which runs \`launchctl setenv OLLAMA_HOST 0.0.0.0:11434\` at login. |
| Model folder | /Users/edgardelacruz/.ollama/models (exists; default location, OLLAMA_MODELS not set) |
| Log path | ~/.ollama/logs/server.log |
| launchd jobs | com.ollama.ollama, com.gbotar0.ollama-host-env, com.gbotar0.ollama-warm (pins bonsai-2:9b), com.gbotar0.ollama-logterm. sh.brew.ollama.plist is also present on the Air (not modified; whether it is loaded was not checked). |
| Models | bonsai-2:9b (pinned), qwen2.5:3b (backup). |
| Disk floor | none set in the standing rules (24 GiB free at about 8:58 AM ET) |
| Verify | \`curl -s -H 'Host: localhost' http://127.0.0.1:11434/api/tags\`; \`lsof -nP -iTCP:11434 -sTCP:LISTEN\` shows *:11434; \`~/relay-work/boot/bin/mesh-boot-check\` |

---

## 3. Cloud agent host: a pluggable role

### 3.1 Template (fill in for whichever agent workspace is in use)
| Field | Value |
|---|---|
| Provider or agent | Grok Bot box / Claude / Meta / other |
| OS | |
| Tailnet access | direct Tailscale / through the Mini bridge https://MINI_TAILNET_NAME/bridge/mcp / none |
| Local Ollama | yes / no (version, binary path, bind address) |
| Model folder | |
| Log path | |
| Startup mechanism | systemd / bashrc hook / launch agent / none |
| Disk floor | |

### 3.2 Worked example: the current Grok Bot box ("Relay's computer")
| Field | Value |
|---|---|
| Provider or agent | Grok Bot box |
| OS | Linux; PID 1 is tini; no systemd, no cron; no xfce4-session, so XDG autostart is not honored |
| Tailnet access | No tailscale or ping binaries and no inbound tailnet address. It calls the public Mini bridge URL, calls the Studio by MagicDNS outbound (box worker pulls jobs from STUDIO_TAILNET_NAME:8795), and pushes its proxy state to the Studio dashboard. |
| Local Ollama | yes: v0.40.19 at /home/box/.local/ollama/bin/ollama, 127.0.0.1:11434; env ~/.config/ollama/env (OLLAMA_HOST=127.0.0.1:11434, OLLAMA_CONTEXT_LENGTH=32768) |
| Model folder | /home/box/.ollama/models |
| Log path | ~/.local/share/ollama/ollama-serve.log |
| Startup mechanism | Guarded ~/.bashrc hooks: "ollama-autostart" (lines 5–10) runs ~/.local/ollama/bin/ollama-autostart.sh ensure-quiet; "box-boot-ensure" (lines 11–16) runs ~/.local/ollama/bin/box-boot-ensure.sh daemon. Nothing runs until the first shell opens. |
| Models | 8 Qwen models: qwen2.5-3b-hf:latest (warm), qwen2.5:3b, qwen2.5-coder:7b, qwen2.5-coder:0.5b, qwen2.5:1.5b-instruct, qwen2.5:1.5b-instruct-registry, qwen2.5:0.5b, qwen2.5:0.5b-registry |
| Other services | Logging proxy ~/.local/llm-dashboard/box_llm_proxy.py on 127.0.0.1:11435; box worker /workspace/llm-coord/box_worker.py |
| Disk floor | 1.5 GB free on /workspace (14 GB free at about 8:58 AM ET) |
| Verify | \`~/.local/ollama/bin/ollama-autostart.sh status\`; \`curl -s http://127.0.0.1:11434/api/version\`; \`curl -s http://127.0.0.1:11435/_llm/health\`; \`~/.local/ollama/bin/box-boot-ensure.sh status\`; \`~/.local/ollama/bin/mesh-boot-check\` |

### 3.3 If a Claude-run or Meta-run VM takes the role
- Fill in §3.1 from what that VM actually shows; do not copy the box paths unless they exist there.
- Tailnet: if the VM cannot join the tailnet under the existing DELACRUZ identity, it must not create a new Tailscale account or key. Use the Mini bridge URL instead, if it can reach it (to confirm per VM).
- Local Ollama: optional. If present, record version, model folder, log path and startup mechanism. Never install llama2:7b-chat-q4_K_M there (§4.3).
- The coordination loop's box worker and the dashboard's box push are written for the current box paths; whether they can run unchanged on another VM is **to confirm**.
- Disk floor for a new VM: **to confirm** with Edgar.

---

## 4. Procedure 1: Install and configure Ollama models

### 4.1 Purpose
Keep each host's Ollama serving its assigned models, configured the same way every time, within each host's memory limits.

### 4.2 Prerequisites
Edgar's direction for any install, pull, copy or removal; disk space above the floors; on the Studio, know which process owns port 11434 (\`lsof -nP -iTCP:11434 -sTCP:LISTEN\`).

### 4.3 Model targets
| Host | Models | Role / note |
|---|---|---|
| Studio | llama3.3:70b | Coordinator, pinned by com.gbotar0.ollama-warm |
| Studio | llama3.3:70b-32k | Kept; not pinned |
| Studio | papa-sancho-abuelito-edgar:latest (+ :20261209 backup tag) | Held (8:35 AM ET decision: papa-sancho stays held, full 70B stays coordinator) |
| Mini | gemma4:12b | Pinned |
| Mini | qwen2.5-coder:7b | On demand only (c7548b3) |
| Air | bonsai-2:9b (pinned), qwen2.5:3b (backup) | |
| Cloud agent host (box) | 8 Qwen models (§3.2) | qwen2.5-3b-hf kept warm |
| Nowhere | llama2:7b-chat-q4_K_M (Q4 7B Llama) | Deleted from the Studio 2026-12-15 8:28 PM ET. May only ever be reinstalled on the Studio, and only on Edgar's word. **Never install it on the box, Mini or Air.** |

/api/tags at about 8:43 AM ET matched these targets on all four hosts; the Studio /api/tags after the Ollama.app switch (about 8:55 AM ET) still listed its four tags.

### 4.4 Host matrix
| Host | Install / configure |
|---|---|
| Studio | Ollama.app 0.40.22 serves from the agng2 model folder (§2.1). Configure through Ollama.app's model-location setting and the env from com.gbotar0.ollama-app-env. Pull with the app's bundled CLI /Applications/Ollama.app/Contents/Resources/ollama (path to confirm before use) or HTTP. Because MAX_LOADED_MODELS=1, loading another model evicts the 70B; the warm agent re-pins it within 10 minutes. |
| Mini | Homebrew ollama; models in ~/.ollama/models. |
| Air | Ollama.app; models in ~/.ollama/models; OLLAMA_HOST from com.gbotar0.ollama-host-env. |
| Cloud agent host (box) | ~/.local/ollama/bin/ollama; start/check with \`~/.local/ollama/bin/ollama-autostart.sh [start|status|ensure-quiet]\` (idempotent, flock). Do not remove the ~/.bashrc hook guards. |

### 4.5 Steps (only on Edgar's direction)
1. Check disk and list models: \`curl -s -H 'Host: localhost' http://127.0.0.1:11434/api/tags\`.
2. Pull: \`<ollama binary> pull <model>\` on that host. Record name, digest and size.
3. Create a custom model from a Modelfile only with the Modelfile backed up in git first. The exact papa-sancho Modelfile procedure is **unverified** here.
4. Warm / pin: \`~/relay-work/boot/bin/ollama-warm --wait 600 <model>\` (Macs) or \`~/.local/ollama/bin/ollama-warm\` (box). It sends an empty prompt with keep_alive -1 and think:false and skips models already pinned.
5. Reasoning models (gemma4, papa-sancho, bonsai-2:9b): send \`"think": false\` (§5.4).

### 4.6 Studio memory math (96 GiB)
| Item | Value |
|---|---|
| Studio RAM | 103.1 GB = 96 GiB (hw.memsize 103079215104) |
| Metal GPU working set | about 83.5 GB (no wired-limit override; iogpu.wired_limit_mb = 0) |
| llama3.3:70b loaded, before the switch | 86.6 GB (/api/ps size 86.61 GB, context_length 131072, under dev.agng.studio.ollama) |
| llama3.3:70b loaded, after the switch | 47.81 GB, context_length 16384 (/api/ps at about 8:56 AM ET, under Ollama.app). Why the context differs from 131072 is **unverified**. |
| llama3.3:70b-32k loaded | 53.2 GB (53.21 GB seen at about 8:55 AM ET) |
| papa-sancho-abuelito-edgar loaded | 25.1 GB (18.56 GB on disk; context adds the rest) |
| One 7B, Q4, small context | about 5–6 GB (estimate, not measured) |

- Before the switch, the two 70Bs (86.6 + 53.2 GB) could not be loaded together.
- 32k + papa-sancho + a 7B ≈ 84 GB loaded, at or over the 83.5 GB GPU limit: does not fit as configured.
- The full 70B itself recommended option (c): 32k + papa-sancho + a 7B with shortened context windows, about 79 GB, with OLLAMA_MAX_LOADED_MODELS=3. **Not adopted unless Edgar says so.**
- The 83.5 GB, 53.2 GB and 25.1 GB figures come from the 8:37 AM ET measurement reported on the call.

### 4.7 Verification
\`/api/version\`, \`/api/tags\`, \`/api/ps\` (pinned models show expires_at in 2319); \`mesh-boot-check\`.

### 4.8 Rollback
Never delete a model without Edgar's explicit word. Restore a changed config or plist from its \`*.bak-YYYYMMDD\` copy, on Edgar's direction.

---

## 5. Procedure 2: Connect hosts over Tailscale and the Mini MCP bridge

### 5.1 Purpose
Let hosts and the bridge reach each other's Ollama servers safely over the existing tailnet.

### 5.2 Prerequisites
The rules in §1.5. If Tailscale is down, stop and report to Edgar.

### 5.3 Endpoints
- Ollama: http://STUDIO_TAILNET_NAME:11434, http://MINI_TAILNET_NAME:11434, http://AIR_TAILNET_NAME:11434.
- Bridge: com.gbotar0.wf-mcp on the Mini, 127.0.0.1:8787, published at https://MINI_TAILNET_NAME/bridge/mcp. Bearer in state/wf/mcp.bearer (mode 600). **Never print, paste or commit it.** Health: https://MINI_TAILNET_NAME/bridge/health. Model tools are on /bridge/mcp only.
- Bring-up (Mini repo): \`bin/bridge-up --check\` (read-only), \`bin/bridge-up\` (repair), \`bin/bridge-up --reload\`.

### 5.4 Call rules
1. **Always send \`Host: localhost\`** on cross-host Ollama calls; otherwise Ollama answers 403 when the Host header is the MagicDNS name.
2. **\`"think": false\`** for gemma4 and papa-sancho (and bonsai-2:9b, which returns no response field without it).
3. Only registered hosts and models installed on that host are callable through the bridge.

Example:

    curl -s -H 'Host: localhost' http://MINI_TAILNET_NAME:11434/api/generate \
      -d '{"model":"gemma4:12b","prompt":"Reply OK","stream":false,"think":false}'

### 5.5 Host matrix
| Host | How it connects |
|---|---|
| Studio | On the tailnet; reaches Mini and Air directly by MagicDNS with Host: localhost. Tailscale also listens on STUDIO_TAILSCALE_IP:11434 (seen at about 8:55 AM ET), which is why a server binding 0.0.0.0:11434 fails (§12). |
| Mini | On the tailnet; hosts the bridge and its serve mappings. |
| Air | On the tailnet; serves *:11434. |
| Cloud agent host (box) | No tailscale binary; uses the public bridge URL and outbound MagicDNS calls. A future cloud VM: see §3.3 (to confirm). |

### 5.6 Verification
Macs: \`tailscale status\` (or /Applications/Tailscale.app/Contents/MacOS/Tailscale status) lists peers; empty output means report to Edgar. \`curl -s -H 'Host: localhost' http://<magicdns>:11434/api/version\`. \`curl -s https://MINI_TAILNET_NAME/bridge/health\` returns \`"ok":true\`.

### 5.7 Rollback
None here: serve/funnel is never changed. Report problems to Edgar.

---

## 6. Procedure 3: Sync models across hosts, with deduplication

### 6.1 Purpose
Keep each model on the host that uses it, without duplicates, accidental copies or deletions.

### 6.2 Prerequisites and rules
Back up before editing; write forward only; delete nothing without Edgar's explicit word; no copy to a second host without Edgar's approval; disk floors (§1.8); no recursive scans of iCloud or "Desktop - Edgar’s …" folders; the Q4 7B Llama is never synced to the box, Mini or Air.

### 6.3 Steps
1. Inventory each host: \`curl -s -H 'Host: localhost' http://<host>:11434/api/tags\`; record name, digest and size.
2. Compare digests. Same digest means same weights.
3. Check the target against §4.3.
4. Check free space on the target.
5. Copy only on Edgar's direction, by pull on the target or by copying manifest and blobs. Exact copy procedure per host: **unverified**. Back up the target manifest first.
6. Re-inventory and record.

### 6.4 Host matrix and digests (first 12 hex characters, about 8:43 AM ET)
| Model | Digest | Size on disk | Studio | Mini | Air | Cloud agent host (box) |
|---|---|---|---|---|---|---|
| llama3.3:70b | a6eb4748fd29 | 42.52 GB | yes | | | |
| llama3.3:70b-32k | 35adb000bad9 | 42.52 GB | yes (same digest as llama3.3:70b) | | | |
| papa-sancho-abuelito-edgar:latest | 58a9946c52a6 | 18.56 GB | yes | | | |
| papa-sancho-abuelito-edgar:20261209 | eecd688f0882 | 18.56 GB | yes | | | |
| gemma4:12b | 6114515d63c1 | 8.02 GB | | yes | | |
| qwen2.5-coder:7b | dae161e27b0e | 4.68 GB | | yes | | yes |
| bonsai-2:9b | c8b5462f8688 | 3.18 GB | | | yes | |
| qwen2.5:3b | 357c53fb659c | 1.93 GB | | | yes | yes |
| qwen2.5-3b-hf:latest | 86831d7932df | 2.10 GB | | | | yes |

qwen2.5-coder:7b (Mini and box) and qwen2.5:3b (Air and box) are known cross-host duplicates; they stay unless Edgar decides otherwise.

### 6.5 Verification
Inventory matches §4.3; disk floors respected.

### 6.6 Rollback
Restore manifests from backups. Never delete to undo a copy; report to Edgar.

---

## 7. Procedure 4: Open Ollama log-follower terminals

### 7.1 Purpose
Keep one visible terminal on each desktop following that host's Ollama log.

### 7.2 Prerequisites
A logged-in graphical session (Aqua on the Macs; X display :2, fallback :1, on the box).

### 7.3 Host matrix
| Host | Mechanism | Follows |
|---|---|---|
| Studio | com.gbotar0.ollama-logterm (RunAtLoad, Aqua) → ~/relay-work/boot/bin/ollama-logterm | ~/.ollama/logs/server.log (since about 8:56 AM ET; backup of the plist: ~/Library/LaunchAgents/com.gbotar0.ollama-logterm.plist.bak-20261216-app). Previously the agng2 stderr.log and stdout.log. |
| Mini | com.gbotar0.ollama-logterm | /opt/homebrew/var/log/ollama.log |
| Air | com.gbotar0.ollama-logterm | ~/.ollama/logs/server.log |
| Cloud agent host (box) | ~/.bashrc hook box-boot-ensure → box-boot-ensure.sh daemon → xfce4-terminal "ollama log" | ~/.local/share/ollama/ollama-serve.log |

ollama-logterm waits 25 s, skips if \`tail -n 20 -F <log>\` already runs, otherwise writes ~/relay-work/boot/ollama-log.command and opens it with \`open -a Terminal\`. Log: ~/relay-work/boot/logs/ollama-logterm.log.

### 7.4 Steps (on Edgar's direction)
Macs: \`launchctl kickstart gui/$(id -u)/com.gbotar0.ollama-logterm\`. Box: \`~/.local/ollama/bin/box-boot-ensure.sh once\`.

### 7.5 Verification
mesh-boot-check row "log terminal (tail -F)" GREEN (Studio pattern updated to ~/.ollama/logs/server.log); box \`box-boot-ensure.sh status\`.

### 7.6 Rollback
Close the window by hand. To stop reopening: \`launchctl bootout gui/$(id -u)/com.gbotar0.ollama-logterm\` and move the plist aside as \`.disabled-YYYYMMDD\`, only on Edgar's direction. To return the Studio to the old logs, restore the plist backup and reload the agent.

---

## 8. Procedure 5: Build and launch the steering dashboard

### 8.1 Purpose
One place to observe and control the mesh. **Observe and control only. No chat UI. No Open WebUI.**

### 8.2 Components
- Studio: ~/relay-work/llm-dashboard/ (dashboard.py, index.html, README-for-dashboard.md, logs/dashboard.log, secrets/dash.token mode 600).
- launchd com.gbotar0.llm-dashboard: RunAtLoad + KeepAlive; LLM_DASH_PORT=8797; LLM_DASH_BINDS=127.0.0.1,STUDIO_TAILSCALE_IP.
- URL: http://STUDIO_TAILNET_NAME:8797/ (also 127.0.0.1:8797 and STUDIO_TAILSCALE_IP:8797).
- Mini bridge routes: GET /bridge/llm/state and POST /bridge/llm/control (dash token).
- Box logging proxy: ~/.local/llm-dashboard/box_llm_proxy.py on 127.0.0.1:11435, started by ~/.local/ollama/bin/llm-proxy-autostart.sh; logs ~/.local/share/llm-dashboard/llm-calls-YYYYMMDD.jsonl (secrets redacted). It pushes state to POST /api/push/box every 2 s and receives box control commands in the reply.
- Dashboard endpoints: GET / and /api/state, GET /healthz, POST /api/control (header X-Dash: 1), POST /api/push/box and /api/push/box-results (bearer dash token). Controls: cancel, pause, resume, redirect, unload.

### 8.3 Host matrix
| Host | Part |
|---|---|
| Studio | Dashboard server and UI, port 8797 |
| Mini | /bridge/llm/state and /bridge/llm/control |
| Air | Observed only (Ollama /api/version and /api/ps over the tailnet) |
| Cloud agent host (box) | Logging proxy 127.0.0.1:11435, pushes to the dashboard |

### 8.4 Steps (on Edgar's direction)
1. Back up any file to be edited.
2. \`launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.gbotar0.llm-dashboard.plist\`.
3. Box proxy: \`~/.local/ollama/bin/llm-proxy-autostart.sh\`.

### 8.5 Verification
\`curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8797/\` → 200; \`/healthz\` → ok. Box: \`curl -s http://127.0.0.1:11435/_llm/health\`. mesh-boot-check on the Studio now checks port 8797 (fixed about 8:53 AM ET).

### 8.6 Rollback
\`launchctl bootout gui/$(id -u)/com.gbotar0.llm-dashboard\`; restore files from \`*.bak-YYYYMMDD\`. Only on Edgar's direction.

---

## 9. Procedure 6: Coordination loop (70B coordinator, local workers)

### 9.1 Purpose
An always-on, read-only loop in which the Studio llama3.3:70b plans and summarizes and the worker models do the work. It flags anomalies and never acts on them.

### 9.2 Components
| Role | Host | Model |
|---|---|---|
| Coordinator | Studio | llama3.3:70b |
| Worker: anomaly summarizer | Mini | gemma4:12b |
| Worker: log reviewer | Mini | qwen2.5-coder:7b |
| Worker: Air status checker | Air | bonsai-2:9b |
| Worker: grader / digest | Cloud agent host (box) | qwen2.5-3b-hf:latest via /workspace/llm-coord/box_worker.py (pulls jobs from the Studio at :8795) |

- Daemon: ~/relay-work/llm-coord/bin/llm_coord.py (same as GbotAR0 tools/llm-coord/llm_coord.py), launchd com.gbotar0.llm-coord (RunAtLoad, KeepAlive).
- Cycle every 300 s: health → 70B plan → workers in parallel → 70B summary → keep-alive re-warm. On start it waits up to 15 min for the Studio Ollama and the bridge.
- **PAUSE file** ~/relay-work/llm-coord/PAUSE holds the loop; the daemon checks every 30 s.
- Logs: ~/relay-work/llm-coord/state/coord-YYYYMMDD.jsonl, state/status.json, logs/daemon.log. Queue: queue/*.json, results queue/done/.
- Secrets (600): ~/relay-work/llm-coord/secrets/bridge.bearer and coord.token; box /workspace/llm-coord/secrets/. Never print or commit.

### 9.3 Current state
Paused pending Edgar's go. At about 8:43 AM ET PAUSE existed (created 8:32 AM ET), com.gbotar0.llm-coord was not loaded and no llm_coord.py process ran; the box worker was not running (log ends 8:29 AM ET). Unchanged at about 8:57 AM ET (PAUSE present; checker shows llm-coord not loaded).

### 9.4 Resume (only when Edgar says go)
    # Studio
    rm ~/relay-work/llm-coord/PAUSE
    launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.gbotar0.llm-coord.plist
    # Cloud agent host (box)
    cd /workspace/llm-coord && setsid nohup python3 box_worker.py >/dev/null 2>&1 &

(\`rm\` here removes only the hold file, on Edgar's go.)

### 9.5 Pause / stop
Pause: \`touch ~/relay-work/llm-coord/PAUSE\`. Stop: \`launchctl bootout gui/$(id -u)/com.gbotar0.llm-coord\`; box worker: \`kill $(cat /workspace/llm-coord/box_worker.pid)\`.

### 9.6 Verification
status.json has a recent \`updated\` and advancing \`cycle\`; coord-YYYYMMDD.jsonl shows cycle_end; mesh-boot-check "coord heartbeat" GREEN. While paused or unloaded, a stale heartbeat and the llm-coord RED row are expected.

### 9.7 Token metering (gap)
- Ollama responses carry prompt_eval_count and eval_count.
- The loop does **not** record them: llm_coord.py has no reference to eval_count, and none of the 22 lines in state/coord-20261216.jsonl has a token field (job records hold latency_s only).
- The box logging proxy records token counts for calls through it: llm-calls-20261216.jsonl had 75 lines, \`tokens\` on 71 and \`eval_tokens\` (from eval_count) on its 4 "end" events; prompt_eval_count was not present.
- The Mini bridge log state/wf/llm-calls-YYYYMMDD.jsonl was not found in the Mini repo's state/wf/ at about 8:43 AM ET: **unverified**.
- No baseline of prior OpenAI API usage (RA1 key era) was found.

### 9.8 Rollback
Recreate PAUSE to hold the loop; bootout to stop it. Restore llm_coord.py from backup if edited.

---

## 10. Procedure 7: Abraham-style key validation and swap

### 10.1 Purpose
Validate and install the OpenAI API key on all hosts without exposing it.

### 10.2 Prerequisites and rules
The key enters only through the secure vault (Grok Bot: the env_secret form, as \`$OPENAI_API_KEY\`; other agents: their own secure secret store). Never paste a key in chat. Never print the key: only length, prefix/suffix mask and sha8. Never touch Claude, AG_NG_HTTPS_TOKEN or AG_NG_GITHUB_TOKEN. Swaps write only live configs.

### 10.3 Steps (on Edgar's direction)
1. **Validate** with an OpenAI models-list call (GET https://api.openai.com/v1/models) using the environment variable, without echoing it. Expect HTTP 200 and an \`sk-\` prefix. If it fails, do not swap; report.
2. **Fingerprint**: length, masked prefix/suffix, sha8.
3. **Back up**: \`cp -p ~/.config/openai/api_key ~/.config/openai/api_key.bak-YYYYMMDD\`.
4. **Write** \`~/.config/openai/api_key\` from the vault variable, mode 600, directory 700.
5. **Verify by read-back**: mode, size, length, mask, sha8, live models-list call.
6. **Record** without the secret; commit and push SOP/handoff updates.

### 10.4 Host matrix (read-only, about 8:43 AM ET)
| Host | ~/.config/openai | api_key |
|---|---|---|
| Studio | drwx------ | -rw-------, 164 bytes |
| Mini | drwx------ | -rw-------, 164 bytes |
| Air | drwx------ | -rw-------, 164 bytes |
| Cloud agent host (box) | 700 | 600, 164 bytes |

Limitation (SOP-model-mesh-master §6): no tool reads ~/.config/openai/api_key yet.

### 10.5 Rollback
Copy the backup over the live file, restore mode 600, verify by fingerprint.

---

## 11. Procedure 8: Restart automation

### 11.1 Purpose
After any reboot, the mesh returns with no manual steps.

### 11.2 Host matrix
**Studio** (after Edgar's 8:52 AM ET decision)
| Order | Agent | Does |
|---|---|---|
| 1 | com.gbotar0.ollama-app-env | RunAtLoad; launchctl setenv OLLAMA_MODELS (agng2 folder), OLLAMA_HOST=127.0.0.1:11434, OLLAMA_MAX_LOADED_MODELS=1, OLLAMA_NUM_PARALLEL=1 |
| 2 | com.ollama.ollama (Ollama.app login item) | Starts Ollama.app, which serves 127.0.0.1:11434 from the agng2 model folder |
| 3 | com.gbotar0.ollama-warm | RunAtLoad + every 600 s; pins llama3.3:70b |
| 4 | com.gbotar0.ollama-logterm | Opens the log terminal on ~/.ollama/logs/server.log |
| 5 | com.gbotar0.llm-dashboard | Port 8797 |
| 6 | com.gbotar0.llm-coord | Loop, held by PAUSE |
| retired | dev.agng.studio.ollama | Disabled; plist kept for rollback |

Whether com.gbotar0.ollama-app-env runs before Ollama.app at the next login is **unverified** until a reboot; the model folder is also stored in Ollama.app's own setting, which does not depend on login order.

**Mini:** sh.brew.ollama; com.gbotar0.wf-mcp; com.gbotar0.ollama-warm (gemma4:12b only); com.gbotar0.ollama-logterm.

**Air:** com.gbotar0.ollama-host-env; Ollama.app; com.gbotar0.ollama-warm (bonsai-2:9b); com.gbotar0.ollama-logterm.

**Cloud agent host (box):** ~/.bashrc hooks "ollama-autostart" and "box-boot-ensure". Since about 8:54 AM ET, box-boot-ensure.sh calls ~/.local/ollama/bin/llm-proxy-autostart.sh on every \`once\` pass (at daemon start and every 10 minutes), so the logging proxy comes back after a restart once the first shell opens. The call is guarded (\`[ -x ... ]\`) and the autostart script is idempotent (exits if 127.0.0.1:11435 answers, flock -n). Backup: ~/.local/ollama/bin/box-boot-ensure.sh.bak-20261216-proxy. Verified: after two \`box-boot-ensure.sh once\` runs, /_llm/health answered {"ok": true} and exactly one proxy process ran (same pid before and after). A real box restart was not tested.

### 11.3 Studio Ollama.app note
Until 8:52 AM ET, Ollama.app's login item competed with dev.agng.studio.ollama for port 11434. Edgar then decided that Ollama.app becomes the Studio's main Ollama server on the agng2 model folder and that dev.agng.studio.ollama is retired. Done at about 8:54–8:56 AM ET:
1. Backed up the service plist as *.bak-20261216-app and recorded its env: OLLAMA_HOST=127.0.0.1:11434, OLLAMA_MAX_LOADED_MODELS=1, OLLAMA_MODELS=agng2 folder, OLLAMA_NO_CLOUD=1, OLLAMA_NOPRUNE=1, OLLAMA_NUM_PARALLEL=1.
2. Set Ollama.app's model-location setting to the agng2 folder (it was ~/.ollama/models; db backed up as db.sqlite.bak-20261216-app), set the four env variables with launchctl setenv, and installed com.gbotar0.ollama-app-env.
3. Booted out and disabled dev.agng.studio.ollama; plist kept.
4. Quit and relaunched Ollama.app. \`osascript\` quit was refused ("User canceled"), so the app was stopped with SIGTERM. The first relaunch failed: the app tried 0.0.0.0:11434 and its log showed "bind: address already in use", because Tailscale listens on STUDIO_TAILSCALE_IP:11434 and its IPv6 tailnet address. The app's "Expose" setting was on (expose=1). It was turned off (expose=0) in the app's settings database, and the app was relaunched; it then bound 127.0.0.1:11434. Tailscale was not changed.
5. Verified: port 11434 owned by Ollama.app's server (pid 31203, version 0.40.22); /api/tags lists all four Studio tags; llama3.3:70b loaded and pinned (keep_alive -1); dashboard 8797 returned 200; log terminal moved to ~/.ollama/logs/server.log; mesh-boot-check updated and run (RED=2, both the paused loop).
- Note: right after the relaunch, llama3.3:70b-32k was briefly loaded by some local client (POST /api/generate at 8:55:28 AM ET, source not identified); the 70B was loaded and pinned again by about 8:55:42 AM ET.

### 11.4 Checker
\`~/relay-work/boot/bin/mesh-boot-check\` (Macs), \`~/.local/ollama/bin/mesh-boot-check\` (box), or \`bin/mesh-boot-check\` from GbotAR0. Exit code = RED rows.
- Dashboard port fixed from 8790 to 8797 (about 8:53 AM ET; backups *.bak-20261216-port).
- Studio rows updated for Ollama.app (about 8:57 AM ET; backups *.bak-20261216-app): agents checked are com.ollama.ollama, com.gbotar0.ollama-app-env, warm, logterm, llm-coord, dashboard; "port 11434 owner" is GREEN for Ollama.app and RED if the retired agng2 0.40.13 serves; log terminal pattern is ~/.ollama/logs/server.log.
- The box copy ~/.local/ollama/bin/mesh-boot-check still has the old 8790 check and old Studio expectations; it was not in the approved scope and was not changed.

### 11.5 Rollback of the Ollama.app switch (only on Edgar's direction)
1. Quit Ollama.app.
2. \`launchctl enable gui/$(id -u)/dev.agng.studio.ollama && launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/dev.agng.studio.ollama.plist\`.
3. Restore the logterm plist from its .bak-20261216-app and the checker from bin/mesh-boot-check.bak-20261216-app; reload logterm.
4. Optionally bootout com.gbotar0.ollama-app-env and restore the app settings from db.sqlite.bak-20261216-app (with the app quit).
5. Verify with §2.1 checks.

Other agents: per SOP-mesh-restart §9, bootout and move aside as \`.disabled-YYYYMMDD\`. Box: restore ~/.bashrc from ~/.bashrc.bak-20261216-boot, or box-boot-ensure.sh from its .bak-20261216-proxy.

---

## 12. Quick-start checklist
1. Read §0 and §1.
2. Identify your hosts: §2 for the Macs, §3 for the cloud agent host.
3. Run \`mesh-boot-check\` on each reachable host and save the output.
4. Check \`/api/tags\` and \`/api/ps\` per host (Host: localhost).
5. Check the bridge: \`curl -s https://MINI_TAILNET_NAME/bridge/health\`.
6. Check the dashboard on 8797.
7. Check the loop: PAUSE file and status.json (§9.3). Do not resume without Edgar's go.
8. Before any change: confirm Edgar's explicit approval, back up, then change, verify and log.
9. Commit and push document changes per §1.4.

## 13. Troubleshooting
| Symptom | Likely cause | What to do |
|---|---|---|
| Port 11434 conflict on the Studio | Two servers want 11434, or a server binds 0.0.0.0 while Tailscale listens on STUDIO_TAILSCALE_IP:11434 ("bind: address already in use") | \`lsof -nP -iTCP:11434 -sTCP:LISTEN\` and \`netstat -anv -p tcp\`. Ollama.app must bind 127.0.0.1 (Expose off). Never change Tailscale serve. The retired service must stay disabled unless Edgar says otherwise. |
| Empty replies | A reasoning model spent its output on thinking | Send \`"think": false\` (gemma4, papa-sancho, bonsai-2:9b). |
| HTTP 403 from Ollama over the tailnet | Host header is the MagicDNS name | Add \`-H 'Host: localhost'\`. |
| Out of memory, or the coordinator disappears | Studio MAX_LOADED_MODELS=1: loading the 32k or papa-sancho evicts the 70B | Check /api/ps. The warm agent re-pins the 70B within 10 min, or run \`~/relay-work/boot/bin/ollama-warm llama3.3:70b\`. Do not load papa-sancho (held). |
| Tailscale down or signed out | Identity or network problem | Report to Edgar. Never re-authenticate, never create keys. |
| Dashboard row RED in checker | Old checker on the box still checks 8790 | Use the Studio checker; check 8797 directly. |
| Loop heartbeat stale | Loop paused or not loaded (expected until Edgar's go) | Report; do not resume without Edgar's go. |
| Air reachable only locally | Ollama.app started before OLLAMA_HOST was set | Ask Edgar before quitting/reopening Ollama.app on the Air. |

---

## 14. Unverified items and change log

### 14.1 Unverified / to confirm
- Mini bridge llm-calls JSONL and its token fields (§9.7).
- Exact model copy procedure between hosts (§6.3) and the papa-sancho Modelfile procedure (§4.5).
- Studio GPU working set 83.5 GB and loaded sizes of the 32k and papa-sancho: from the 8:37 AM ET call measurement (§4.6).
- Why the 70B loads with context 16384 under Ollama.app (§4.6).
- Login order of com.gbotar0.ollama-app-env and Ollama.app at the next Studio login (§11.2).
- Mini tailnet IP and Mini Ollama version: from SOP-mesh-restart.
- For a Claude- or Meta-run VM: tailnet access, loop worker and dashboard push compatibility, disk floor (§3.3).

### 14.2 Change log
| Date | Change | By |
|---|---|---|
| 2026-12-16 | LLM Master Skill written (renamed from "SKILL-model-mesh-master" on Edgar's instruction). Documentation only; no host changes. | Relay (GbotAR0) |
| 2026-12-16 | Reviewed by Studio llama3.3:70b, 2026-12-16. Verdict NEEDS CHANGES, 10 findings; accepted: #7 (proxy restart, fixed) and #9 (checker port, fixed); the rest rejected or already covered (see review record LLM-Master-Skill.review-70b.md on the box). | Relay (GbotAR0) |
| 2026-12-16 | Approved fixes: mesh-boot-check dashboard port 8790 → 8797; box-boot-ensure.sh now starts the logging proxy. Removed the proxy "unverified" mark. | Relay (GbotAR0) |
| 2026-12-16 | Edgar 8:52 AM ET: Ollama.app is the Studio's main Ollama server on the agng2 model folder; dev.agng.studio.ollama retired. §2, §4, §7, §11 updated; checker and log terminal updated. | Relay (GbotAR0) |
| 2026-12-16 | Edgar 8:56 AM ET: restructured for any AI operator agent: agent-neutral front matter, fixed Mac host profiles, pluggable cloud agent host role, per-procedure host matrices, standing rules, quick start and troubleshooting. No facts dropped. | Relay (GbotAR0) |
| 2026-12-16 | Edgar 9:09 AM ET (call): added §1.9, the full 80/20 delegation rule to the Q4 7B Llama, with the operator steering 20%, scope, Studio-only host, and current unavailable state (deleted 2026-12-15 8:28 PM ET; `bin/q7` has no model). | Relay (GbotAR0) |
