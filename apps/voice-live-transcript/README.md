# voice-live-transcript — Voice Live Transcript (GAR-58)

Sub-app of the GbotAR0 hub (`apps/voice-live-transcript/`). A live **text feed for voice calls inside GbotAR0**: user speech and assistant speech stream in concurrently, word by word, like live subtitles. This is separate from Grok Bot's own native call screen, which this app does not change. It only shows what is posted to it or found in saved call files.

Zero dependencies, Node 16+. Binds `127.0.0.1` only.

## Run

```
node server.js --port 8787 [--watch-dir <voice-calls dir>] [--data-dir <dir>]
node smoke-test.js        # exits 0 on pass
```
Open `http://127.0.0.1:8787/`. The UI has a call selector, user/assistant bubbles with timestamps, blinking cursor while a stream is live, auto-scroll, connection indicator, and Copy/Export Markdown.

## Endpoints

| Endpoint | Purpose |
|---|---|
| `GET /` | Live UI |
| `GET /events` | SSE. Events: `hello`, `call`, `delta`, `utterance`. Sent unbuffered (`X-Accel-Buffering: no`, `Cache-Control: no-cache`, `flushHeaders`, `setNoDelay`). |
| `POST /api/stream/delta` | `{ callId, streamId (or turnId), role: "user"\|"assistant", delta, seq?, final?, timestamp? }`. Appended and broadcast at once. `delta` is appended verbatim, so include spaces. `final: true` locks the stream. A repeated or lower `seq` is ignored. |
| `POST /api/utterance` | `{ callId, role, text, timestamp?, streamId? }` for a complete turn. |
| `GET /api/calls` | List calls. |
| `GET /api/calls/:id` | Transcript JSON, or Markdown with `?format=md`. |
| `GET /health` | `{ ok, callsCount, activeClients }` |

`callId` and `streamId` must match `[A-Za-z0-9._-]{1,128}`. POSTs must be `application/json` (max 1 MB).

Each accepted delta or utterance is appended to `data/calls/<callId>.jsonl` (git-ignored) and replayed at start-up.

## Saved calls (`--watch-dir`)

Polls the directory for `*.json` in the saved voice-call schema (`turns[]` with `id`, `speaker`, `text`, `atMs`) and ingests them idempotently (by turn id). Source files are only read, never modified.
Example: `--watch-dir /home/box/agent-data/agents/<agentId>/voice-calls`.

## Posting from a relay

```
curl -s -X POST http://127.0.0.1:8787/api/stream/delta -H 'Content-Type: application/json' \
  -d '{"callId":"call-1","streamId":"u1","role":"user","delta":"Hello ","seq":0}'
```
