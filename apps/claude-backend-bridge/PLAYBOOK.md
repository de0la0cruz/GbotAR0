# Claude Backend Bridge (`claude-backend-bridge`)

Real-time backend bridge tying Claude Code CLI (`claude` and `claude-ollama`) into every app and sub-app across all 4 hosts (Mac Studio, Mac Mini, MacBook Air, and Box).

## How it works
- Claude Code lifecycle hooks in `~/.claude/settings.json` invoke `~/.local/bin/claude-backend-hook` on 8 events:
  `UserPromptSubmit`, `PostToolUse`, `Stop`, `SubagentStop`, `Notification`, `SessionStart`, `SessionEnd`, `PreCompact`
  (the owner's prompts, every tool call, sub-agents, notifications, session start/end and context compaction).
- Every Claude action is appended write-forward to:
  1. `GbotAR0/apps/claude-backend-bridge/ledger/cosmos_chain.jsonl` (`claude-bridge-ledger-1`, double-ledger: concrete action + dated one-sentence summary sharing `actionId`).
  2. `GbotAR0/00-Olympus/bridge/claude-actions.jsonl` (shared real-time feed read by all apps).
- Each hook entry carries `tool_detail`: one sanitized line saying what the call did: the Bash description (or only the
  program name when there is none), the home-relative file path for Read/Edit/Write, the sub-agent or monitor
  description, `scheme://host/path` of a fetched URL, the length of a search pattern or query, and the MCP tool with its
  argument names. Never command text, file contents, search strings or URL query strings, and token patterns (GitHub,
  AWS, Stripe, Google, Hugging Face, GitLab, npm, Slack, JWT, Bearer/Basic, `user:pass@` URLs, `password=`-style pairs)
  are redacted from every field.
- Long-running work (jobs, uploads, model runs) is recorded with `claude_bridge.py log`: a `TaskEvent` double-ledger pair,
  a feed line, and the per-host task registry `GbotAR0/state/claude-tasks.{host}.json` (untracked; latest status and the
  last 25 events per task). `log` takes its text as arguments, not stdin: to record a job as it runs, tail its log with a
  small tap script that calls `log` once per milestone line. The registry is updated under its own lock and written
  atomically; a registry that fails to parse is kept as `.corrupt-<time>`, never wiped.
- Appends hold an exclusive lock on the ledger from reading the tip to writing the pair, so hooks fired at the same moment
  (parallel tool calls, several sessions) cannot fork the chain. A writer waits at most 3 s for the lock; a hook that
  cannot get it skips that one event rather than stall Claude Code. Nothing is appended after a torn last line, and a
  pair always starts on a new line. The tip is read from the end of the file, so hook cost stays flat as the ledger grows.
- The hook prints nothing and always exits 0 (Claude Code reads hook output as context); errors go to
  `~/.cache/claude-backend-hook.err`.
- Every app and sub-app receives an updated `claude-backend.json` pointer recording the latest Claude action, host, timestamp, and feed paths.
- On Mac Studio, non-blocking background iCloud delta-sync (`icloud-sync-app/sync_icloud.py`) is rate-limited to at most once per 60 seconds.
- Zero deletions. Private AGNG2 git history and `AG_NG_GITHUB_TOKEN` are never touched; AGNG2 is linked via `GbotAR0/apps/agng2-maintainer/claude-backend.json`.

## Commands
- `python3 claude_bridge.py install-hooks` — wire `~/.claude/settings.json`, `~/.claude/CLAUDE.md`, and `~/.local/bin/claude-backend-hook` on this host.
- `python3 claude_bridge.py wire-apps` — write/refresh `claude-backend.json` into every app and sub-app on this host.
- `python3 claude_bridge.py verify` — verify hash chain, hooks (lists any of the 8 events not wired), app pointers and tracked tasks.
  `VALID` = one unbroken chain; `VALID-FORKED` = every hash reproduces, every block's height is its parent's height + 1,
  and the only forks are the six frozen `PRE_LOCK_FORKS` written by concurrent hooks on 2026-12-04/05, before the append
  lock existed (count and last fork are printed; nothing is ever rewritten); `INVALID` = a hash that does not reproduce,
  a duplicate or orphan block, a height that does not follow its parent, any new fork, or an unparsable line.
- `python3 claude_bridge.py log --task ID --status STATUS --summary TEXT [--session SID] [--cwd DIR] [--detail JSON]` —
  record a task milestone on Cosmos, the feed and the task registry, and refresh every app pointer.
- `./run.exe play` — run via local Ollama (`http://127.0.0.1:11434`).
