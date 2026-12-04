# OLLAMA-RUN — email-calendar-ops (Studio)

Default: `./run.exe ping` → qwen3:30b-a3b (fast). Heavy: `./run.exe --model llama3.3:70b-32k <play>`. Endpoint pinned to http://127.0.0.1:11434.

## Update 2026-12-04 6:35 PM ET — 32K 70B + qwen3:30b-a3b default

- New derived model `llama3.3:70b-32k` (id 35adb000bad9; Modelfile `FROM llama3.3:70b` + `PARAMETER num_ctx 32768`, kept at `~/Desktop/ollama-test-logs/Modelfile.llama33-70b-32k`). Ping: `./run.exe --model llama3.3:70b-32k ping` → ok, "pong", num_ctx 32768, 18.6 s cold, 10.6 s warm. Resident: 52,946,890,915 B (~49.3 GiB).
- Pulled `qwen3:30b-a3b` (id ad815644918f, 18 GB, Q4_K_M, thinking-2507 build). Ping: `./run.exe --model qwen3:30b-a3b ping` → ok, 9.5 s cold. At its default 256K context it held ~45 GB; with the client 32K cap: 21,778,168,544 B (~20.3 GiB), warm ping 0.5 s.
- `qwen3:30b-a3b` is now the Studio default (scripts/ollama-qwen-config.json: studio preferred + top of qwenPreference). `./run.exe ping` with no `--model` selects it; the 70B stays selectable with `--model llama3.3:70b-32k`.
- scripts/ollama-qwen-client.js: 70b/72b/30b-a3b pings use num_ctx 32768 and a 300 s timeout; qwen3 pings send think:false (the 0.40.13 daemon ignores it, so the reply text is the start of the reasoning — still ok:true).
- Both together: ~74.7 GB (52.9 + 21.8), under 80 GB, but the LaunchAgent daemon runs OLLAMA_MAX_LOADED_MODELS=1, so loading one evicts the other. Not changed.
