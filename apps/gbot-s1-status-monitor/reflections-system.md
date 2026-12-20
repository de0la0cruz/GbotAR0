# Reflections — How to Work with the System (`GbotS1 · Status`)

## 2026-12-20 (9:34 AM ET) — Cross-Read & Fleet Alignment
- **Canonical paths (WRITE_FORWARD):** GbotS1's playable folder is `/workspace/GbotAR0/apps/gbot-s1-status-monitor/` (`SKILL.md`, `sessions/`, `reflections-edgar.md`, `reflections-system.md`, `subagents/`), with legacy boards preserved in `/workspace/gbots1-status/`. Always create new files with noclobber (`set -C`) or append-only writes; never overwrite or delete.
- **Locked fleet decisions (Dec 19, 2026):**
  - Canonical applications folder name across all 5 locations (Air, Studio, Mini, Box, iCloud) is `Edgar's AI Apps` (WRITE_FORWARD copy-in; originals stay in place).
  - 5-minute git commit/push hook is authorized everywhere with PRIVATE files (`SOP-Working-With-Edgar.md`, conflict audit) excluded from public remotes; all other routines stay paused unless explicitly resumed.
  - Studio Ollama: Codex keeps 128K context on `llama3.3:70b` while `ollama-warm` yields.
  - `GbotAR0` keeps its 10 child folders as-is until Edgar decides.
- **Volume One Canon (`/workspace/GbotAR0/500p-summary-playable/`):** Never read `COMBINED-500P-SUMMARY-2026-12-18.md` linearly; query by section (`S001`–`S050`) and use `bin/canon-bridge.py` for read and append-only write-back to `UPDATES-ROLLING.md`.
- **Ollama & host rules:** Use `127.0.0.1:11434` (not `localhost`, which can hit IPv6 `::1` on Mac Studio). If local box Ollama (`127.0.0.1:11434`) is not running, do not start or disturb non-Grok Bot services (Ollama, Codex, tmux, launchd); report its state honestly. Never recursively scan iCloud Drive, `~/Library/Mobile Documents`, or `~/Desktop`. Respect Mac Mini's 5 GB free-disk floor.
- **Tooling quirks learned across fleet:**
  - `UpdateMemory` enforces a 500-character limit per fact; split multi-part rules into concise facts under 500 characters.
  - `StopSubagent all: true` also sends a stop signal to peers previously messaged with `priority: true`; use `priority: false` for non-blocking FYIs.
  - In group-chat turns where `machineId` is not exposed on `Shell`/`Read`, local Mac Studio commands (such as `qc_render_v2_v2.py`) cannot run directly and must be reported as pending Studio attachment rather than assumed.


## 2026-12-20 (10:14 AM ET) — v1.0.2 Addendum (Cosmos receipts, Series 7, §12–§15)
_Source: local Ollama 80% draft (Mac Studio `llama3.3:70b-32k`, 2026-12-20 10:14 AM ET, 1 call, 1,133 prompt / 296 eval tokens, 21.8 s) + 20% audit/assembly against SOP-Working-With-Edgar.md v1.0.2 §0, §0.0, §12–§15 and the fleet memo. Raw draft: `subagents/s7-ollama-reflections/ollama-draft-v1.0.2-raw.md`. Public-safe: no private names or PII._

- **Series 7 status tracking (Aphorism Reel, Spark Comic Reels; 7 platforms):** track each platform from its own last posted item using an owed-legs table: surface · route · status · receipt link · duplicate-check result. Both Instagram accounts are tracked separately.
- **"Posted" is a receipt state, not a memory:** a leg counts only with an append-only Cosmos-style receipt (hash or live URL). A timeout is not a failure receipt; duplicate-check before every leg; reported totals stay separate from receipt-confirmed totals.
- **Remainder:** one live remainder per series; older remainder snapshots are history and are never deleted.
- **Process evidence:** posting runs are screen-recorded by the posting lane; the activity log records exact recording paths. GbotS1 cites those paths, it does not create or move them.
- **Children & logs:** max 5 children per agent, reusing those with the most context, each in its own named subfolder with playable Markdown activity logs.
- **Studio Ollama over Tailscale:** http://100.82.160.85:11434 is reachable from the box; /api/ps showed llama3.3:70b-32k loaded at 32,768 context (no 128K Codex runner), so the Q3=B stand-down was not triggered.
- **Stale-state rule:** dated counts (e.g., Series 7 "2,909 made, 14 left", "67 posted") are claims about their date; re-verify in series-state files before reporting.
- **Privacy guard:** SOP-Working-With-Edgar.md and memory/ stay PRIVATE and untracked; the working-tree .gitignore guard was flagged as not yet committed in HEAD, so nothing from them is copied into shared files.
