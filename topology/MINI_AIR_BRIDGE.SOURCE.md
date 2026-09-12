# Mini→Air application bridge

Owner 2026-08-26 1:42 PM ET. Broader than AEN mirror.

## Diagnosis
Two worktrees created the disconnect. Air Codex WT is stale (2026-07-13 tree, mtime Aug 21). Mini Desktop WT is origin (live Aug 26). Air also has a short stub at Desktop/openai-codex-execution-prompt-ag-ng-2 (Relay SOP write 12:08, not a real tree). Two AEN sqlite files at the same home path, different books.

## Decision
Share the entire application, not only the chain. Mini origin. Air replica or mount of the same worktree. AEN publishes against that tree. Air must not use the old tree or the Aug-21 sqlite as the book. This is also the backup host if Mini dies.

## Shape
- Origin: Mini `/Users/edgardelacruz/Desktop/openai-codex-execution-prompt-ag-ng-2`
- Air live path: mount or one-way mirror of that folder (not the 2026-07-13 clone)
- AEN_MESH_DB: one book, Mini origin. Air MCP/CLI point at the shared book after recanon lands. Never Air `~/.aen-mesh/state/aen-continuity.sqlite3` (Aug 21).
- Park Air old WT and old book (rename/quarantine) so they cannot be mistaken for live.
- Updates Mini → Air as an app bridge (every tree+state update). Air writes that must land on the chain go through Mini origin or the shared book, not a second writer on a copied sqlite.
- Six-root recanon (M-A0…A-G0) still lands first. Do not start the copy/mount until Owner is told it landed.

## Do not
- Two live git writers + two sqlite writers on unsynced copies
- Cargo-cult rsync of `~/.aen-mesh` while Air still has AEN_ROOT_ID=C0 in shared Codex config
- Activate S12/12.5, stamp req_62ea98e0 or req_de6419cf, Relay attest

HOLDs still bind.


## Pick (Owner 1:53 PM ET)

One-way live replica Mini → Air over LAN (`192.168.1.119` → `192.168.1.102`). Not a mount. Not Tailscale as the file path. Tailscale stays the hop wire.

Why: git + two Agentastic writers + sqlite on SMB/sshfs lock and stall. A mount dies if Mini dies, so it is not the backup host. Replica keeps Air on local disk. Mini remains the only write path. Air hops SSH and auto-replies. Mini publishes AEN. Park Air `Codex/2026-07-13` WT and Air Aug-21 sqlite.

Do not start the replica until six-root recanon lands.


## Owner go 2026-08-26 1:57 PM ET

Start the replica after six-root recanon lands. Notify Owner when the full replica is live.

- One-way LAN rsync Mini `192.168.1.119` → Air `192.168.1.102`
- Source: Mini `/Users/edgardelacruz/Desktop/openai-codex-execution-prompt-ag-ng-2`
- Dest: Air `/Users/edgardelacruz/Desktop/openai-codex-execution-prompt-ag-ng-2`
- Park first: Air `/Users/edgardelacruz/Desktop/Codex/2026-07-13/openai-codex-execution-prompt-ag-ng-2` and Air `~/.aen-mesh/state/aen-continuity.sqlite3`
- Mini only write path. Air hops SSH, auto-replies. Mini publishes AEN.
- No mount. No second sqlite writer.
