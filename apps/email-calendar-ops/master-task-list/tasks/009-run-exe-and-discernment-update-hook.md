# Task 9 — run.exe and discernment-update hook

| Field | Value |
|---|---|
| Number | 9 |
| Status | in-progress |
| Owner | EmailOps |
| Dependencies | none |
| Parallel | true |
| Priority lane | P2 |
| Allocated slots | 0 |
| Last updated | 2026-12-03 12:25 PM ET |
| References | — |

## Notes
POSIX run.exe at app root and nested sub-apps; discern-update.js via Discerner :8795 or local Ollama. Every new app/sub-app must ship run.exe. [2026-12-03 12:25 PM ET] Related fix filed as task 16: scripts/run-lib.sh run_play uses NODE_BIN without calling find_node first, so an empty NODE_BIN breaks play execution. Do not treat that fix as already done.

## History (append-only)
- 2026-12-03 10:34 AM ET — in-progress — created
- 2026-12-03 12:25 PM ET — in-progress — Related fix filed as task 16: scripts/run-lib.sh run_play uses NODE_BIN without calling find_node first, so an empty NODE_BIN breaks play execution. Do not treat that fix as already done.

_Generated from master-task-list.json (write-forward). Back to [index](../MASTER-TASK-LIST.md)._
