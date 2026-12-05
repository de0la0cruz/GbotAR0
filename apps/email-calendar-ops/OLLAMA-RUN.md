# OLLAMA-RUN — How to run this app through `run.exe` and Ollama

Updated 2026-12-04 afternoon, America/Detroit (ET). Companion to `SOP-OllamaDefault.md` and `scripts/ollama-qwen-config.json`.

Every language-model call from this app — `./run.exe` plays and `scripts/discern-update.js` — goes to a **local Ollama daemon** by default. Cloud models are a fallback only when the daemon is down and Edgar allows that run.

## Endpoint and health

- Endpoint: `http://127.0.0.1:11434` (pin `127.0.0.1`, not `localhost`, so IPv6 `::1` does not hit a different daemon).
- Health: `curl -s http://127.0.0.1:11434/api/tags`
- Generation ping: `./run.exe ping`

If the daemon is down, start it on that host (`ollama serve`) and re-check `/api/tags` before running plays.

## Launcher

`run.exe` is a POSIX bash script (`#!/usr/bin/env bash`, `chmod +x`) at the app root. The nested ledger has its own `master-task-list/run.exe`. Every new app and nested sub-app must ship the same entry.

```bash
cd /path/to/email-calendar-ops
./run.exe --help
./run.exe --list
./run.exe serve          # dashboard at http://127.0.0.1:43173
./run.exe ping           # generation ping
./run.exe hygiene        # secret-scan + ledger check (names may vary; see --list)
./run.exe discern --prompt "…"
./run.exe --model NAME <play>
```

`run.exe` finds Node on its own (PATH, Homebrew, `~/.local/bin`, `/usr/local/bin`). No `export NODE_BIN=...` is required. `--list` and `--help` do not need Ollama. Play briefs and discernment do.

Override the model with `GBOTAR0_OLLAMA_MODEL`, `OLLAMA_MODEL`, or `./run.exe --model NAME <play>`. `scripts/ollama-qwen-client.js` otherwise picks the first installed name from that host's preference list.

## Per-host default models

These are the current defaults (not a claim that a larger model is already loaded):

| Host | Default model | Fallbacks |
|---|---|---|
| Mac Studio | `qwen3-coder:30b` | `qwen2.5-coder:7b`, `qwen2.5:7b-instruct` |
| Mac Mini | `qwen2.5:7b-instruct` | `qwen2.5:1.5b-instruct` |
| MacBook Air | `qwen2.5-coder:7b` | `qwen2.5:7b-instruct`, `qwen2.5:1.5b-instruct` |
| Linux box | `qwen2.5:1.5b-instruct` | `qwen2.5:0.5b` |

Do not pull large models onto the Mini (5 GB free-disk floor) or stage them there.

## Studio 70B-class test (2026-12-04)

Edgar asked for one test application run on the Studio with the best ~70-billion-parameter (or closest) model Ollama can offer on that machine, steered until it succeeds.

1. On the Studio only, check free memory and `ollama list`.
2. Preferred test tags, if the host can load them: `llama3.3:70b` or `qwen2.5:72b` ([Llama 3.3 70B on ollama.com](https://ollama.com/library/llama3.3:70b)). If a 70B-class model cannot be loaded, use the closest already-installed large model and record which one.
3. Pull only after confirming disk and RAM headroom. Example: `ollama pull llama3.3:70b`.
4. Probe and ping:

   ```bash
   ./run.exe --model llama3.3:70b ping
   ```

5. Run one real play (for example `hygiene`, `discern`, or another play from `./run.exe --list`) with that model. Steer until the play finishes cleanly.
6. Record the observed result in `execution-log.md` (model name, play, pass or fail, and any block). Do not call the default switched until that success is observed.
7. Until then, everyday plays stay on the host default (`qwen3-coder:30b` on the Studio).

A 70B-class Q4 model typically wants on the order of 48 GB of unified memory. If the Studio cannot load it, log `[BLOCK:OLLAMA]` with the reason and keep the 30B default.

## Guardrails

- Never point the client at a cloud endpoint unless Edgar explicitly allows that run.
- Never put API keys, `.env`, or tokens in this tree. Ollama ignores the key; a placeholder may be set in the environment only, not in git.
- After plays that change the ledger: `node master-task-list/append-task.js --check` and `./scripts/secret-scan.sh`.
- Grok Build TUI is the handoff for browser and GUI work (`SOP.md` §14). Ollama stays the local, never-idle inference path for classification, briefs, and ledger plays.
