# Host topology

Refreshed: 2026-09-01 04:39 PM EDT

## Canon rule
**Mini is origin.** Air is ancillary. GbotAR0's computer holds a one-way mirror of this package only.

| Host | LAN | Tailscale | Role |
|---|---|---|---|
| Mini | 192.168.1.119 | 100.127.206.115 | Canonical worktree + live AEN book |
| Air | 192.168.1.102 | 100.85.12.105 | Mirror workplace / complement pens |
| GbotAR0 computer | (box) | — | Package mirror `/home/box/GbotAR0` |

## Paths
- Worktree: `/Users/edgardelacruz/Desktop/openai-codex-execution-prompt-ag-ng-2`
- AEN book: `~/.aen-mesh/state/aen-continuity.sqlite3` (Mini only)
- REGEX SOURCE: `/Users/edgardelacruz/Desktop/openai-codex-execution-prompt-ag-ng-2/REGEX SOURCE`
- GENERATIONS (S12): `/Users/edgardelacruz/Desktop/openai-codex-execution-prompt-ag-ng-2/WORKFLOWS/agng-sector12-regex-astsp-sse-v1.0.0/GENERATIONS`
- This package: `/Users/edgardelacruz/Desktop/GbotAR0`
- Relay Funnel: `https://edgars-mac-mini.tail9ff217.ts.net/mcp` · names `fastmcp` / `remote` / `relay`

## Bridge
One-way live replica Mini→Air over LAN when Owner greenlights full replica. No mount. No second sqlite writer.
See worktree `docs/operations/sector-sops/MINI_AIR_APP_BRIDGE.v1.md`.

Machine JSON: `topology/HOSTS.json`
