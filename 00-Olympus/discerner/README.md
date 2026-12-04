# GbotAR0 Discerner (GAR-82)

Live implementation of `SOP-AppCreationModusOperandi.md` §5 (`gbotar0.discerner.event/v1`).
Sits between app structures and the 5-minute auto-commit hook: classifies each prompt/action as
(a) new master-task-list item, (b) MO/SOP update, (c) other (+subtype), and files append-only
records to `filed/` here and in `Chaucer/ollama-qwen-sync/discerner/filed/`.

- Ingest: drop `*.json` events in `inbox/`, or `POST http://127.0.0.1:8795/discern`; `GET /health`.
- Model: local Ollama `http://127.0.0.1:11434`, host default from `Chaucer/ollama-qwen-sync/ollama-local.env`
  (`GBOTAR0_OLLAMA_MODEL`); deterministic fallback if Ollama is busy/unreachable/invalid. `{"mode":"deterministic"}` forces fallback.
- Classify + file only: routes are recorded, NOT applied (follow-on worker applies per SOP 5.5). Secrets are redacted.
- Launch: `run-discerner.sh` (LaunchAgent `com.edgar.gbotar0.discerner` on Macs; nohup on box). Stdlib Python 3.9+.
- Write-forward only, zero deletions, no network exposure beyond 127.0.0.1.

Example: `curl -s -X POST 127.0.0.1:8795/discern -d '{"kind":"prompt","payload":{"summary":"Create a new app for X"}}'`
