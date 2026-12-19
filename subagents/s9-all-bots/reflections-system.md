# Reflections — How to Work with the System — s9-all-bots

## 2026-12-18 sweep slice
*Split out from this sub-agent's own `2026-12-18-session-log.md` (Fri Dec 18, 2026, ~10:00 AM ET) so the folder has the separate reflections files the SOP asks for. The original log is unchanged.*

- Check source coverage before summarizing: list folders and dates first. The daily-logs folder starts Dec 17, so a 3-week lane audit needs the handover digests too.
- Large digest transcripts blow past tool output limits; extract relevant lines with a script and read in slices.
- Keep scratch in a task-named folder, never in dist/build/out/coverage/target or dot-cache folders.
- Write-forward only; label supplementary sources explicitly so the synthesizer can weigh them.

## 2026-12-18 reverse-chronology slice 9 (~3:48 PM ET)
- From a child run, `ReadTranscript(in="session")` reads the child's own session, not the parent's. Check `total` first; if it is tiny, the parent history is not reachable through the tool.
- The saved Relay chat JSONL under `/home/box/agent-data/agent-transcripts/3995d7b1-…/` lines up with transcript positions by line index. Confirm the boundary against a sibling's extract before trusting it.
- Don't dump whole slices into context: extract with a script into `work/`, separate Edgar's `[tNu]` messages from agent/routine wakes, shorten each line, and read in bands.
- Watcher "Clean look" lines and `__sand_tool__` updates are noise; filter them out before reading sends.
- Group repeated acks ("Ok") into the task they belong to; judge status as of the slice boundary and say so.
