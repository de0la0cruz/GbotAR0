# OLLAMA-TEST-2026-12-04

Studio Ollama 70B-class pull + email-calendar-ops play test.
All times are America/Detroit (ET, UTC-5). Write-forward only. No `.env`, `.credentials`, or tokens were read or changed.

## 1. Model pulled

| Field | Value |
|---|---|
| Name | `llama3.3:70b` (same digest as `llama3.3:latest` / `llama3.3:70b-instruct-q4_K_M`) |
| ID | `a6eb4748fd29` |
| Size on disk | 42 GB (`ollama list`) |
| Quant / params | Q4_K_M, 70.6B |
| Why this model | Strongest current ~70B-class general model on ollama.com that fits comfortably in 94 GB RAM. Default q4_K_M is ~43 GB weights. q5_K_M is 50 GB and q8_0 is 75 GB; those leave too little headroom once context is loaded. No 70B-class model was already installed (`ollama list` had 11 models, largest `qwen3-coder:30b` at 18 GB). |
| Pull command | `OLLAMA_HOST=127.0.0.1:11434 /usr/local/bin/ollama pull llama3.3:70b` |
| Pull started | Fri Dec 4, 2026, 2:21:15 PM ET |
| Pull finished | Fri Dec 4, 2026, 3:44:28 PM ET (`success` in pull log) |
| Elapsed | ~1 h 23 min (download ~12 MB/s typical; briefly dipped to ~3 MB/s mid-way) |
| Pull log | `~/Desktop/ollama-test-logs/pull-llama33-70b.log` |

## 2. Service status (already always-on; no new login item added)

Ollama was already installed and running as a background service. Nothing was deleted or replaced.

- **CLI:** `/usr/local/bin/ollama` — client 0.40.19, serving daemon on IPv4 `127.0.0.1:11434` is **0.40.13**
- **LaunchAgent (always-on at login):** `dev.agng.studio.ollama`
  - Plist: `~/Library/LaunchAgents/dev.agng.studio.ollama.plist`
  - `RunAtLoad = true`, `KeepAlive` (restart unless SuccessfulExit)
  - State at test time: **running** (PID 2604, `launchctl list` exit 0)
  - Program: `~/Desktop/agng2/agng2 Studio/runtime/studio-tools/ollama-0.40.13/ollama serve`
  - `OLLAMA_HOST=127.0.0.1:11434`, `OLLAMA_MODELS=~/Library/Application Support/agng2 Studio/ollama/models`
- **Ollama.app** is also present at `/Applications/Ollama.app` and LaunchAgent `com.ollama.ollama` is loaded (Ollama.app 0.40.19 listens on IPv6 `*:11434`). All test calls pinned **`127.0.0.1:11434`** so they hit the studio agent, not the IPv6 daemon (which had an empty model list).
- Other local daemons left untouched: `127.0.0.1:11450` (fleet workers) and `127.0.0.1:11654`.

## 3. Test app

Preferred app: **email-calendar-ops** at

`~/Desktop/GbotAR0/apps/email-calendar-ops`

(The hub path `~/Desktop/Edgar's AI Applications/email-calendar-ops` did not exist as an app checkout; this log file is also written there as requested. The runnable app is the GbotAR0 tree above. `./run.exe --list` shows plays `probe` and `ping` as the Ollama smoke path.)

## 4. Steering (minimal; no app-logic rewrite)

1. First `./run.exe --model llama3.3:70b ping` failed: the client’s generate ping used a 60 s timeout and did not set `num_ctx`, so Ollama tried the model’s default 128K context (~86 GB resident) and timed out. `api/ps` was then empty.
2. A direct preload with `options.num_ctx=4096` succeeded (`response: pong`, ~11.3 s, resident size 43,511,174,921 bytes / ~40.5 GB). That is the comfortable fit in 94 GB RAM.
3. Minimal write-forward fixes so the app play itself succeeds:
   - `scripts/run-lib.sh` — forward `./run.exe --model NAME` into `ping` / `probe` (the flag was previously ignored for those plays).
   - `scripts/ollama-qwen-client.js` — `generatePing` timeout default 300 s; for `70b`/`72b` models (or `OLLAMA_NUM_CTX`) send `options.num_ctx=4096`.
4. `.env`, `.credentials`, and tokens were not touched. No deletions.

## 5. Successful play command

Working directory: `~/Desktop/GbotAR0/apps/email-calendar-ops`

```bash
./run.exe --model llama3.3:70b ping
```

Environment pinned for the IPv4 studio daemon:

```bash
export OLLAMA_HOST=127.0.0.1:11434
export OLLAMA_BASE_URL=http://127.0.0.1:11434
# OLLAMA_MODEL / GBOTAR0_OLLAMA_MODEL were unset so --model alone selected the 70B
```

- Started: Fri Dec 4, 2026, 3:48:46 PM ET
- Finished: Fri Dec 4, 2026, 3:48:59 PM ET
- Elapsed: **12.741 s**
- Exit code: **0**

### Output (full)

```
[play] email-calendar-ops / ping — Ping the selected Qwen model
[ollama] http://127.0.0.1:11434
{
  "ok": true,
  "model": "llama3.3:70b",
  "reply": "pong",
  "num_ctx": 4096
}
```

### After the ping (`GET http://127.0.0.1:11434/api/ps`)

Model stayed loaded:

- name: `llama3.3:70b`
- parameter_size: 70.6B
- quantization_level: Q4_K_M
- size / size_vram: 43511174921 (~40.5 GB)
- context_length: 4096
- expires_at: 2026-12-04T16:18:59-05:00
- runner: llamacpp

`./run.exe --model llama3.3:70b probe` also succeeded (exit 0, 0.297 s) and reported `selected: { "model": "llama3.3:70b", "kind": "env" }` on the earlier probe run (env was set then); after the `--model` forward fix, `--model` alone is sufficient for both plays.

## 6. Failed first attempt (for the record)

At 3:47:19 PM ET, before the client fix, the same command exited 1 in 60.347 s with:

```
{
  "ok": false,
  "model": "llama3.3:70b",
  "error": "timeout"
}
```

That is the 128K-context / 60 s timeout issue described in section 4.

## 7. Success evidence (short)

- `llama3.3:70b` is installed (`ollama list`: 42 GB, id `a6eb4748fd29`).
- Studio Ollama LaunchAgent `dev.agng.studio.ollama` is running and set to start at login.
- `./run.exe --model llama3.3:70b ping` in email-calendar-ops returned `ok: true`, `reply: "pong"`, exit 0, in 12.741 s, with the model resident at ~40.5 GB / 4096 context.

## Update 2026-12-04 6:35 PM ET — 32K 70B + qwen3:30b-a3b default

- New derived model `llama3.3:70b-32k` (id 35adb000bad9; Modelfile `FROM llama3.3:70b` + `PARAMETER num_ctx 32768`, kept at `~/Desktop/ollama-test-logs/Modelfile.llama33-70b-32k`). Ping: `./run.exe --model llama3.3:70b-32k ping` → ok, "pong", num_ctx 32768, 18.6 s cold, 10.6 s warm. Resident: 52,946,890,915 B (~49.3 GiB).
- Pulled `qwen3:30b-a3b` (id ad815644918f, 18 GB, Q4_K_M, thinking-2507 build). Ping: `./run.exe --model qwen3:30b-a3b ping` → ok, 9.5 s cold. At its default 256K context it held ~45 GB; with the client 32K cap: 21,778,168,544 B (~20.3 GiB), warm ping 0.5 s.
- `qwen3:30b-a3b` is now the Studio default (scripts/ollama-qwen-config.json: studio preferred + top of qwenPreference). `./run.exe ping` with no `--model` selects it; the 70B stays selectable with `--model llama3.3:70b-32k`.
- scripts/ollama-qwen-client.js: 70b/72b/30b-a3b pings use num_ctx 32768 and a 300 s timeout; qwen3 pings send think:false (the 0.40.13 daemon ignores it, so the reply text is the start of the reasoning — still ok:true).
- Both together: ~74.7 GB (52.9 + 21.8), under 80 GB, but the LaunchAgent daemon runs OLLAMA_MAX_LOADED_MODELS=1, so loading one evicts the other. Not changed.

## Update 2026-12-04 7:18 PM ET — approved Ollama.app leftover cleanup (no deletion)

Edgar approved at 7:17 PM ET (card t29s10) deleting only two leftovers in `~/.ollama/models`: the stalled partial `sha256-2bada8a7…-partial` (~4.68 GB) and Ollama.app's duplicate `qwen2.5:1.5b-instruct` (~1.0 GB). No settings, plists, or ports were changed. The main store `~/Library/Application Support/agng2 Studio/ollama/models` was not touched.

### Before (7:17:52 PM ET)

- `du -sh ~/.ollama/models`: **4.4G** (already below the expected ~5.7G)
- Free disk (`/System/Volumes/Data`): 372 Gi available, 1.4 Ti used of 1.8 Ti (80%)
- Main service `127.0.0.1:11434` (LaunchAgent, **0.40.13**): **14 models**, including `qwen2.5:1.5b-instruct` (1.1 GB, id `1dd57143294a`) and `qwen2.5:7b-instruct` (4.7 GB, id `845dbda0ea48`). Full list unchanged from the 6:35 PM report plus `qwen3:30b-a3b`.

### Safety checks

- No `ollama pull` process was running.
- `[::1]:11434` is Ollama.app **0.40.19** (IPv6 `*:11434`, PID 13322), not the LaunchAgent (IPv4 `127.0.0.1:11434`, PID 2604, 0.40.13). Confirmed before any API call.
- No `*partial*` files remain under `~/.ollama`. `lsof` found no writers.
- The former partial blob is now a **complete** file: `~/.ollama/models/blobs/sha256-2bada8a7450677000f678be90653b85d364de7db25eb5ea54136ada5f3933730`, size 4,683,073,952 bytes, mtime **2026-12-04 18:10:57 ET**. A 15-second recheck left mtime and size unchanged.
- Ollama.app's tags at 7:17 PM: only `qwen2.5:7b-instruct` (4.68 GB, digest prefix `845dbda0ea48`). The approved `qwen2.5:1.5b-instruct` copy is already gone from this tree. The 7b-instruct manifest was written at 18:10:59 ET, i.e. the stalled 7B-shaped download finished and was registered as a model after the 5:32 PM partial report.

### Action taken

**None.** Both approved targets no longer exist as specified:

1. The stalled `-partial` finished at 6:10 PM ET and is now Ollama.app's complete duplicate of `qwen2.5:7b-instruct` (the KEEP 7B Qwen used by the AGNG2 daily play). Deleting that would be a different action than the one approved.
2. Ollama.app's `qwen2.5:1.5b-instruct` is already absent from `~/.ollama/models` (no manifest, no tag on `[::1]:11434`).

### After (7:18 PM ET)

- `du -sh ~/.ollama/models`: still **4.4G**
- Free disk: still 372 Gi available (unchanged)
- Main service list: still **14 models**, still includes `qwen2.5:1.5b-instruct` and `qwen2.5:7b-instruct`. GB freed from this approved cleanup: **0**.
- Remaining 4.4G in `~/.ollama/models` is Ollama.app's completed duplicate of `qwen2.5:7b-instruct`. The LaunchAgent still has its own copy in the studio models dir. This duplicate is a new delete-candidate for Edgar; it was not removed.

