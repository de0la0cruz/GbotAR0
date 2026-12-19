# Reflections — How to Work with the System — s6-p2-applications

## 2026-12-18 (backfilled)
- Verify public state with the GitHub API and Pages HTTP checks rather than local clones, which can be stale or diverged.
- DNS resolving does not mean a site serves; check HTTPS before calling a site live.
- Check port assignments across services (Discerner vs coordination-loop job server on Studio 8795) before recommending a resume.
- Status words like "Done / partly waiting" should be normalized to the four master-list statuses so counts add up.

## 2026-12-18 ~3:50 PM ET (reverse-tranche slice 6)
- In a child run, `ReadTranscript(in="session")` reads the child's own session, not the parent's. If positions come back empty, look for the parent transcript copy on disk (e.g. `/home/box/agent-data/agent-transcripts/<id>/<id>.jsonl`, where the line index equals the position) and read it read-only.
- For long ranges, pull only user turns and assistant reply text into scratch files, pair each user turn with its last reply, then compact to one line per turn. That keeps reverse reading bounded without writing out the whole session.
- Status in a historical slice means status at the slice's end, not today. Label it that way so the master synthesis doesn't treat old RUNNING items as current.
- Many Edgar turns are bare commands ("triad-status", "retry"). Group runs of them into one task row instead of one row per command.
