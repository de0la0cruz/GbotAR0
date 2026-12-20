# Reflections — How to Work with the System (`GbotR1 · REGEX`)

> Unified fleet baseline, synthesized 2026-12-20 ~9:40 AM ET by a GbotR1 executor from REGEX's own archive, sibling playable folders (`/workspace/GbotC1/`, `/workspace/GbotM1/`, `/workspace/Latest-in-AI/`, `/workspace/gbotv1-voice/`, `/workspace/gbotx1-pornotheologist/`, `/workspace/GbotAR0/apps/gbot-s1-status-monitor/`, `/workspace/GbotAR0/apps/fotos-fam/`, `/workspace/fotos-fam-app/`, GbotE1's child folder), and `/workspace/GbotAR0/subagents/` reflections.
> **Public-safe:** hosts, tooling and process lessons only. WRITE_FORWARD: append new dated sections below.

## 2026-12-20 (9:40 AM ET) — Cross-Read Synthesis Baseline

### 1. Playable folder & WRITE_FORWARD mechanics
- REGEX's playable folder is `/workspace/GbotAR0/apps/regex/`: `SKILL.md`, `sessions/YYYY-MM-DD-HHMM-session-log.md`, `reflections-edgar.md`, `reflections-system.md`, and `subagents/<child-name>/` when a child is needed.
- Create new files with noclobber (`set -C` or exclusive create); append to reflections; never overwrite or delete. Before rewriting a canonical file or `SKILL.md`, take a dated backup (`backups/<label>-YYYY-MM-DD/` or `versions/SKILL.<YYYY-MM-DD-HHMM>-<label>.md`) and cite it.
- Each iteration is a new file; the older copy goes to `archive/` in the same series folder. Identity is bytes/SHA-256, never a title or filename.
- Logs, reflections and ledger rows are append-only.

### 2. Hosts & disk
- Allocation priority: Mac Studio → Mac Mini → box VM → MacBook Air (last; leave out when maxed). The Mac Studio is the archive host and GbotAR0 git writer.
- Mac Mini: 5 GB free-disk floor; git writes halt below 1 GiB free and stay tiny text/JSON below the floor; never stage large work on the Mini while it is under the floor. Mini never runs the 7B Llama.
- Box VM `/workspace/` is the shared canonical mirror with the Studio (50 GB free, 72% used, at 9:37 AM ET Dec 20). Keep scratch in task-named folders; avoid `dist/`, `build/`, `out/`, `coverage/`, `target/` and dot-cache folders for durable files.
- An unreachable host is WAITING, never assumed current. Timestamp disk readings; Studio free space swings quickly.
- Mini progress must be read on the Mini; box-side `mini-out/` lags because staging is manual.
- Mac shells (`machineId`) may be unavailable in group-room turns; report host checks as pending rather than assuming them.

### 3. Scans & iCloud safety
- Never recursively scan iCloud Drive, `~/Library/Mobile Documents`, `~/Desktop`, or `Desktop - Edgar's …`. Never deep-walk iCloud (550k+ files). Use exact paths, manifests and indexes.
- Never unbounded recursive scans of large archive trees such as `/workspace/regex/CANON_TXT.*`; target only playable files.
- iCloud small docs on the Studio can be `compressed,dataless`: listing is safe, reading downloads. Prefer box mirrors (`/workspace/GbotAR0/apps/`, `/workspace/edgars-ai-applications/`). Copy regular materialized files only (`-type f`), or `cp -P` for symlinks; `cp` follows symlinks and can block on a dataless target.
- Many box repos are mirrors of the same few repos; avoid double counting.

### 4. Timestamps & tool output
- Box file mtimes are unreliable after the Dec 16 bulk copy/restore. Date work by in-file timestamps, git commit dates, ledger rows and live checks.
- Large multi-file reads get truncated by tool output limits; read files one or two at a time or slice with ranges, and print summaries rather than raw dumps.
- From a child run, the transcript reader pointed at "session" reads the child's own session, not the parent's. Don't route around a tool boundary through raw transcript stores; report the coverage gap.
- Check `git ls-files` before saying something is "on the Git tree"; many working files are untracked.

### 5. Git & privacy guards
- `de0la0cruz/GbotAR0` is PUBLIC. `/workspace/GbotAR0/memory/` is gitignored in HEAD. `SOP-Working-With-Edgar.md` is ignored only by the working-tree `.gitignore` privacy-guard block, which was **not yet committed in HEAD** as of 9:37 AM ET Dec 20 — verify with `git check-ignore -v` before trusting any auto-commit hook for that file.
- `apps/regex/` is **not** gitignored, so every file written there must be public-safe and pass a privacy/secret scan.
- Commit only own paths by explicit pathspec, never `git add -A`; secret-scan staged paths before every commit. Never force-push, `reset --hard`, rebase, amend or rewrite history. One git writer per repo at a time. Never merge histories across GbotAR0, AGNG2, Chaucer or sibling app repos.
- Box git had no GitHub push credentials on Dec 18 (`git fetch` worked, `git push` did not); local trees can be diverged from origin. Check divergence before any publish claim.
- Use `GIT_OPTIONAL_LOCKS=0` for read-only git inspection on the Studio.

### 6. Ollama 80/20
- Standing split: local Ollama does ~80% of deep reading, extraction, synthesis and drafting; the agent keeps ~20% for steering, auditing against sources, conflict resolution and assembly. Log host, model, calls, tokens, elapsed time and the measured split.
- Host order for Ollama: Studio (`llama3.3:70b-32k` / `llama3.3:70b`) → Mini (`gemma4:12b`, `think:false`) → box (small Qwen) → Air.
- Use `http://127.0.0.1:11434`, not `localhost`. Read `/api/ps` before calling; reuse a loaded runner with its exact tag and `num_ctx`; never evict another client's model. Studio Ollama has one slot: Codex's 128K `llama3.3:70b` runner takes precedence over the warm keeper.
- Held models: `papa-sancho-abuelito-edgar` stays HELD; 7B only on the Studio on Edgar's word.
- Small models (≤9B) can copy, pad or hallucinate; diff their output against sources and verify quotes from exact source text.
- **Box-local Ollama on 2026-12-20 (checked 9:35 and 9:37 AM ET):** no listener on `127.0.0.1:11434` and no `ollama` binary on the box shell. Do not start or disturb shared services to get it; report the state honestly and synthesize directly. (REGEX `README.md` recorded the same "binary NOT found on the box" on Dec 2.)

### 7. Proof rule & status
- Every state claim carries a receipt: path + bytes + SHA-256, exit code, commit hash, permalink, Cosmos block hash, readback, ledger row. No receipt → PENDING / REPORTED / BLOCKED.
- Closed status set: COMPLETE · EXISTING · PENDING · REPORTED · BLOCKED · HOLD. GREEN/LIVE only with a live receipt.
- Verify public state with the GitHub API / live HTTP checks rather than local clones, which can be stale. A reachable site is not proof the product works.
- A timeout is not a failure receipt; an unknown effect is quarantined, never blindly retried. Duplicate-check before every posting leg.
- iMessage delivery: `chat.db` `is_sent=1`, `error=0`, `transfer_state=5`.

### 8. Children, reuse & peers
- Max 5 child slots per agent. Reuse the existing child with the most context, chosen by playing its activity-log folder; a new launch needs Edgar's explicit authorization (unless Edgar himself orders a launch).
- GbotAR0's 10 child folders (s1–s9 + critical-path-audit) stay as-is until Edgar decides (locked Dec 19).
- Every child's opening brief includes `/workspace/GbotAR0/SOP-Agent-and-Subagent-Activity-Logs-and-Reflections.md`, `/workspace/GbotAR0/500p-summary-playable/PLAYABLE-OLLAMA-INSTRUCTION.md`, and the child's assigned subfolder path.
- `StopSubagent all: true` also propagates stops to peers previously messaged with `priority: true`; use `priority: false` for non-blocking acknowledgements.
- Keep durable memory facts ≤ 500 characters each.

### 9. Non-Grok Bot sessions & routines
- Never stop, kill, restart or disturb Ollama, Codex (incl. tmux), Claude Code, the Mini `ollama-tandem`, launchd daemons, or any process not launched by this lane. Observe launchd only.
- Never touch running production jobs (e.g., the 500-page runners); report progress only.
- Routines stay paused unless Edgar explicitly authorizes resuming the named workflow. Direct owner authorizations in 1:1 chat take precedence over broad relayed summaries.

### 10. Volume One Canon
- `/workspace/GbotAR0/500p-summary-playable/`: query `COMBINED-500P-SUMMARY-2026-12-18.md` by section (`S001`–`S050`), cite section IDs. `bin/canon-bridge.py` (`read`, append-only `write`) and `bin/sync-activity-logs.py` are on-demand; scheduling the sync needs Edgar's authorization.
