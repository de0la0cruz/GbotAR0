# GbotS1 transcript dump coverage

Captured 2026-12-02 (America/Detroit) via `ReadTranscript(in: "71dcacc5-05f0-48b3-87eb-cb76043a8653")`.

`ReadTranscript` paginates and truncates long messages (about a 48 KB page cap). This directory keeps the original window pages, the official remainder fills, and complete per-position pretty-printed reads so the captured text is not lost.

The live transcript grew while the dump ran (window headers progressed from `of 130` to `of 158`). Later messages after the last captured window may exist in the live chat and are not in this snapshot.

Positions that returned "No message with text to read" via `position=N` (0, 98, 144, 148) are recorded under `messages/*.NO-TEXT.txt`. Where those positions still appeared in JSONL windows, the window text is in `raw/`.

`store.db` from the agent profile was inspected read-only and excluded: its transcript table was empty, and its metadata contained a store encryption-key field that is never copied into this tree.
