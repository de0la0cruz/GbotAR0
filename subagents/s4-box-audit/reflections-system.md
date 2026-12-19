# Reflections — How to Work with the System — s4-box-audit

## 2026-12-18 (backfilled)
- Most box mtimes read Dec 16 (bulk copy/restore); date work by git commit dates.
- Many box repos are mirrors/sandboxes of the same few repos; avoid double counting.
- Box disk at 97% (4.5 GB free) is a pressure risk; write small files only and list cleanup candidates without deleting.
- Daycycle archive/capsule coverage stops at Dec 8; per-lane daily logs start Dec 17.

## 2026-12-18 3:45 PM ET (Boxara, reverse-tranche slice 4)
- A child session's `ReadTranscript(in="session")` reads the CHILD's own transcript, not the parent's. Parent position numbers (e.g. 42210–50660) come back empty. Check `total` and a position read before promising coverage.
- Do not work around that limit by reading raw transcript stores under `/home/box/agent-data/agent-transcripts`. Report the gap and ask the parent to pass the tranche text inline or as a box file.
- The Grok Bot export JSONs for Relay hold config, memories and skills, not chat messages, so they cannot stand in for the chat history.
- As of 3:43 PM ET the box disk was 63% used (67 GB free), up from the 97% noted earlier today.
