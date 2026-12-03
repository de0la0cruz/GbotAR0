# Task 8 — Mac Mini disk cleanup to restore 5 GB free-disk floor

| Field | Value |
|---|---|
| Number | 8 |
| Status | blocked |
| Owner | GbotAR0 |
| Dependencies | none |
| Parallel | false |
| Priority lane | P0-e |
| Allocated slots | 1 |
| Last updated | 2026-12-02 7:30 PM ET |
| References | GAR-38, GAR-49 |

## Notes
Priority lane (e). Mini had 911 MiB free of 460 GiB (95% used) at 7:21 PM ET; floor is 5 GB and git writes halt under 1 GiB. Unblocks qwen2.5-coder:7b (4.7 GB) + qwen CLI + Mini git writes. Candidates: .agng/aen-production-unpark 4.2 GB after zip verification; tmp_pack_* 6.71 GB after approval. Zero deletions until verified copy and Edgar approval.

## History (append-only)
- 2026-12-02 7:30 PM ET — blocked — seeded by GAR-61 from live-call requests, standing archive, queue state and 8h/1000 gleaning

_Generated from master-task-list.json (write-forward). Back to [index](../MASTER-TASK-LIST.md)._
