# Claude Backend Bridge (`claude-backend-bridge`)

Real-time backend bridge tying Claude Code CLI (`claude` and `claude-ollama`) into every app and sub-app across all 4 hosts (Mac Studio, Mac Mini, MacBook Air, and Box).

## How it works
- Claude Code lifecycle hooks in `~/.claude/settings.json` invoke `~/.local/bin/claude-backend-hook` on 8 events:
  `UserPromptSubmit`, `PostToolUse`, `Stop`, `SubagentStop`, `Notification`, `SessionStart`, `SessionEnd`, `PreCompact`
  (the owner's prompts, every tool call, sub-agents, notifications, session start/end and context compaction).
- Every Claude action is appended write-forward to:
  1. `GbotAR0/apps/claude-backend-bridge/ledger/cosmos_chain.jsonl` (`claude-bridge-ledger-1`, double-ledger: concrete action + dated one-sentence summary sharing `actionId`).
  2. `GbotAR0/00-Olympus/bridge/claude-actions.jsonl` (shared real-time feed read by all apps).
- Each hook entry carries `tool_detail`: one sanitized line saying what the call did (the Bash description, the file path
  for Read/Edit/Write, the sub-agent or monitor description, the MCP tool and its argument names). Never file contents;
  token patterns are redacted.
- Long-running work (jobs, uploads, model runs) is recorded with `claude_bridge.py log`: a `TaskEvent` double-ledger pair,
  a feed line, and the per-host task registry `GbotAR0/state/claude-tasks.{host}.json` (untracked; latest status and the
  last 25 events per task). A job can pipe its milestone lines into `log` so each one lands on Cosmos as it happens.
- Appends hold an exclusive lock on the ledger from reading the tip to writing the pair, so hooks fired at the same moment
  (parallel tool calls, several sessions) cannot fork the chain. The tip is read from the end of the file, so hook cost
  stays flat as the ledger grows.
- Every app and sub-app receives an updated `claude-backend.json` pointer recording the latest Claude action, host, timestamp, and feed paths.
- On Mac Studio, non-blocking background iCloud delta-sync (`icloud-sync-app/sync_icloud.py`) is rate-limited to at most once per 60 seconds.
- Zero deletions. Private AGNG2 git history and `AG_NG_GITHUB_TOKEN` are never touched; AGNG2 is linked via `GbotAR0/apps/agng2-maintainer/claude-backend.json`.

## Commands
- `python3 claude_bridge.py install-hooks` — wire `~/.claude/settings.json`, `~/.claude/CLAUDE.md`, and `~/.local/bin/claude-backend-hook` on this host.
- `python3 claude_bridge.py wire-apps` — write/refresh `claude-backend.json` into every app and sub-app on this host.
- `python3 claude_bridge.py verify` — verify hash chain, hooks (lists any of the 8 events not wired), app pointers and tracked tasks.
  `VALID` = one unbroken chain; `VALID-FORKED` = every hash reproduces and every block links to an earlier block, but
  writers that ran before the append lock forked it (count and last fork are printed; nothing is ever rewritten);
  `INVALID` = a hash does not reproduce or a block links to nothing.
- `python3 claude_bridge.py log --task ID --status STATUS --summary TEXT [--session SID] [--cwd DIR] [--detail JSON]` —
  record a task milestone on Cosmos, the feed and the task registry, and refresh every app pointer.
- `./run.exe play` — run via local Ollama (`http://127.0.0.1:11434`).
