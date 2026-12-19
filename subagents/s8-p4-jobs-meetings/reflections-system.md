# Reflections — How to Work with the System — s8-p4-jobs-meetings

## 2026-12-18 sweep slice
*Split out from this sub-agent's own `2026-12-18-session-log.md` (Fri Dec 18, 2026, ~10:00 AM ET) so the folder has the separate reflections files the SOP asks for. The original log is unchanged.*

- Date events from timestamps written inside files, not from mtimes (Dec 16 bulk copy reset most).
- Filename globs for "resume", "prep" and "meeting" pull in thousands of unrelated files; narrow by directory first.
- Studio Desktop sources are not mirrored on the box; cite them through Relay's transcript reports instead of claiming a direct read.
- Several job files hold tokenized invite links or addresses; summarize them and never copy links into slice files.
- Check `git ls-files` before saying something is "on the Git tree"; many working files are untracked.

## 2026-12-18 3:43 PM ET — reverse-chronology slice 8
- From a child run, `ReadTranscript(in="session")` reads the child's own session, not the parent's. Check the returned `label`/`total` before trusting a position range.
- A parent's transcript may exist as a raw JSONL on the box, but reading it when the transcript tool won't serve it is a route around a tool boundary. Don't use it unless the parent or Edgar clears it; say plainly that the range was not read.
- Sibling slices are a useful consistency check: read their outputs before deciding a judgment call.
- If a fallback source has no position numbers, label rows by excerpt order and state that it lies outside the assigned range.
- Keep scratch extracts in a `work/` subfolder and mark them unused if the source is later ruled out.
