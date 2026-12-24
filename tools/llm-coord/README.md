# llm-coord — always-on, read-only coordination loop for the local LLM mesh

Built 2026-12-16 for Edgar (Relay / GbotAR0). Runs on the **Mac Studio** under LaunchAgent `com.gbotar0.llm-coord`.

| Role | Host | Model | How it is called |
|---|---|---|---|
| COORDINATOR | Mac Studio | llama3.3:70b | Mini MCP bridge `model_generate` (host=studio); direct Ollama fallback |
| WORKER (anomaly summarizer) | Mac Mini | gemma4:12b | bridge (host=mini) |
| WORKER (log reviewer) | Mac Mini | qwen2.5-coder:7b | bridge (host=mini) |
| WORKER (Air status checker) | MacBook Air | bonsai-2:9b | bridge (host=air) |
| WORKER (grader / digest) | box | qwen2.5-3b-hf:latest | box worker **pulls** jobs from the Studio over tailnet HTTP (`box_worker.py`) |

## Cycle (every 300 s start-to-start; at least 60 s gap if a cycle overruns, never overlapping)
1. **Health** (plain code): each Mac Ollama `/api/version` latency + `/api/ps`, bridge `/bridge/health`, Studio disk / memory_pressure / load, box heartbeat (disk, mem, ps). Anomalies are *flagged* in status.json, never acted on.
2. **Plan**: the 70B reads the facts + queued tasks and returns JSON `{plan, jobs{gemma,coder,bonsai,boxqwen}, queue{task:worker}}`.
3. **Work**: the four workers run in parallel (each gets its instruction plus its data); queued tasks run too.
4. **Summary**: the 70B writes the cycle summary + `FLAGS:` line.
5. **Keep-alive**: re-warm every Mac model with `keep_alive: -1` (bridge calls reset it). The box worker warms its own model every 4 min.

On start (including after every reboot) it waits up to 15 min for the Studio Ollama and the bridge to answer before cycle 1. The box job server binds the Studio tailnet IP (STUDIO_TAILSCALE_IP:8795) and retries each cycle if Tailscale is late.

## Files (Studio: ~/relay-work/llm-coord/)
- `bin/llm_coord.py` — daemon (Python 3.9 stdlib, /usr/bin/python3). `config.json` (optional) overrides DEFAULT_CFG.
- `state/coord-YYYYMMDD.jsonl` — activity log, one JSON object per line, `kind` ∈ daemon_start, mesh_ready, cycle_start, health, plan, job, bridge_fallback, queue_done, warm, cycle_end, skip, error, log_cap_reached. Daily file, capped at 20 MB, files older than 14 days pruned.
- `state/status.json` — current status (atomic rewrite): `state`, `cycle`, `next_cycle_at`, `anomalies[]`, `current_plan`, `last_cycle{duration_s, plan, summary, workers{…}}`, `models{key:{host, model, role, loaded, current_job, last_job, last_result, last_ok, last_latency_s, via, ts}}`, `box_worker` (last heartbeat), `queue` counts.
- `state/llm-coord.pid` — flock'd pid file (a second copy exits immediately).
- `queue/` — drop one JSON task per file: `{"prompt": "...", "worker": "gemma|coder|bonsai|boxqwen|coordinator" (optional), "max_tokens": 400 (optional)}`. Up to 2 per cycle; result written to `queue/done/<same name>`.
- `PAUSE` — create this file to pause cycles; remove to resume.
- `secrets/` (600) — bridge bearer copy and box token. Never commit.
- `logs/daemon.log` — launchd stdout/stderr, truncated above 5 MB.

## Box side (/workspace/llm-coord/)
`box_worker.py` (flock'd `box_worker.pid`, log `box_worker.log` capped 2 MB). Uses the logging proxy 127.0.0.1:11435 when it answers, else Ollama 127.0.0.1:11434.

## Read-only guarantee
No deletes (other than its own old logs / working copies), no kills or restarts, no installs or pulls, no git, no messages. Network: the four Ollamas, the Mini bridge, and its own box job server only.

## Stop / start (Studio)
- Stop: `launchctl bootout gui/$(id -u)/com.gbotar0.llm-coord`
- Start: `launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.gbotar0.llm-coord.plist`
- Box worker stop: `kill $(cat /workspace/llm-coord/box_worker.pid)`
