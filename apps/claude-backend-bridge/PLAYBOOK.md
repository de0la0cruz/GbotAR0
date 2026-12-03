# Claude Backend Bridge (`claude-backend-bridge`)

Real-time backend bridge tying Claude Code CLI (`claude` and `claude-ollama`) into every app and sub-app across all 4 hosts (Mac Studio, Mac Mini, MacBook Air, and Box).

## How it works
- Claude Code lifecycle hooks (`UserPromptSubmit`, `PostToolUse`, `Stop`) in `~/.claude/settings.json` invoke `~/.local/bin/claude-backend-hook`.
- Every Claude action is appended write-forward to:
  1. `GbotAR0/apps/claude-backend-bridge/ledger/cosmos_chain.jsonl` (`claude-bridge-ledger-1`, double-ledger: concrete action + dated one-sentence summary sharing `actionId`).
  2. `GbotAR0/00-Olympus/bridge/claude-actions.jsonl` (shared real-time feed read by all apps).
- Every app and sub-app receives an updated `claude-backend.json` pointer recording the latest Claude action, host, timestamp, and feed paths.
- On Mac Studio, non-blocking background iCloud delta-sync (`icloud-sync-app/sync_icloud.py`) is rate-limited to at most once per 60 seconds.
- Zero deletions. Private AGNG2 git history and `AG_NG_GITHUB_TOKEN` are never touched; AGNG2 is linked via `GbotAR0/apps/agng2-maintainer/claude-backend.json`.

## Commands
- `python3 claude_bridge.py install-hooks` — wire `~/.claude/settings.json`, `~/.claude/CLAUDE.md`, and `~/.local/bin/claude-backend-hook` on this host.
- `python3 claude_bridge.py wire-apps` — write/refresh `claude-backend.json` into every app and sub-app on this host.
- `python3 claude_bridge.py verify` — verify hash chain (`VALID`), hooks, and app pointers.
- `./run.exe play` — run via local Ollama (`http://127.0.0.1:11434`).
