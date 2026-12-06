# Item 04 - cosmos every action (2026-12-05, America/Detroit)

**Ask:** Every action on either end, every running task and every tool action goes on Cosmos and updates the app and every corresponding app.

## Done

- Hook entries now say what each action did (`tool_detail`). The owner's prompts, tool calls, turn ends, sub-agents, notifications, session start/end and compaction are hooked (the five new events take effect from the next Claude session).
- Running jobs are tapped: each milestone line of the dedup jobs becomes a `TaskEvent` on Cosmos (`claude_bridge.py log`).
- Every lane start, steal, fix, finish and push in this set is recorded as a Cosmos task event (`lane/<id>`).
- Lane L3 confirmed feed and ledger agree exactly (8,649 = 8,649, 0 mismatches), and each hook costs under 0.1 ms of ledger work.

**Cosmos:** lane/L3-pointer-feed-audit, claude-backend-bridge-upgrade

Recorded by the coordinator (Claude Code, Mac Studio) under SOP-Parallelism and the Standing Git-Tree Update Rule. Every step is also on Cosmos (`claude-bridge-ledger-1`, task registry `state/claude-tasks.studio.json`, untracked). Write-forward only, zero deletions, no force-push.

## Update 2 (2026-12-05 22:02 America/Detroit)

- Hook entries keep only sanitized detail: no command text, search strings or URL query strings; inline `NAME=value` assignments and long URL path segments are redacted.
- A hook never prints and never blocks for more than about 3 s; verify is strict, with a frozen fork set per ledger; the task registry is locked and written atomically.
- Milestones are recorded with `claude_bridge.py log`: claude-backend-bridge-upgrade merged-main, lane/L1-bridge-review reverified-closed, lane/T2-decide-dryrun done, desktop-dedup-2026-12-05 upload-throttled.
