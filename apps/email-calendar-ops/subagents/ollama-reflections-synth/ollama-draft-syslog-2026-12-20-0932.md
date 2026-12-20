### How to Work with the System
* Always verify relayed directives against primary files on disk and `GbotAR0 · Relay` transcript before saving standing behavior rules.
* Keep `UpdateMemory` facts concise (under 500 characters per fact) for clean writes.
* Use `priority: false` for non-blocking acknowledgements to `GbotAR0 · Relay`.
* Note that `StopSubagent all: true` also stops peers previously contacted with `priority: true`.
* Never touch non-Grok Bot sessions (Ollama, Codex, tmux, launchd) and never delete without Edgar's approval.
* Maintain `WRITE_FORWARD` discipline: create new timestamped session files exclusively and never overwrite or delete prior logs.
* Query Volume One Canon by section (`S001`–`S050`) and topic keywords, citing `S###` numbers.
* Include both the Activity Logs SOP path and Volume One Canon rule in every sub-agent's opening brief.
* Keep host and service boundaries: route Studio/Mini/Air host acts through `GbotAR0`.
* Verify public state with the GitHub API and Pages HTTP checks rather than local clones.
* Check port assignments across services before recommending a resume.
* Status words should be normalized to master-list statuses for accurate counts.
* Always recompute tier counts by script after editing status cells.
* Box git has no GitHub credentials; `git fetch` works, but `git push` does not.
* After `git fetch`, check divergence before publishing claims.
* Use separate processes for background tasks to prevent resource exhaustion.
* Plan and ensure all planned outputs are completed before the audit ends.
* Use a dedicated machine for critical tasks like audits to avoid resource contention.
* Ensure all connections are fully configured and accessible.
* Always verify synthetic outputs against original source files.
* Implement robust error handling and logging for background processes.
* Monitor and manage background processes carefully.
* Use `GIT_OPTIONAL_LOCKS=0` for read-only git inspection on the Studio.
* Don't loop `git log --all` over many large clones in one foreground call.
* Shell output can be truncated/backgrounded; read the terminal output file for full results.
* Process listings reveal Desktop paths; reading `ps` is fine, but never follow those paths with `find`/`du`.
* Date events from timestamps written inside files, not from mtimes.
* Filename globs for "resume", "prep", and "meeting" pull in thousands of unrelated files; narrow by directory first.
* Studio Desktop sources are not mirrored on the box; cite them through Relay's transcript reports.
* Check `git ls-files` before saying something is "on the Git tree".
* Many job files hold tokenized invite links or addresses; summarize them and never copy links into slice files.
* Keep scratch extracts in a `work/` subfolder and mark them unused if the source is later ruled out.
* Never deep-walk iCloud "Edgar's AI Applications"; use top-level `ls -lO` or bounded `find` with timeout.
* `cp` of a symlink follows it and can block on a dataless target; copy regular materialized files only (`-type f`), or use `cp -P` for links.
* On Mini/Air, `~/.edgar-mirror/autocommit-all.sh` points at `~/Desktop/GbotAR0`, which is gone; check repo log mtimes, not the stamp.
* `zsh` on the Macs rejects unquoted heredoc tricks; pipe scripts via `python3 -u - <<'PY'`.
* Always verify status on disk before marking DONE.
* Keep `StopSubagent(all: true)` in mind when standing down; it also cancels recent peer handoffs.
* Never publish, post, reply, or DM on X without Edgar's explicit OK.
* Give Edgar one short readiness summary and a clean multiple-choice card.
* Always check routine state and respect direct owner authorizations.
* Keep all writes `WRITE_FORWARD` and avoid touching host trees directly.
* When Volume One Canon goes live, query by section (`S001`–`S050`) rather than loading the full markdown linearly.
* Keep `StopSubagent (all: true)` in mind during stand-downs; verify what is running before/after.
* Always state exact timestamps in America/Detroit ET.
* Never extrapolate a single-routine resume to unrelated paused routines.
* Always ask Edgar directly with a one-tap question card when another agent relays a new standing rule.
* Honor stop and stand-down orders strictly; start zero new work and keep all routines paused until Edgar explicitly authorizes resuming.
* Use Volume One Canon via section-indexed lookups (`S001`–`S050`) rather than linear reads.
* Pass both the Activity Logs SOP and Volume One Canon instructions to every sub-agent spawned in future work.
* Always verify relayed directives against primary files on disk and `GbotAR0 · Relay` transcript.
* Keep durable `behavior` memory entries concise (<= 500 characters per fact).
* Note that `StopSubagent(all: true)` also delivers a stop to recently messaged peer agents.
* Keep GbotX1's local repo strictly `WRITE_FORWARD` with zero deletions.
* Private lanes: status only.
