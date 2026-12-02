# Profile dump notes (2026-12-02, America/Detroit)

Source: `/home/box/agent-data/agents/71dcacc5-05f0-48b3-87eb-cb76043a8653/`

Included:
- `profile.json` — agent name, description, harness (no secrets)
- `settings.json` — `{ "notifyOnAgentUpdates": true }` (no secrets)

Excluded (deliberate, SOP-GitArchitecture secret scan):
- `store.db`, `store.db-shm`, `store.db-wal` — SQLite store. Inspected read-only: `transcript_entries` 0 rows, `blobs` 0 rows, `automation_completion_inbox` 0 rows. The `kv` metadata table contained a store encryption-key field; that value is not copied into this dump or into git.
- `assets/` and `attachments/` — empty directories at dump time.

Agent id: `71dcacc5-05f0-48b3-87eb-cb76043a8653`
