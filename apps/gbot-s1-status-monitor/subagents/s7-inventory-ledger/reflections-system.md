# s7-inventory-ledger — Reflections: How to Work with the System

- 2026-12-20 10:22 AM ET — Aphorism Reel canonical home is the Mac Mini (~/Desktop/Aphorism Reel, records/ holds per-reel posts and ledgers); the box holds only the manifest stub and canon-text exports. Counts cannot be verified from the box.
- 2026-12-20 10:22 AM ET — Spark Comic Reels evidence on the box is REGEX canon-text exports (regex-canon-txt v1, regex v2); the media packet lives on the Studio (~/Desktop/AGNG2/AGNG Spark Comic Reels 11560 20261120). Use exact paths, never recursive Desktop/iCloud scans.
- 2026-12-20 10:22 AM ET — STOP files exist in box copies of agng-posting state/control while a Dec 5 note says they were cleared; treat as unresolved until live host state is checked.
- 2026-12-20 10:22 AM ET — Ledger hash rule: entry_hash = sha256 of canonical JSON (sorted keys, compact separators, UTF-8) of the block excluding entry_hash; prev_hash of block n = entry_hash of block n-1. Create new files with O_EXCL (noclobber).
- 2026-12-20 10:22 AM ET — Sibling child s7-ollama-reflections writes concurrently; never touch its files.
