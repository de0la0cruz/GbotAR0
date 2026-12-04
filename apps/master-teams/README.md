# apps/master-teams — Unified Master Teams (rhizome link)

Pointer into the standalone [master-teams](https://github.com/de0la0cruz/master-teams) hub (`f6f1ffb`) and the three independent team trees:
- [`master-team-1`](https://github.com/de0la0cruz/master-team-1) `b9830db` — ledger `master-team-1-ledger-1` VALID h=1 tip `2c6fd81898e2` → `master-team-1/`
- [`master-team-2`](https://github.com/de0la0cruz/master-team-2) `e17cb95` — ledger `master-team-2-ledger-1` VALID h=1 tip `7ad29ba47c22` → `master-team-2/`
- [`master-team-3`](https://github.com/de0la0cruz/master-team-3) `5dfb6dd` — ledger `master-team-3-ledger-1` VALID h=1 tip `01d0c190ae76` → `master-team-3/`

## Play
`./run.exe --list | --status | --sync-check | --scan | --verify | --ollama "<prompt>"` (delegates to `~/Desktop/bot-repos/master-teams` or `/workspace/bot-repos/master-teams`; Ollama default `http://127.0.0.1:11434`). Each `master-team-N/run.exe` delegates to its own tree.

Separate repos, links by manifest only — no submodules, no merged histories. Write-forward, zero deletions, zero secrets/PII.
