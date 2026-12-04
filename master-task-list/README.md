# master-task-list (top-level, GAR-77)

GbotAR0 master task list in the **Chaucer formulation**, merged with the recovered undelivered ledger. Write-forward only.

| File | Purpose |
|---|---|
| `MASTER-TASK-LIST.md` | Primary edition: counts, Today (Dec 3, newest first), Open register in priority order, Completed, Newly recovered, Annexes |
| `master-task-list.json` | Machine source of truth (items, Discerner class, priority, counts) |
| `FORMULATION.md` | The Chaucer formulation, cited to source paths + SHA-256, and how GbotAR0 adopts it |
| `schema/master-task-list.schema.json` | JSON Schema for the JSON file |
| `chaucer-source-excerpt/` | Structural verbatim excerpts from Chaucer's master and agent task lists |
| `SHA256SUMS` | Checksums for every file here (Studio and box are byte-identical) |

Relation to `apps/master-task-list/` (GAR-61): that app and its `append-task.js` are untouched; all 52 of its tasks are carried here with Dec 3 status updates. Ledger: `../recovered-ledger/`.
Builders (`build_ledger.py`, `build_master.py`) are in `../recovered-ledger/_work/`.
Never touch `AG_NG_GITHUB_TOKEN`. Do not write into `voice-memo-bot`; its copy of the formulation is staged at `/workspace/voice-memo-bot-staging/MASTER-TASK-LIST-FORMULATION.md`.
