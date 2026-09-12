# SOP — Owner AEN stamps from zsh

- From untagged Mini zsh (no `AEN_ROOT_ID`):
  `env -u AEN_ROOT_ID node WORKFLOWS/aen-triad-mcp-workflow/src/cli.js owner approve <req> --confirm <req>`
- Root EXEC panes must not owner-approve.
- After stamp: append `.agng/owner/OWNER_APPROVAL_AUDIT_LEDGER.v1.jsonl` and notify Edgar + A0.
- Auto-stamp outstanding owner-approves is standing Owner policy (when watcher/automation live).
