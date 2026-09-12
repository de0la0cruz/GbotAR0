# WRITE_FORWARD lane_send — IR lever (not kernel inject)

**Card:** `cards/LANE.md` · **CLI:** `gbotar0 lane-send` · **MCP:** `lane_send` / `lane_receipt`  
**Catalog:** `config/instructions/CATALOG.json`  
**Loop:** Bot names a card → Mac `lane-send` (spool) → `land` → `tty-inject` / `write-inject`.  
**Buried machinery:** `route send` / `dev send` are not face land. Do not paste.  
**Last hop:** `gbotar0 tty-inject <LANE>` types that same outbox TTY (`also_inbox=false`). Tail must prove the card. typed ≠ ExecutionReceipt. ER present → `land` STOP. Never re-type.

Vocal lanes: A0 C0 G0 A1 A3 C1 C2 G1 G4. Silent: A2 C3 G2 G3.  
Automation: `config/instructions/WAVE.STANDING.json` — depends/unlocks, concurrent start, join on ExecutionReceipt. Not a DM.

```
gbotar0 lane-wave --dry-run
gbotar0 lane-pulse
gbotar0 lane-pulse --repair
gbotar0 lane-join
```

```
gbotar0 lane-send C0
gbotar0 lane-send APORIA
gbotar0 lane-send MOVE --lane G1
gbotar0 lane-send S13_GATE_4 --dry-run
gbotar0 lane-receipt A1
gbotar0 tty-inject C0 --dry-run
gbotar0 tty-inject C0
```

Default commits. `--dry-run` packages only. Predicates reuse `route inject`. Children do **not** go through the triad-only inject script; they use `route send` / `send_raw`.

Bot speaks only when `escalate=true` (did not land). `INJECTED ≠ DONE`. Kernel `wf inject` stays forbidden on the Relay socket.  
After a committed land, Mini fans one IR_LAND_POINTER into that lane's incoming sink. Pointer ≠ CLI. spool ≠ turn.  
`tty-inject` is the Owner-gated hop from that spool to a TTY type. Do not mint a second card. Do not `--unpark`.
