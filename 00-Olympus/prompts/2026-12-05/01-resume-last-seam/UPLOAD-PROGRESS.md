# Item 01: Google Drive upload progress

**Status (2026-12-08 07:01 EST): complete, every part verified. 47 of 47 quarantine parts verified on Drive** (Drive MD5 and size match the local zip, every entry CRC-checked). 0 parts left, 0.0 GB before zipping.

How it runs:
- Since 2026-12-06 09:30 uploads use the owner's own Google OAuth client. Google had been throttling rclone's shared client (403 rateLimitExceeded).
- Several rclone streams run in parallel.
- A one-owner claim per part means no part is uploaded twice, and every zip lands in the one Drive folder.
- A second engine, Google Drive for desktop, is built but paused. On 2026-12-07 it cancelled both parts it was given, and rclone took them back.
- The watcher, the dashboard and the semantic step run as login agents, so they resume after a reboot.

Still to come: the semantic part, text near-duplicates that two local models both judge duplicates. It waits until the shared Ollama is free.

This file is refreshed every 3 newly verified parts. It holds counts only, no file names or personal data.

| Time | Verified | Parts left | Uploaded (zip) | Left (before zip) |
|---|---|---|---|---|
| 2026-12-06 09:51 EST | 33 of 45 | 12 | 2.7 GB | 70.3 GB |
| 2026-12-06 10:12 EST | 36 of 45 | 9 | 4.8 GB | 68.1 GB |
| 2026-12-07 11:20 EST | 39 of 45 | 6 | 11.9 GB | 60.0 GB |
| 2026-12-08 07:01 EST | 47 of 47 | 0 | 71.0 GB | 0.0 GB |

**Cosmos:** task `desktop-dedup-2026-12-05` (a TaskEvent per milestone on `claude-bridge-ledger-1`).
