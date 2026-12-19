# Reflections — How to Work with the System — critical-path-audit

## 2026-12-18
- Box `status.py` counts backward sections only from box `mini-out/`, which lags the Mini; read Mini progress on the Mini (`~/relay-work/final-500p-mini-out/backward.log`).
- Device-shell output truncates large process lists; filter with `pgrep -fl` / `cut -c1-200` and query one thing at a time.
- In zsh, `echo ====` errors ("=== not found"); use `echo '----'`.
- iCloud small docs on the Studio are `compressed,dataless`: listing is safe, but reading them downloads. Use box mirrors (`/workspace/edgars-ai-applications/`, `/workspace/GbotAR0/apps/`).
- Studio free disk swings quickly (91 GiB at 9:32 → 69 GiB at 10:11); always timestamp disk readings.
- `lsof -p <pid>` shows what a long job is writing without touching Desktop.

## 2026-12-18 15:46 canon bridge run
- The existing Cosmos convention is the gbotar0-cosmos-1 double ledger: JSONL, hash = sha256(prev_hash + ts + parties + action), genesis prev_hash "GENESIS", action+documentation pairs sharing an actionId. Reuse bin/verify-cosmos.py logic rather than inventing a block format.
- /workspace/GbotAR0 is itself a Git repo; a nested standalone repo in 500p-summary-playable/ shows up as untracked there. Don't add it to the parent without Edgar's word.
- TS cells: don't put Python containing Markdown backticks inside String.raw template literals; write files through a quoted shell heredoc instead.
- sync-activity-logs.py is on-demand only; scheduling it needs Edgar's authorization.
