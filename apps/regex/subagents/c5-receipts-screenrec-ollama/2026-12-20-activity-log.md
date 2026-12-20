# Activity Log — Child 5 `c5-receipts-screenrec-ollama` (`GbotR1 · REGEX`) — 2026-12-20

> Series 3 staging: **AGNG-Rhizome 001–100** (English Rhizome with modern-art images, 453/600), 7-platform run. Status: **STAGED — awaiting Edgar's live-post approval.**
> Public-safe log. Zero live posting, zero sends, zero deletions, zero commits/pushes, no tokens or secrets touched. WRITE_FORWARD only.

## Timeline (ET)

| Time | Step | Result |
|---|---|---|
| 10:13 AM | Created `subagents/c5-receipts-screenrec-ollama/`, `receipts/`, `recordings/` under `/workspace/GbotAR0/apps/regex/` | COMPLETE (new dirs) |
| 10:13 AM | Checked Studio Ollama `/api/tags` and `/api/ps` | HTTP 200; `llama3.3:70b-32k` listed and loaded (32K) |
| 10:13:56 AM | Genesis block written to ledger with exclusive create (`O_EXCL`) | COMPLETE; genesis `sha256` recomputed and verified |
| 10:13–10:14 AM | Screen-capture capability test, 3 s, ffmpeg x11grab on `:1` | COMPLETE; H.264 1920x1200, 30 frames; frame shows the box desktop |
| 10:14 AM | Re-read `/api/ps`: runner now at 16K context (another client) | Noted |
| 10:14:16–10:14:57 AM | One `/api/generate` synthesis call, public-safe prompt | HTTP 200; 892 prompt / 574 output tokens; 40.7 s. Context mismatch caused a reload (see reflections §1) |
| 10:15 AM | `/api/ps` after call: 32K, pinned keep-alive | Noted |
| ~10:16 AM | Wrote Ollama reflections and this log (exclusive create) | COMPLETE |

## Files created by Child 5

| Path | Bytes | SHA-256 |
|---|---|---|
| `/workspace/GbotAR0/apps/regex/receipts/series3-agng-rhizome-ledger.jsonl` | 984 | `ed653aec846cef7f8b4285c2331c1133a9064166278c1423249750e5bdfa8a98` |
| `/workspace/GbotAR0/apps/regex/recordings/screenrec-capability-test-2026-12-20-1013.mp4` | 333993 | `ee925902e41211ad5829ee44e73bbcf72806694f1a2a8b0f0472a4426861c929` |
| `/workspace/GbotAR0/apps/regex/recordings/screenrec-capability-test-2026-12-20-1013-frame.png` | 93895 | `e9f6bd45e5a3722d38b8b520bc2d07648a5f1b7b8f8afa5695e64464063944e2` |
| `/workspace/GbotAR0/apps/regex/subagents/c5-receipts-screenrec-ollama/ollama-reflections-2026-12-20.md` | 9344 | `88edcfae00b9831d4242a846d4755f1a316d32aa26ecd66acbd5820d93ef9056` |
| this file | (see receipt reported by parent) | (self-hash omitted; a file cannot carry its own hash) |

Scratch (box, outside the playable folder): `/workspace/regex-c5-scratch/ollama-request.json`, `/workspace/regex-c5-scratch/ollama-response.json`.

## Ledger

- `/workspace/GbotAR0/apps/regex/receipts/series3-agng-rhizome-ledger.jsonl`: 1 block, `seq` 0, schema `cosmos-receipt-ledger/v1`, series "Series 3 AGNG-Rhizome 001-100", status `INIT_STAGED_AWAITING_LIVE_POST_APPROVAL`, `prev_hash` `GENESIS`, `legs_posted` 0.
- Block `sha256` = SHA-256 of the canonical JSON (sorted keys, compact separators) of all fields except `sha256` and `sha256_scope`.
- `receipts/` is gitignored in the GbotAR0 working tree (`.gitignore` line 3), so the ledger stays out of the public repo.
- Next block rule: append one line per posted leg; `prev_hash` = previous block's `sha256`; never rewrite earlier lines.

## Screen-recording readiness

| Check | Result |
|---|---|
| `ffmpeg` | `/usr/bin/ffmpeg`, version 7.1.6; `x11grab` input and `libx264` encoder present |
| `DISPLAY` | `:1` (Xvfb 1920x1200x24, running since 6:32 AM ET; not disturbed) |
| `xdpyinfo -display :1` | OK, 1920x1200 |
| Other tools | `xvfb-run` present; `xwd`, `import`, `scrot`, `maim` not installed (not needed; ffmpeg covers capture) |
| Test capture | 3 s MP4 written and probed; still frame extracted and visually confirmed as the desktop |

Command template for a posting run (bounded; `-n` refuses to overwrite; stop with `q` on stdin or SIGINT so the MP4 is finalized):

~~~
ffmpeg -hide_banner -n -f x11grab -video_size 1920x1200 -framerate 10 -i :1 \
  -c:v libx264 -preset ultrafast -pix_fmt yuv420p \
  /workspace/GbotAR0/apps/regex/recordings/series3-<platform>-<item>-<YYYY-MM-DD-HHMM>.mp4
~~~

Timed variant: add `-t <seconds>` before the output path. After each recording, log path, bytes, SHA-256 and duration (`ffprobe`) next to that leg's ledger receipt. No long background recording was started.

## Ollama

Studio `llama3.3:70b-32k` at `http://100.82.160.85:11434` used; details and the context-reload deviation are in `ollama-reflections-2026-12-20.md` §1. Mini `gemma4:12b` reachable, not used. Codex process on the Studio could not be checked from the box.

## Open items

- Live posting stays PENDING Edgar's explicit approval in his own words.
- Per-platform last-posted items are for the platform children to establish; no leg receipts exist yet (`legs_posted` 0).
