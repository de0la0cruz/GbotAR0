# Reflections — How to Work with the System — s5-p1-productions

## 2026-12-18 sweep slice
*Split out from this sub-agent's own `2026-12-18-session-log.md` (Fri Dec 18, 2026, ~10:00 AM ET) so the folder has the separate reflections files the SOP asks for. The original log is unchanged.*

- Box file mtimes are unreliable (bulk copy/restore on Dec 16). Use git commit dates, log contents, and public GitHub history instead.
- Local clones can be stale; check the public GitHub API before calling a lane idle.
- Lane daily logs only describe what each Grok Bot lane did; work by other sessions can continue during a stop order, so cross-check public artifacts.
- The Mini backward outputs reach the box only by manual staging, so box `mini-out/` undercounts Mini progress.
- Grep for task-key patterns can false-match filenames; check matches before editing.

## 2026-12-18 3:50 PM ET reverse-tranche slice 5
- In a child run, `ReadTranscript(in="session")` reads the **child's own** session. Parent positions like 42210 are out of range and return the child's own messages or empty text; parent ids/names are refused. Check this early and record it in a coverage statement.
- If the parent range can't be read, use the relayed parent-conversation excerpt, tag rows by excerpt order (E-numbers), and say plainly that the assigned positions were not covered. Never present fallback rows as if they came from the assigned range.
- Do not read Relay's raw transcript file on disk to get around the transcript tool. Sibling children reached the same conclusion.
- Verify status on disk before marking DONE (e.g. `test -d 500p-summary-playable/.git` showed the Git/Cosmos step not started).
