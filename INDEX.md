# GbotAR0 index

**1.20.28-mirror-refresh** · not a second worktree · exact evidence before effects

Mirror refresh uses namespaced leverage imports. Dayclose merge works without
rsync and stops on failed embedded-shard apply. See
`docs/operations/releases/MIRROR_REFRESH.1.20.26.md`.

Copy freshness requires a hash-pinned peer receipt. The versioned reader also
accepts measured existing destination bytes, without claiming a copy occurred.
PULL metadata alone is not proof. See
`docs/operations/releases/EXISTING_COPY.1.20.25.md`.

This code update packages the existing confirmed-delivery/debt corrections and
scoped B6 relay validators. It installs no spool-drain daemon and grants no new
dispatch, identity, admission or execution authority. See
`docs/operations/releases/DELIVERY_EVIDENCE.1.20.23.md` for scope and verification.

Start with the [short guide](docs/operations/OWNER.MANUAL.md).
New: [referential IR blueprint](docs/operations/REFERENTIAL_IR.BLUEPRINT.v1.md) and
[operator commands](docs/operations/REFERENTIAL_IR.SOP.v1.md). `ir build` prepares
bounded task lenses; neither a capsule nor matched bytes grants execution authority.
`play` names one action; `chase` defaults to observation; `lean` monitors receipts
deterministically; `efficiency` accounts for every actor, including direct-tool work.
Read [accounting](docs/operations/EFFICIENCY_ACCOUNTING.v1.md) before comparing runs.
Named ER watches: `lean active` → `lean front-run`; future receipts need no guessed SHA.
[Applied blueprint](docs/operations/FACE_RECEIPT_LOOP_AND_ISOLATED_APPLY.BLUEPRINT.v1.md) ·
[Isolated mirror apply](docs/operations/SAFE_MIRROR_APPLY.v1.md)

[Supervisor guiding blueprint](docs/operations/SUPERVISED_AGENCY.BLUEPRINT.v2.md) ·
[Pinned Stage 1 bind](docs/operations/SUPERVISOR.GUIDING_BIND.v1.json).
Legacy launchers remain disabled; unknown/stale budgets deny autonomous effects.
`supervisor status` reads the exact rollout; observer controls and disposable runs
require its host-bound authority. [Current operator guide](docs/operations/SUPERVISOR.OPERATING.v1.md).
Stage 4 Owner dest-read acceptance is not unattended Grok wake. No new service,
model call, package GREEN stamp or live Gate1→B4 execution follows this release.

## Face
`gbotar0 can [VERB]` — RUNNABLE or DEAD. Dead verbs do not invent paste.  
`gbotar0 land <message_id>` — ER present → STOP. spool/typed never outrank an ExecutionReceipt. RECEIVED ≠ DONE.  
`gbotar0 pin <path> --expect <sha>` — MATCH or miss.  
`gbotar0 triad-status` — pane bind first. Unknown pane ≠ same pane. Mini GREEN ≠ product GREEN.  
`gbotar0 receipt-gap <message_id>` — no `IR.*` → NAME_AN_ID.  
`gbotar0 may-act tty-inject --lane G0` — ALLOW | HOLD | BLOCK. `--list` prints the closed set.  
`gbotar0 route send` — inbox is SPOOL_ONLY. sent-to-inbox ≠ on-TTY. `sequence ir-tty --key IR…` owns both hops.  
`gbotar0 tty-inject <LANE>` — type the existing work TTY. Same id. Only then is sent-to-lane.  
`gbotar0 write-inject <LANE>` — type WRITE_RECEIPT. Lane writes the ER. Mini does not.  
`gbotar0 look <cmd>` — buried: summon · measure · debt · incoming · update · ingest-lane-report · watch-card · receipt-join · classify · cursor · wave-track · stamp-binding · hold-lift · capp0-courier · every-end.

Historical workflow status is not a standing scoreboard. Read current exact task
receipts; do not replay completed rows or release leases from this index.

Law: [Mixed register](axioms/MIXED_REGISTER.md) · [Current is not a fire](axioms/CURRENT_IS_NOT_A_FIRE.md) · [Spool is not a move](axioms/SPOOL_IS_NOT_A_MOVE.md) · [WRITE is an inject](axioms/WRITE_IS_AN_INJECT.md)

## Run
[README](README.md) · `bin/gbotar0` · [manual](docs/operations/OWNER.MANUAL.md) · [catalogue](docs/operations/CATALOGUE.md) · [tree](docs/operations/OPERATING.TREE.COMMANDS.md) · [SEQUENCES](docs/operations/SEQUENCES.md) · [MEASURE](docs/sops/MEASURE.SOP.md)  
`gbotar0 operating manual` · `gbotar0 operating catalog` · `gbotar0 operating tree`  
bind `config/worktree.bind.json`

## Planes (forensics via `gbotar0 look`)
| Plane | Source | Face |
|---|---|---|
| **Measure** | [LATEST](state/measure/LATEST.json) | `look measure` · `look summon` |
| **Mirror** | [TREE](state/mirror/TREE.md) | `look tree` |
| **Jump** | [PLAY](state/jumps/PLAY.md) | `play` |
| **Write-forward** | [DELTA](state/writeforward/DELTA.md) | `watch` · `wf` |

## Capp0
Read-only peer: `capp0 next` · `capp0 receipt <rel>`.  
S13 scoreboard `LIVE` is a **permit**. Stamp present ≠ runtime.

## Spine (Face looks + sequences)
[Spine research](docs/operations/SPINE.RESEARCH.INDEX.md) · `look play` reads `state/spine/SPINE.CURSOR.json`.  
`look ingest-lane-report` · `look watch-card <IR>` · `look classify` · `look cursor` · `look receipt-join`.  
`look sequence spine-verify` · `lane-close` · `write-chase` · `front-run` · `spine-advance`.  
`ir-tty` stays the only `--act` type door for a named IR. Not a ninth routine. Not GREEN.

---

## ChatGPT VM Operational Integration (Dec 19, 2026 — `WRITE_FORWARD`)

Integrated from `chatgpt-vm-import-2026-12-18/curated/` (Parts 01–07; 4,615 files, 268.29 MB; 6 test-key files excluded; pre-merge backups in `backups/pre-chatgpt-vm-merge-2026-12-19/`). Full audit: [INTEGRATION-MANIFEST-2026-12-19.md](INTEGRATION-MANIFEST-2026-12-19.md).

- **Contracts & Governance:** [docs/contracts/INDEX.md](docs/contracts/INDEX.md) · `docs/contracts/chatgpt-vm-2026-12-18/` (WRITE_FORWARD Execution Contract, L0–L5 planning, Six-Agent Synchrony Decision Note, owner work orders) · `docs/contracts/ollama-synthesis/` (80/20 Ollama synthesis + telemetry)
- **Working with Edgar & Playable SOPs:** [SOP-Working-With-Edgar.md](SOP-Working-With-Edgar.md) · [ChatGPT-VM Draft](docs/contracts/ollama-synthesis/SOP-Working-With-Edgar.chatgpt-vm-draft.md) · [SOP-Agent-and-Subagent-Activity-Logs-and-Reflections.md](SOP-Agent-and-Subagent-Activity-Logs-and-Reflections.md) · raw sources in `memory/working-with-edgar/`
- **Topologies & Triad Packages:** `topology/chatgpt-vm-2026-12-18/` (Tree3, AEN triad, PEACH root coreader v1.3, Rhizomic sync relay v1.0–v1.2, Inbox Symphony)
- **Candidate Sector 9–16 Architecture (Reference Only, Not Active Daemons):** [sectors/candidate-reference/README.md](sectors/candidate-reference/README.md) · `sectors/candidate-reference/` (14 packages)
- **Runbooks & Codex Steering Prompts:** [runbooks/chatgpt-vm-2026-12-18/README.md](runbooks/chatgpt-vm-2026-12-18/README.md) · PEACH watchers v1–v1.2, CUR0 Three-Root, FORK_A custody sequence, 24 Codex steering prompts
- **Rhizome & Large Corpus Catalogs (Stored Once, No Duplication):** `rhizome/chatgpt-vm-2026-12-18/` (Rhizomic Atlas, TET_HOLO, chapters, dialogue) · `catalogs/chatgpt-vm-2026-12-18/` (corpus17_analysis, seed_analysis, agng_work)
- **Bridges & Tools:** `apps/claude-backend-bridge/reference/` (Claude-Architect/Codex-Executor + C0 Mobile bridges, test keys excluded) · `scripts/chatgpt-vm-tools/` (including `ollama_merge_synthesizer.py`)
- **500-Page Volume One Canon & Rolling Sync:** `500p-summary-playable/` (`COMBINED-500P-SUMMARY-2026-12-18.md`, `UPDATES-ROLLING.md`, `bin/canon-bridge.py`, `bin/sync-activity-logs.py`, `bin/verify-cosmos.py`)
