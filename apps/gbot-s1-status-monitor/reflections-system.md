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
