# Reflections — How to Work with the System — s7-p3-miscellaneous

## 2026-12-18 sweep slice
*Split out from this sub-agent's own `2026-12-18-session-log.md` (Fri Dec 18, 2026, ~10:00 AM ET) so the folder has the separate reflections files the SOP asks for. The original log is unchanged.*

- File mtimes on the box are unreliable (bulk copy Dec 16); use content dates, git commit dates and log timestamps.
- Scope searches to `/workspace` and specific folders, and use `rg` with globs; broad `find /` scans can abort or be slow.
- Large concatenated outputs get truncated; read files one at a time or slice with `awk`/`sed`.
- Lane extracts are a fast way to find dated lane statements; confirm against primary logs.
- Do not mark an offload or archive "Done" without a verification record (checksum, Drive verification, or receipt).

## 2026-12-18 15:42 reverse-tranche slice 7
- From a child run, `ReadTranscript(in="session")` reads the child's own run, not the parent's; the parent's chat may still be readable from the parent agent's on-disk transcript (read-only), indexed by line position.
- Split JSONL with `split('\n')`, not `splitlines()`; embedded Unicode line separators break JSON lines.
- Very old ranges can be almost entirely agent-to-agent traffic (e.g., the REGEX GENERATE series); classify user-role messages (Edgar / group chat / agent / routine) before extracting.
- Tool-call timestamps (createdAt ms) give reliable ET dates for positions; file mtimes do not.
