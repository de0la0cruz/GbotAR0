# L3 pointer/feed audit (host: studio, 2026-12-05, read-only)

Method: imported claude_bridge.py via importlib, no subcommands run. Scratch work in the session scratchpad L3 folder.

## Results
| Check | Result |
|---|---|
| 1 Pointers | FAIL: 48 of 50 targets pass; 2 fail |
| 2a Feed vs ledger | PASS: 8649 feed lines, 8649 ledger action entries; 0 feed lines missing from ledger, 0 ledger actions missing from feed, 0 hook_event mismatches, 0 duplicate actionIds. All feed lines host=studio (no merged foreign lines present). Ledger and feed both begin 2026-12-03, so no by-date gap exists (per-day action counts: 12-03: 1, 12-04: 419, 12-05: 8110, 12-06 UTC: 123) |
| 2b Last-24h events | UserPromptSubmit 185, PostToolUse 7293, Stop 180, TaskEvent 17. NOT yet fired: SubagentStop, Notification, SessionStart, SessionEnd, PreCompact (0 in the whole ledger) |
| 2c tool_detail | PARTIAL: 7222 of 7293 PostToolUse in 24h have empty tool_detail, but all are before the field shipped (first non-empty at 2026-12-06T02:19:52Z). Since then 75 PostToolUse entries, 1 empty (TaskStop, no detail rule for it). Effectively PASS |
| 3 State files | PASS: both parse. Tasks: claude-backend-bridge-upgrade (pushed), desktop-dedup-2026-12-05 (upload-probing), lane/L0-coordinator, L1-bridge-review, L2-cosmos-chain-audit, L3-pointer-feed-audit, L4-git-hygiene-audit, L5-research-runbooks (all started) |
| 4 Cost | read_chain_tip on real ledger (17298 lines): median 0.04 ms (100 runs, max 0.08). append_double_ledger on scratch copy, 100 appends: median 0.09 ms (max 0.73). Negligible per hook |

## Problems, ranked
1. Two pointers broken: bot-repos/excuse-my-recursion and bot-repos/ollama-local-models. Both are symlinks in bot-repos pointing to folders elsewhere on the Desktop. The file is written into the real target folder, but the relative paths are computed from the symlink location (../../GbotAR0/...), so all 4 path fields (bridge_app, rhizome_bridge, realtime_feed, cosmos_ledger) fail to resolve. Fix: in write_app_pointers/_rel, compute relpath from path.resolve() (realpath of the app dir), and keep "app" name as is. Alternative: skip symlinked dirs in discover_app_dirs. Also confirm the pointer files are not tracked in the symlink target repos unintentionally.
2. Ledger verify reports VALID-FORKED (6 forks, last at line 13173, 2026-12-05T11:59:06Z). Pre-lock-era concurrency forks likely; covered by L2, noted here only. Fix: none needed if all forks predate the flock change; confirm no new forks after it.
3. Five new events (SubagentStop, Notification, SessionStart, SessionEnd, PreCompact) have never fired, and the ledger also holds legacy casing events (postToolUse 61, beforeSubmitPrompt 1, stop 1, from a Cursor-style source). Fix: confirm the hooks are registered in settings (install-hooks was not run by this lane); trigger a session start/end to verify; consider normalizing event names.
4. TaskStop yields empty tool_detail. Fix: add a tool_detail case (e.g. task_id) for TaskStop and similar tools.
5. Historic PostToolUse entries (7222) lack tool_detail; ledger is append-only, so leave as is.
