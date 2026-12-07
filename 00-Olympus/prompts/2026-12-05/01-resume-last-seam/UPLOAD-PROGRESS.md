# Item 01: Google Drive upload progress

**Status (2026-12-07 11:20 EST): running. 39 of 45 quarantine parts verified on Drive** (Drive MD5 and size match the local zip, every entry CRC-checked). 6 parts left, 60.0 GB before zipping.

Since 2026-12-06 09:30 the uploads run on the owner's own Google OAuth client instead of rclone's shared one, which Google had been throttling (403 rateLimitExceeded). A watcher starts a new pass whenever none is running; this file is refreshed every 3 newly verified parts. Counts only: no file names or personal data.

| Time | Verified | Parts left | Uploaded (zip) | Left (before zip) |
|---|---|---|---|---|
| 2026-12-06 09:51 EST | 33 of 45 | 12 | 2.7 GB | 70.3 GB |
| 2026-12-06 10:12 EST | 36 of 45 | 9 | 4.8 GB | 68.1 GB |
| 2026-12-07 11:20 EST | 39 of 45 | 6 | 11.9 GB | 60.0 GB |

**Cosmos:** task `desktop-dedup-2026-12-05` (a TaskEvent per milestone on `claude-bridge-ledger-1`).
