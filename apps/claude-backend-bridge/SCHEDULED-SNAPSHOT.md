# Scheduled claude-backend.json snapshot (Edgar decision, 2026-12-03 21:50 ET)

`claude-backend.json` pointer files written by the Claude bridge hook stay IN Git (not ignored) and are committed every 5 minutes by `scheduled-snapshot.sh`:

- commits only `claude-backend.json` files with `chore(claude-backend): scheduled snapshot` (`git commit --only`, other lanes' edits untouched);
- fetches `origin/main`, rebases in a throw-away worktree (only `claude-backend.json` conflicts auto-resolved; newest local pointer wins), pushes non-force;
- moves the live checkout with `git reset --keep` (never discards local edits; logs PENDING if an edit is in the way);
- hosts without GitHub auth (Linux box) log `PUSH-PENDING`; push is relayed through Studio via git bundle.
- log: `00-Olympus/backend/claude-backend-snapshot.log` (untracked, `*.log`).

Install: Mac Studio calls it from the existing `00-Olympus/backend/auto-commit-push-5m.sh` (launchd `com.edgar.gbotar0.autocommit5m` + `run-autocommit-loop.sh`); Mini/Air/box run it on a separate 300 s schedule.
Known caveat: the file holds host-specific paths, so four hosts committing the same path means last-pusher-wins churn; a per-host filename would avoid it.

## Update 2026-12-03 21:58 ET (lead decision, after AGNG2 root cause)
- Only the **Mac Studio** runs the scheduled commit (the script exits on other hosts). Box/Mini/Air never commit `claude-backend.json`; before pulling they `git checkout` only those files, then `git merge --ff-only origin/main`.
- Root cause: the bridge hook rewrote every tracked pointer on every Claude event with host name, absolute host paths and timestamps.
- Fix (`claude_bridge.py`, pointer schema v2): tracked `claude-backend.json` has FIXED content (relative paths, no host, no timestamp, no last_action) and is rewritten only if the content changes. Live events go to the bridge feed (`00-Olympus/bridge/claude-actions.jsonl`) and the per-host UNTRACKED `state/claude-backend.<host>.json`.
