# Reflections — How to Work with the System (GbotE1 · Email)

Cumulative, WRITE_FORWARD (append new dated sections; never rewrite earlier ones). Public-safe.

## 2026-12-20 09:32 ET — first synthesis (Ollama 80/20)

**Method:** Local Mac Studio Ollama `llama3.3:70b-32k` drafted system lessons from the SOPs, GbotE1's archive, and sibling reflections and session logs (80%); this lane verified, de-duplicated, dropped generic filler, and added lane boundaries (20%).

### Hosts and mirrors
- Allocation priority: Mac Studio → Mac Mini → box VM → MacBook Air last. Studio and box hold canonical copies for this app; Mini and Air are mirrors verified by `SHA256SUMS`. One git writer at a time.
- The Mini keeps a 5 GB free-disk floor; watch Mini disk before staging anything there. Box disk has swung between pressure and comfortable levels; write small files and list cleanup candidates without deleting.
- Box file mtimes are unreliable (Dec 16 bulk copy/restore); date work by in-file timestamps and git commits.
- An unreachable host is WAITING: never claim a Studio copy or describe the Studio as current while access is unavailable.
- Never recursively scan iCloud Drive, `~/Library/Mobile Documents`, `~/Desktop`, or `Desktop - Edgar's …`. iCloud small docs can be dataless: listing is safe, reading downloads. `cp` through a symlink can block on a dataless target; copy regular materialized files only.
- Never stop, kill, restart, or disturb Ollama, Codex, tmux, launchd, or any process you did not launch. "Stop all agents" means Grok Bot agents only.
- Keep scratch in a task-named folder, never in `dist/`, `build/`, `out/`, `coverage/`, `target/`, or dot-cache folders.

### Git and WRITE_FORWARD
- Append, version, archive; never delete, overwrite, rename-over, force-push, `reset --hard`, rebase, or amend. Dated backup before rewriting any canonical file.
- Commit only your own paths by explicit pathspec; never `git add -A`. Run `./scripts/secret-scan.sh` (expect `SECRET-SCAN OK`) before any commit.
- Box git has no GitHub push credentials (`git fetch` works, `git push` does not). Check divergence from `origin/main` before any publish claim. Any push needs Edgar's own authorization.
- On the Studio, use `GIT_OPTIONAL_LOCKS=0` for read-only git inspection. Check `git ls-files` before saying a file is on the Git tree.
- `/workspace/GbotAR0` is itself a Git repo; this session made no commits (the tree already had unrelated modified files).

### Gmail / iCloud Mail / Apple Calendar boundaries
- Sweep both Gmail and iCloud Mail for the last 4 days. iCloud Mail is read through Mail.app on the Mac Studio; when iCloud is signed out, iCloud mail is not visible to this lane — report it as BLOCKED on sign-in rather than reporting zero.
- Some services (for example Apple Podcasts Connect) may write to the Apple ID's own address; if that is the iCloud address, it will not show in Gmail.
- Apple Calendar (iCloud) is the system of record for interviews, not a local-only or Google-only event. Calendar edits were previously blocked on Calendar permission; name that block.
- Indeed and LinkedIn are signed in in Edgar's own browsers; reuse those sessions rather than asking for passwords. Browser/GUI/signed-in work is handed to Grok Build TUI on the Studio with a complete context package (SOP §14).
- Personal sweep and contact files must stay git-ignored (`private/`). Summarize mail; never copy invite links, tokens, or addresses into shared files.

### Tailscale and Ollama 80/20
- Standing split: local Ollama does ~80% of deep reading/synthesis; the agent keeps ~20% for steering, auditing against sources, conflict resolution and assembly. Log host, model, calls, prompt/eval tokens, elapsed time, and the measured split.
- Observed today (Dec 20, ~9:34 AM ET): box `http://127.0.0.1:11434` refused the connection (no local daemon listening). Mac Studio `http://100.82.160.85:11434` answered and listed `llama3.3:70b-omb-64k`, `llama3.3:70b-32k`, `llama3.3:70b`, and held `papa-sancho-abuelito-edgar` tags. `llama3.3:70b-32k` was already loaded, so it was used without evicting another runner.
- Studio Ollama effectively has one slot; Codex (`llama3.3:70b` at 128K) and the warm keeper can evict each other. Share the loaded allowed runner; never unload or restart another client's model. Per the Dec 19 locked decision, the warm keeper stands down while Codex's 128K runner is active.
- Never use `papa-sancho-abuelito-edgar` (HELD). Never run the 7B Llama on the Mini.
- Small models (3B/0.5B) copy, pad, and invent; token caps (`num_predict`) can cut output mid-sentence. Check `done_reason`, `eval_count` against the cap, and always diff model output against sources. Even a 70B draft can be thin or generic, so verify every bullet.
- Across Tailscale, send `Host: localhost` to MagicDNS names (else 403). Tailscale node/route approvals are Edgar's acts.

### Sub-agent hygiene and playable folders
- Each child is a named subfolder under its parent (`subagents/<name>/`), not a separate chat; max 5 child slots; reuse the child with the most context.
- Every child brief includes `/workspace/GbotAR0/SOP-Agent-and-Subagent-Activity-Logs-and-Reflections.md`, `/workspace/GbotAR0/500p-summary-playable/PLAYABLE-OLLAMA-INSTRUCTION.md`, and the child's assigned subfolder path.
- At the end of every session write the session log and append to both reflections. Create new files exclusively (noclobber) so an existing file is never overwritten.
- From a child run, transcript reads of "session" point at the child's own session, not the parent's; state coverage gaps plainly instead of routing around the tool.
- `StopSubagent all: true` can also deliver stops to peers recently messaged with priority; use it deliberately.

### Stop orders, exports, handoffs and relays
- Verify relayed standing rules against Edgar's own words (Relay transcript) and the canonical files on disk before adopting them.
- Use `priority: false` for non-blocking acknowledgements to GbotAR0 · Relay.
- Handoffs are delta-only, paste-ready text; the receiver verifies bytes/hashes.
- Grok Bot export JSONs hold config, memories and skills, not chat history; don't treat them as transcripts.
- Check routine state before and after stand-downs; leave paused routines paused.

### Verification and status labels
- Status words: `COMPLETE` (verified now), `EXISTING`, `PENDING`, `REPORTED`, `BLOCKED` (name the missing input), `HOLD` (only Edgar lifts it). Never mark queued or attempted work complete.
- Every state claim carries a receipt: path + bytes + SHA-256, exit code, commit hash, or readback.
- Tool output truncates large reads; slice with `sed`/`awk` ranges and print counts, not dumps. Large shell outputs may be saved to an output file; read that for full results.
- Recompute counts by script rather than by hand.
