# AEN topology (Relay view)

Refreshed: 2026-09-01 04:39 PM EDT

## Seats
- **Live book roots (GREEN):** Mini M-A0, M-C0, M-G0 only are necessary and sufficient.
- Air roots may attest as hexad bonus; Air down never makes triad NOT_GREEN.
- GbotAR0 / Relay is **not** a root and does **not** attest.

## Book
- Path: `~/.aen-mesh/state/aen-continuity.sqlite3` on Mini
- Backup: iCloud snapshot-only `CloudDocs/ag-ng-2-backups/aen-book/` (not a second writer)

## CLI (host / untagged zsh)
```bash
cd /Users/edgardelacruz/Desktop/openai-codex-execution-prompt-ag-ng-2
env -u AEN_ROOT_ID node WORKFLOWS/aen-triad-mcp-workflow/src/cli.js status
env -u AEN_ROOT_ID node WORKFLOWS/aen-triad-mcp-workflow/src/cli.js owner approve <req> --confirm <req>
```

## Law
No AEN work order begins without attestation and triad GREEN. Attestation-then-GREEN is step zero of every wave.
