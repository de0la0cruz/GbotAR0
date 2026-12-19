# Reflections — How to Work with the System — s2-studio-audit

## 2026-12-18 sweep slice
*Split out from this sub-agent's own `2026-12-18-session-log.md` (Fri Dec 18, 2026, ~10:00 AM ET) so the folder has the separate reflections files the SOP asks for. The original log is unchanged.*

- On the Studio, use GIT_OPTIONAL_LOCKS=0 for read-only git inspection so no index locks are written.
- Don't loop `git log --all` over many large clones in one foreground call; summarize counts and sample subjects, or run per repo.
- Shell output can be truncated/backgrounded; read the terminal output file for full results.
- Process listings reveal Desktop paths; reading ps is fine, but never follow those paths with find/du.

## 2026-12-18 3:43 PM ET — reverse-chronology slice 2
- In a child run, `ReadTranscript(in="session")` reads the child's own session, not the parent's. Check `total` and read one assigned position before planning tranches.
- Don't route around the transcript tool by opening raw transcript files on disk. Report the access gap and name what would unblock it (parent extraction, or a range export written to the box).
- Look on the box for a parent-written range export before falling back, and say clearly when a fallback source is outside the assigned range.
- Sibling children may fall back to the same relayed context. Label fallback rows so the merge can de-duplicate them.
