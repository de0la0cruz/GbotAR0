# Task 16 — run-lib.sh empty NODE_BIN in run_play

| Field | Value |
|---|---|
| Number | 16 |
| Status | done |
| Owner | EmailOps |
| Dependencies | #9 |
| Parallel | true |
| Priority lane | P2 |
| Allocated slots | 0 |
| Last updated | 2026-12-03 12:48 PM ET |
| References | scripts/run-lib.sh, SOP.md §10 |

## Notes
Minor fix: scripts/run-lib.sh initializes NODE_BIN empty and defines find_node, but run_play invokes "$NODE_BIN" without calling find_node first, so plays fail when NODE_BIN is unset. Call find_node (or otherwise resolve node) before any run_play use of NODE_BIN. Keep this as a tracked item until the fix is verified with --check. [2026-12-03 12:48 PM ET] run-lib.sh resolves Node once at load; ./run.exe --list and master-task-list/run.exe --list verified with a minimal PATH and no NODE_BIN.

## History (append-only)
- 2026-12-03 12:25 PM ET — queued — filed from 2026-12-03 pending critical-task backlog; write-forward add
- 2026-12-03 12:48 PM ET — done — run-lib.sh resolves Node once at load; ./run.exe --list and master-task-list/run.exe --list verified with a minimal PATH and no NODE_BIN.

_Generated from master-task-list.json (write-forward). Back to [index](../MASTER-TASK-LIST.md)._
