# Graphify (mandatory search layer)

Refreshed: 2026-09-01 05:04 PM EDT  
Bound: C0 A0 G0 C1 C2 A1 A2 A3 G1 G4 (and Air complements when in play)

## Search (always)
`graphify query|path|explain` before Grep/Glob/recursive reads when `graphify-out/graph.json` exists.  
Empty query = traversal miss ≠ absence (positive control required).

## Rebuild (separate admitted effect)
| Client | Rebuild |
|---|---|
| Claude | `/graphify .` only if Owner-admitted |
| Codex | `$graphify .` only if Owner-admitted |
| Grok / G0 pens | **no rebuild from constitution** — query only |

Never ingest whole `graph.json`. Never graph secrets.
