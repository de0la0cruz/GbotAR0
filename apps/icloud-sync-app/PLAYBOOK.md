# iCloud Sync App (`icloud-sync-app`)

Backend delta-sync application for Edgar de la Cruz. Automatically mirrors updated files from Mac Studio (canonical hub, fed by the 4-host Git mesh across Studio, Mini, Air, and Box) into iCloud Drive via local CloudDocs filesystem deltas (`rsync -a --update`, zero deletions, zero frontend/browser overhead).

## Scope
- `~/Desktop/Chaucer` -> `iCloud Drive/Chaucer`
- `~/Desktop/GbotAR0` -> `iCloud Drive/04 Workbench/Projects and Apps/GbotAR0`
- `~/Desktop/bot-repos/*` (all 9 standalone bot apps) -> `iCloud Drive/04 Workbench/Projects and Apps/bot-repos/*`
- `~/Desktop/openai-codex-execution-prompt-ag-ng-2` (AGNG2 control layer, docs, `realtime/`, `run.exe`, and sub-app source excluding `node_modules`/`.git`/huge artifacts) -> `iCloud Drive/AGNG2` (private iCloud/local only; never public GitHub)
- Independent Desktop apps (`AGNG-Posting`, `AGNG Mistral`, `Mistral-AGNG2`, `gbotar0-status-tracker`) -> `iCloud Drive/04 Workbench/Projects and Apps/Desktop-Apps-Backup/`

## How to play
1. Inspect status with local Ollama: `./run.exe status`
2. Preview backend delta sync: `python3 ./sync_icloud.py --dry-run`
3. Execute backend delta sync: `python3 ./sync_icloud.py --apply`
4. Verify Cosmos double-ledger: `python3 ./sync_icloud.py --verify`

## Rules
- Write-forward only: NEVER pass `--delete` to `rsync`.
- Never copy `.git`, `node_modules`, `__pycache__`, `.venv`, `.env`, or bulky media >25 MB on background passes.
- Every real sync appends a paired double-ledger block (action + one-sentence dated summary sharing an `actionId`) to `ledger/cosmos_chain.jsonl` (`icloud-sync-ledger-1`).
