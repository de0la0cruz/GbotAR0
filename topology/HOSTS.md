# Host topology

Refreshed: 2026-09-01 04:39 PM EDT

## Canon rule
**Mini is origin.** Air is ancillary. GbotAR0's computer holds a one-way mirror of this package only.

| Host | LAN | Tailscale | Role |
|---|---|---|---|
| Mini | MINI_LAN_IP | MINI_TAILSCALE_IP | Canonical worktree + live AEN book |
| Air | AIR_LAN_IP | AIR_TAILSCALE_IP | Mirror workplace / complement pens |
| GbotAR0 computer | (box) | — | Package mirror `/home/box/GbotAR0` |

## Paths
- Worktree: `/Users/edgardelacruz/Desktop/openai-codex-execution-prompt-ag-ng-2`
- AEN book: `~/.aen-mesh/state/aen-continuity.sqlite3` (Mini only)
- REGEX SOURCE: `/Users/edgardelacruz/Desktop/openai-codex-execution-prompt-ag-ng-2/REGEX SOURCE`
- GENERATIONS (S12): `/Users/edgardelacruz/Desktop/openai-codex-execution-prompt-ag-ng-2/WORKFLOWS/agng-sector12-regex-astsp-sse-v1.0.0/GENERATIONS`
- This package: `/Users/edgardelacruz/Desktop/GbotAR0`
- Relay Funnel: `https://MINI_TAILNET_NAME/mcp` · names `fastmcp` / `remote` / `relay`

## Bridge
One-way live replica Mini→Air over LAN when Owner greenlights full replica. No mount. No second sqlite writer.
See worktree `docs/operations/sector-sops/MINI_AIR_APP_BRIDGE.v1.md`.

Machine JSON: `topology/HOSTS.json`
