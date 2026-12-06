# Lane L1: claude-backend-bridge review (2026-12-05)

Reviewer: L1 (read-only review agent). Report written by the L0 coordinator from L1's hand-back, because L1's own
write was blocked. Reviewed: `apps/claude-backend-bridge/claude_bridge.py` at commit 5f90690c (branch
`claude/cosmos-task-events`). Fixes are in f9fa4675 on the same branch.

## Verdict

5f90690c was **not mergeable as is**: one blocker (F1) and five should-fix findings (F2-F6). All are fixed in
f9fa4675, which is deployed live on Studio. L1's re-verification of f9fa4675 is recorded below.

## Findings and resolution

| # | Severity | Finding | Resolution in f9fa4675 |
|---|---|---|---|
| F1 | Blocker | `tool_detail` fell back to the raw Bash command when a call had no description, and stored full URLs, search patterns and queries, so command-line tokens and query strings could reach the hash-chained ledger and the shared feed (both are write-forward, so a leaked value could never be removed). The token regex also missed several common formats. | Bash: description, or only the program name. WebFetch: `scheme://host/path`. Grep, Glob and WebSearch: length only. File paths are home-relative. Other tools: tool name and argument names. Redaction widened to GitHub, AWS, Stripe, Google, Hugging Face, GitLab, npm, Slack, JWT, Bearer/Basic, `user:pass@` URLs and `password=`-style pairs. A scan of the live ledger and feed for the period 5f90690c ran found no leaked token. |
| F2 | Should fix | `cmd_log` read-modified-wrote the task registry with no lock (lost updates under parallel jobs), and wiped the registry when it failed to parse. `write_host_state` was not atomic. | The registry has its own lock file and is written atomically (temp file + rename). A registry that fails to parse is kept as `.corrupt-<time>`, never wiped. Host state is written atomically. |
| F3 | Should fix | `verify` reported VALID-FORKED for any block whose parent appeared anywhere earlier, without checking height, so a new fork or a re-inserted block would pass. It raised on an unparsable line instead of reporting INVALID. | Strict verify: heights tracked per hash; INVALID on duplicate, orphan, height not parent + 1, unparsable line, or any fork other than the six frozen `PRE_LOCK_FORKS` written before the append lock (2026-12-04/05). Reports the tip block's height. |
| F4 | Should fix | The append lock had no timeout, so a stuck writer would stall every hook and therefore Claude Code. | Non-blocking lock polled for at most 3 s, then the hook skips that one event (logged to `~/.cache/claude-backend-hook.err`). |
| F5 | Should fix | An append after a last line missing its newline would glue two blocks together; an append after a torn last line would fork from genesis. | Inside the lock: a pair always starts on a new line; a torn last line stops the append and writes nothing. |
| F6 | Should fix | The hook wrapper used `exec ... \|\| true`, so the `\|\| true` never ran: a failing bridge returned non-zero to Claude Code, and its stdout reached Claude Code. | The wrapper discards output, logs errors and always exits 0, both live and in the `install-hooks` template. |
| N1 | Nit | `verify` used a `locals()` lookup for missing hook events, and the docstring was misplaced. | Fixed. |
| N2 | Nit | The hook printed JSON for some events; Notification text was labelled `prompt=`. | Hook mode prints nothing; Notification is labelled `message=`. |
| N3 | Nit | The docs listed 3 events, said jobs could "pipe" into `log` (which reads no stdin), and claimed "never contents" while F1 was open. | The module docstring and PLAYBOOK match the code; TASKS.json adds CB-07. |

## Tests (temp roots only, never the live ledger): 45 of 45 pass

- `tool_detail` (10 cases): no command text, query string, search string or file content survives.
- Redaction (15 cases): built from runtime-generated fake tokens. No literal tokens are kept in the repo.
- Concurrency: 16 processes x 25 pairs give one unbroken chain (VALID, 800 blocks).
- Tamper: an edited block, a duplicate, a removed block, an unparsable line, a new fork, a wrong height and an orphan are each INVALID; a correct extra block is VALID.
- Missing final newline: the next append is still VALID. A torn last line refuses the append and writes nothing.
- Lock held by another process: the writer gives up after about 3 s. The hook exits 0 with no stdout and logs the skip.
- Task registry: 8 processes x 10 `log` calls lose no update (exact counts per task); a corrupt registry is preserved.
- Live ledger, checked read-only with the strict verifier: VALID-FORKED with exactly 6 forks.

## L1 re-verification of f9fa4675

Pending at the time of writing; recorded on Cosmos (`lane/L1-bridge-review`) when it arrives.
