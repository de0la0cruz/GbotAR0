# mini-help — box steering helper for the Mini / Air local models

Created 2026-12-16 ~13:35 ET by GbotAR0 (Relay). The box is the third, steering connection: it keeps
memory/context, picks the model, logs every request and answer, and prints the answer.

## Files
- `bin/mini-help` — the helper (Python 3 stdlib only)
- `mesh/steer-context.md` — short box-side context prepended as the system prompt
- `mesh/logs/mini-help-YYYY-MM-DD.jsonl` — one JSON record per attempt (task, model, latency, answer or error, fallback_from)

## Usage
```
bin/mini-help "TASK"                    # Mini: code task -> qwen2.5-coder:7b (num_ctx 8192), else gemma4:12b (num_ctx 4096)
echo "TASK" | bin/mini-help -           # task from stdin
bin/mini-help --host air "TASK"         # Air: code or short (<=25 words) -> qwen2.5:3b, else bonsai-2:9b
bin/mini-help --code|--general "TASK"   # force routing
bin/mini-help --model gemma4:12b "TASK" # force a model (no fallback)
bin/mini-help --dry-run "TASK"          # show routing only
bin/mini-help --status [--host air]     # /api/ps + /api/tags
```
Options: `--timeout S` (default 420), `--num-predict N` (default 512), `--context FILE`, `--no-fallback`.
If the code model fails, the helper retries once on the same host's general model. A failed general
model is not retried on the code model.

## Paths
- Mini: `http://100.127.206.115:11434` (Tailscale serve, tailnet only, forwards to 127.0.0.1:11434). Requests by IP work;
  requests to `edgars-mac-mini.tail9ff217.ts.net:11434` got HTTP 403 (Host header), so the helper uses the IP.
- Air: `http://100.85.12.105:11434`.
- Override with `MINI_OLLAMA_URL` / `AIR_OLLAMA_URL`. The Mac Studio is never targeted.

## State at creation (2026-12-16 ~13:35 ET)
- Mini: gemma4:12b resident (keep_alive -1, ctx 4096 per slot, llama-server ~11 GB). Every qwen2.5-coder:7b request
  (from the box over the tailnet, from the Mini itself, and via the bridge model_generate) hung with no response and
  was never logged by ollama; the coder never loaded. Likely cause: gemma4:12b is pinned forever and the Mini is
  memory-tight (swap ~8.3 of 9 GB used, memory free ~30%), so the scheduler neither co-loads nor evicts.
  Ollama was not restarted or reconfigured.
- Air models were not warmed or queried for generation.
