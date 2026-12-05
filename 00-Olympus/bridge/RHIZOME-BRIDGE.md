# Rhizomic Bridge — GbotAR0 × Chaucer × AGNG2

Created 2026-12-03 16:15 ET by the GbotAR0 relay. Edgar de la Cruz, group room 2026-12-03 3:55 PM ET: link Chaucer GitHub tree on all hosts and bridge GbotAR0, Chaucer and AGNG2 into one bridged app with double-ledger Cosmos chains.

**SOP:** SOP-GitArchitecture.md (GbotAR0 root): separate repos, zero merged histories, links by manifest only, AGNG2 never vendored, AG_NG_GITHUB_TOKEN never touched.

## Nodes

### GbotAR0 — hub / relay
- Repo: https://github.com/de0la0cruz/GbotAR0.git
- Cosmos: `gbotar0-cosmos-1` — ledger `00-Olympus/cosmos/cosmos-ledger.jsonl` — mode LIVE, double-ledger

### Chaucer — archive + 188-app suite
- Repo: one private app
- Cosmos: `chaucer-cosmos-organism` — ledger `Cosmos Organism/ledger/cosmos-ledger.jsonl` — mode LIVE, double-ledger

### AGNG2 — separate corpus/maintainer tree (private boundary)
- Repo: https://github.com/de0la0cruz/agng-corpus-architect.git (private; referenced, never mirrored)
- Cosmos: `agng2-ledger-1` — ledger `realtime/ledger/cosmos_chain.jsonl (read-only reference; owned by AGNG2 Maintainer)` — mode VALID (green: false, live: false), double-ledger

## Edges

- GbotAR0 → Chaucer: git-mesh registry link (manifest rev 2, link=true) (00-Olympus/state/git-mesh-manifest.json + branch git-mesh)
- GbotAR0 → AGNG2: external reference (EXTERNAL-REPOS.md + apps/agng2-maintainer pointer) (manifest only, never submodule/subtree)
- Chaucer → AGNG2: Cosmos cross-reference (tip hash only) (BRIDGE.json)
- chaucer-cosmos-organism → gbotar0-cosmos-1: cross-chain anchor (each reconciliation pair carries the same actionId on both chains)

## Double-ledger rule

entry A (action): source host, files, commits, SHA-256; entry B (documentation): one-sentence dated summary; same actionId; B.prev_hash = A.hash. Auto-approved; mirror writes approved at Mac Studio or box.

## Guardrails

- zero deletions (except Edgar-approved Mini GbotAR0/Library cache, moved to Trash)
- zero force-push
- no merged histories
- no secrets / PENDING-JOB-QUIZZES* in public repos
- Mini kept above 5 GiB free

AGNG2 Cosmos reference: `agng2-ledger-1` height 20, tip `65c7c2d440d0…` (read-only).

## Bots and seats (added 2026-12-04 7:55 PM ET)

`RHIZOME-BRIDGE.json` now carries an explicit `bots` list: 11 Grok Bot chat bots holding 18 seats (T1=6, T2=6, T3=6; GbotAR0 sits in all three). The private seat appears only as `private-seat`. Old long slugs in `bot_apps` are kept as aliases (nothing renamed or removed). `antigod-notgod-rhizombics-podcast` stays where it was, now marked `kind: app, not_a_bot`. New `bot_apps.agents-monitor` entry (owner gbotf1, private repo not linked): website views `/agents-monitor`, `/agents-monitor/applications`, `/agents-monitor/agents-work`, API `/api/agents-monitor*`, refreshed every 5 minutes.
