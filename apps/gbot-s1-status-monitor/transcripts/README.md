# transcripts

Verbatim dump of GbotS1 · Status Monitor (`71dcacc5-05f0-48b3-87eb-cb76043a8653`), captured 2026-12-02 (America/Detroit) with `ReadTranscript`.

How to read it:
1. `gbot-s1-transcript-complete-lines.jsonl` — every JSONL message that was captured in full (valid JSON, no truncation marker).
2. `messages/pos-NNNN.txt` — complete pretty-printed `position=N` reads for long messages and coverage gaps (`char_offset=0` through end).
3. `raw/` — original window pages returned by `ReadTranscript` (used where the ~48 KB page cap truncated long lines).
4. `fills/` — remainder slices named by the official `position` / `char_offset` omission markers.
5. `COVERAGE.md` — what was captured and how the pieces fit together.

Tool results inside the transcript remain wrapped in the platform's untrusted-data markers, as returned.
