# Cosmos real-time writer (cosmos_rt)

Added 2026-12-04 (Edgar, 8:19 PM ET: "make sure Cosmos updates in real time in every application").

* `cosmos_rt.py run` - one cycle. For every app in `registry.json` it digests the app's tracked tree (the ledger and
  SHA256SUMS lines are excluded, so its own appends never retrigger it) plus working-tree changes. When the digest changes
  (at most once per 300 s per app) it appends a **double ledger** pair to that app's own Cosmos chain:
  1. the concrete source action (host, head, tree id, changed-file count, sha256 of the changed-file list), and
  2. a one-sentence dated summary of the same action,
  both sharing one `actionId` (second entry's `prev_hash` = first entry's `hash`).
* Append-only: it refuses to touch a chain whose hash chain does not verify, re-verifies the whole chain in memory before
  writing, writes under a per-ledger file lock, and never rewrites, deletes or reorders an entry.
* No file names are written to entries (counts and hashes only). It does not push: the existing 5-minute commit/push loops carry the ledger files.
* `cosmos_rt.py init-subapps` - creates missing sub-app ledgers (genesis pair); refuses to overwrite an existing file.
* `cosmos_rt.py verify PATH...` - read-only; prints VALID only when every hash reproduces and every `prev_hash` links.
* Runs on the Studio (base approval host) from launchd `com.edgar.cosmos.rt` (300 s). Mini/Air/box receive the ledgers by the
  existing mirror/git paths (no second writer, to avoid forks).
* Never written: AGNG2 and Fotos - Fam (pointer-only), `claude-backend-bridge` (keeps its own hook writer).
* State/logs: `~/.cosmos-rt/{state.json,status.json,rt.log}` (outside every repo).
