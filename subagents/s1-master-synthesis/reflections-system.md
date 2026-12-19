# Reflections — How to Work with the System — s1-master-synthesis

## 2026-12-18 first pass (backfilled)
- The first draft was built from Dec 17–18 logs and earlier registers; it carried stale figures (Apple feed "154", Bluesky "720/1000", "waiting on Edgar for Medix preferences", edgardelacruz.com "NXDOMAIN"). Always reconcile a draft against fresh slice audits and live public artifacts before calling it final.
- Box file mtimes are unreliable (Dec 16 bulk copy/restore); date work by git commits and in-file timestamps.
- Both git trees (`GbotAR0` main and `master-task-list` branch) are diverged from / ahead of their origins; commit only own paths by explicit pathspec, never `git add -A`.

## 2026-12-18 consolidation pass
- Tool output truncates large multi-file reads; read long slices with `sed -n` ranges, one or two files at a time.
- Always recompute tier counts by script after editing status cells; my first manual count was off by one in P3 and P4.
- Box git has no GitHub credentials (`could not read Username`); `git fetch` works, `git push` does not. The GitHub connector `pushFiles` publishes files as a new commit on remote main without force — but it does not sync the local branch, so local main stays diverged.
- After `git fetch`, `origin/main` had moved far ahead (behind 73 locally); check divergence before any publish claim.
- The `master-task-list-branch` worktree has no git identity; commit with per-command `-c user.name/-c user.email` matching earlier commits rather than changing global config.
- Device mirrors: base64 over the machine shell works for ~40 KB files; write only if the target does not exist, then verify sha256.
- Mini backward progress must be read on the Mini (`~/relay-work/final-500p-mini-out/`); box `mini-out/` lags.

## 2026-12-18 3:45 PM ET reverse-tranche slice 1
- For a child run, `ReadTranscript(in="session")` points at the child's **own** session, not the parent's. Parent position numbers (e.g. 76013) then fall outside it and just return the child's few messages. `in="<parent id/name>"` is refused.
- When the parent range can't be read, say so plainly in the output's coverage statement, use the relayed parent-conversation excerpt, and label rows by excerpt order rather than inventing positions. Don't read raw transcript stores on disk to get around the tool.
- Long relayed excerpts get truncated in tool output; slice them by character offsets in code and print the parts you need.
- Check status claims against disk (e.g. `test -d <folder>/.git`) before marking a task done.
