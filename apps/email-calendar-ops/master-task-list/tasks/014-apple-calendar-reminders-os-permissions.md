# Task 14 — Apple Calendar Reminders OS permissions

| Field | Value |
|---|---|
| Number | 14 |
| Status | blocked |
| Owner | EmailOps |
| Dependencies | #4, #5 |
| Parallel | true |
| Priority lane | P1 |
| Allocated slots | 0 |
| Last updated | 2026-12-03 12:25 PM ET |
| References | SOP.md §3–5 |

## Notes
Observed 2026-12-03: Apple Calendar read/write and Reminders read/write device tools report needs_permission on Mac Studio, Mac Mini, and MacBook Air. This blocks live calendar writes and T−5 reminder creation on those hosts. File [BLOCK:PERMISSION] until OS permission is granted on each host. No credentials in git.

## History (append-only)
- 2026-12-03 12:25 PM ET — blocked — filed from observed device-tool state 2026-12-03; [BLOCK:PERMISSION] Calendar and Reminders on Studio, Mini, and Air

_Generated from master-task-list.json (write-forward). Back to [index](../MASTER-TASK-LIST.md)._
