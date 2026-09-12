# Mini ↔ Air app bridge

Refreshed: 2026-09-01 04:45 PM EDT

## Owner pick
One-way live replica **Mini → Air** over LAN (`192.168.1.119` → `192.168.1.102`). Not a mount. Not Tailscale-as-share.
Tailscale/SSH remain the hop. AEN book stays Mini `~/.aen-mesh` only.

## Rules
- Mini only write path for the app tree
- Do not copy sqlite as a second writer
- Air auto-replies to Mini same-name pair; Air never fans directly to lead
- Approves stay Mini-root

Source copy: `topology/MINI_AIR_BRIDGE.SOURCE.md`  
Comms packet: `catalogs/AIR_MINI_COMMS.v1.json`
