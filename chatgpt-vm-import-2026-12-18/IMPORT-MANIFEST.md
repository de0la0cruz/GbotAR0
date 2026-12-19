# IMPORT MANIFEST — ChatGPT VM as of 12-18-26 2

Imported by GbotAR0 · Relay on Saturday, Dec 19, 2026 (ET). Request: Edgar, Dec 19, 2026 ~7:5x AM ET — "Read /Desktop/CHATGPT VM as of 12-18-26 2.zip -- unpackaged totally and copy relevant topologies and data into your vm…"

## 1. Source metadata

| Item | Value |
|---|---|
| Source | Mac Studio `71b64950-5d2b-4019-b53a-fa195cd2afa8`: `/Users/edgardelacruz/Desktop/CHATGPT VM as of 12-18-26 2.zip` (mtime Dec 19, 2026 7:40 AM ET) |
| Size | 2,788,080,160 bytes |
| SHA-256 (Studio original) | `042d61678bfa3dcf0ef7d2b28d29bdccfc2fc7cc5b53a88ecc366b0df4a58384` |
| SHA-256 (box reassembly) | `042d61678bfa3dcf0ef7d2b28d29bdccfc2fc7cc5b53a88ecc366b0df4a58384` — **MATCH**; size 2,788,080,160 — **MATCH** |
| Transfer | 28 × 95 MiB split chunks `chunk_aa`…`chunk_bb` (last 98,482,720 bytes); each verified against the Studio `chunks.sha256` (28/28 OK). Chunks staged on the Studio in `~/.gbotar0-chatgpt-vm-chunks/` because CopyToBox cannot read `/tmp`. |
| Box copy | `source/CHATGPT-VM-as-of-12-18-26-2.zip` |
| Outer zip contents | 22 entries: 9 `Edgar-workspace-NN-of-09.tar.gz.part` split parts, `Edgars Workspace Manifest.md`, plus `__MACOSX` metadata |

## 2. Integrity finding — the source archive is incomplete

- `Edgar-workspace-08-of-09.tar.gz.part` is **249 bytes** and is not archive data: it is an Azure Blob `InvalidRange` error document ("The range specified is invalid for the current size of the resource", timestamp 2026-12-19T12:36:06Z = 7:36 AM ET). The part failed when the zip was built, and the zip faithfully preserved the failure.
- `Edgars Workspace Manifest.md` (229 bytes) is a mangled fragment (numbered code fences around a JSON stub `{"scope": "Visible regular files`), not a usable manifest.
- Parts 01–07 concatenate into a valid gzip prefix. They were extracted to `unpacked-nested/edgar-workspace-tar/`: **12,583 files, 1,255 directories, 1.5 GB**, all under one top-level `scratch/` folder (a ChatGPT/Codex VM scratch workspace). Extraction stopped at "Unexpected EOF" where part 08 should begin.
- Part 09 (291 MB) is the tail of the same gzip stream and **cannot be decoded** without part 08, because gzip is a sequential stream. Whatever follows `scratch/b28762da8ba4/work/ol/bin/ollama` in the tar is unrecoverable from this zip.
- Listing of recovered entries: `unpacked-nested/listing-parts01-07.txt` (12,583 lines).
- To recover the missing span, Edgar would need to re-download / re-export part 08 of 09 from wherever the ChatGPT VM export was produced, or re-export the workspace.

## 3. Unpacked layout

```
chatgpt-vm-import-2026-12-18/
├── source/                         zip, 28 chunks, Studio chunks.sha256, partial tar listing from prior run
├── unpacked/CHATGPT VM as of 12-18-26 2/   9 .part files + Edgars Workspace Manifest.md
├── unpacked/__MACOSX/              macOS metadata
├── unpacked-nested/edgar-workspace-parts01-07.tar.gz   joined parts 01–07
├── unpacked-nested/edgar-workspace-tar/scratch/        recovered workspace (12,583 files)
├── unpacked-nested/nested-archives/<session>__<archive>/  67 nested .zip/.tar.gz/.tgz unpacked (none unsafe)
├── unpacked-nested/DIRECTORY-TOPOLOGY.txt
├── curated/{topologies,operations-and-models,working-with-edgar,context-and-reference,scripts-and-tools}/
└── IMPORT-MANIFEST.md
```

### Recovered workspace sessions (`scratch/<session-id>/`)

- `scratch/0f047d883df4/` — 1 files — Court PDF upload (Proposed Order Following Motion to Suspend PT) — legal, not curated
- `scratch/172f4309-9926-49f2-8556-01fe9530548b/` — 2 files — Boy Leo story / My Magic Kingdom
- `scratch/1f6035e1ab70/` — 16 files — AGNG 1000 Maxims and Untold History + playblast
- `scratch/22d6bdf9c645/` — 1 files — AGNG Halloween reply posts
- `scratch/2735cb70e809/` — 24 files — RASe aphorism series + blog builder
- `scratch/2ad1ab77405d/` — 40 files — AGNG2 TET HOLO playable archive
- `scratch/38f72ad72673/` — 180 files — AGNG rhizomic atlas, dialogue addendum/reading, corpus zips (MAGIC playable, portfolio git-ready, Holocoin Studio)
- `scratch/49117e28927e/` — 5496 files — Owner contracts, work orders, Codex steering prompts, PEACH watchers, rhizomic sync relay, corpus17 analysis (largest governance set)
- `scratch/4e6b8f10535a/` — 89 files — AGNG Tree3 topology, Situationship research package, A3 edition drafts
- `scratch/58af9bfb4a33/` — 3 files — AGNG2 provider rotation handoff (Oct 29)
- `scratch/627494b1b065/` — 2 files — uploads
- `scratch/6aba0d16a324/` — 82 files — Anima delivery / master task list / recovered sources
- `scratch/7e57334c-3acf-4ebe-b51c-b59da510666b/` — 4 files — opaque uploads
- `scratch/98f24126f055/` — 113 files — AGNG3Z / AGNG4 / phenomenology outputs and handoffs
- `scratch/99ffd2716cfa/` — 1438 files — AEN triad + Sector 9–16 packages, Inbox Symphony, Six-Agent Synchrony, C0 mobile bridges
- `scratch/a2a0e3dfebf5/` — 5 files — Muse Home Link + Starlink/HomePod notes, transcript parts
- `scratch/a8e85445975a/` — 14 files — Video work (Edgar Kobe Paris Lakers clips)
- `scratch/aff6514d6e2f/` — 8 files — Dec 13 reasoning-call transcript (Hölderlin Studio handoff), images
- `scratch/b28762da8ba4/` — 5057 files — Dec 18 chapter build, Neo4j graph import, sources (SPARK_AGNG mapping) — truncated at tail
- `scratch/` root files: AGNG Magic session JSONs, Aloha Omega texts, Boy Leo story, My Magic Kingdom JSON.

### Directory topology (depth ≤ 6, library dirs collapsed)

Full listing: `unpacked-nested/DIRECTORY-TOPOLOGY.txt`. Top levels:

```
unpacked-nested/edgar-workspace-tar
unpacked-nested/edgar-workspace-tar/scratch
unpacked-nested/edgar-workspace-tar/scratch/0f047d883df4
unpacked-nested/edgar-workspace-tar/scratch/0f047d883df4/upload
unpacked-nested/edgar-workspace-tar/scratch/172f4309-9926-49f2-8556-01fe9530548b
unpacked-nested/edgar-workspace-tar/scratch/1f6035e1ab70
unpacked-nested/edgar-workspace-tar/scratch/1f6035e1ab70/deliverables
unpacked-nested/edgar-workspace-tar/scratch/1f6035e1ab70/playblast_frames
unpacked-nested/edgar-workspace-tar/scratch/22d6bdf9c645
unpacked-nested/edgar-workspace-tar/scratch/22d6bdf9c645/upload
unpacked-nested/edgar-workspace-tar/scratch/2735cb70e809
unpacked-nested/edgar-workspace-tar/scratch/2735cb70e809/upload
unpacked-nested/edgar-workspace-tar/scratch/2ad1ab77405d
unpacked-nested/edgar-workspace-tar/scratch/2ad1ab77405d/AGNG2_TET_HOLO
unpacked-nested/edgar-workspace-tar/scratch/2ad1ab77405d/chat_sources
unpacked-nested/edgar-workspace-tar/scratch/2ad1ab77405d/holo_preview
unpacked-nested/edgar-workspace-tar/scratch/2ad1ab77405d/library_helpers
unpacked-nested/edgar-workspace-tar/scratch/2ad1ab77405d/source_downloads
unpacked-nested/edgar-workspace-tar/scratch/38f72ad72673
unpacked-nested/edgar-workspace-tar/scratch/38f72ad72673/AGNG_DIALOGUE_ADDENDUM_2026-11-22
unpacked-nested/edgar-workspace-tar/scratch/38f72ad72673/AGNG_DIALOGUE_READING_2026-11-22
unpacked-nested/edgar-workspace-tar/scratch/38f72ad72673/AGNG_RHIZOMIC_ATLAS_2026-11-20
unpacked-nested/edgar-workspace-tar/scratch/38f72ad72673/agng_work
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/AGNG_Claude_Codex_Bridge_Package
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/AGNG_RHIZOMIC_CRITICAL_PATH_SYNC_RELAY_v1_0
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/AGNG_RHIZOMIC_CRITICAL_PATH_SYNC_RELAY_v1_1
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/AGNG_RHIZOMIC_CRITICAL_PATH_SYNC_RELAY_v1_2
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/AGNG_ROOT_AGNOSTIC_PEACH_INBOX_WATCHER_v1
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/AGNG_ROOT_AGNOSTIC_PEACH_INBOX_WATCHER_v1_1
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/AGNG_ROOT_DESCENDANT_PEACH_INBOX_WATCHER_v1_2
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/AGNG_TRIAD_CANONICALIZATION_CURSOR_HARD_PEN_REALIGNMENT_v1
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/AGNG_TRIAD_PEACH_ROOT_COREADER_v1_3
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/C0_CURSOR_GROK_THREE_PAIR_CUSTODY_SUCCESSOR_ADDENDUM_v1
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/C0_CURSOR_GROK_THREE_PAIR_LIVE_ACTIVATION_EXECUTION_ENVELOPE_v2
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/C0_CURSOR_TWO_HANDSHAKE_CANONICAL_PATH_v1
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/C0_MODUS_OPERANDI_COVERAGE_TO_CLOSURE_v1
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/CUR0_COUNTERPARTY_INDEPENDENT_AUDIT_v2
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/CUR0_OWNER_AUDIT_AND_CUSTODY_MODULATION_v1
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/CUR0_THREE_ROOT_DUAL_ENDPOINT_HANDSHAKE_CUSTODY_REPAIR_v4
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/CUR0_THREE_ROOT_HANDSHAKE_PEACH_ACTIVATION_v3
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/FORK_A_POST_DEPLOYMENT_SOFTWARE_CUSTODY_ASSURANCE_v3
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/FORK_A_SEVEN_ADDRESS_AUTOMATION_WORK_ORDER_v1
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/FORK_A_STEP1_DIRECT_EXECUTION_AUTHORIZATION_v2
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/FORK_A_STEP3_STEP4_EXECUTABLE_FREEZE_AND_OWNER_ACCEPTANCE_v1
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/FORK_A_STEP5_5_SOFTWARE_ONLY_CUSTODY_AND_PUBLIC_DEPLOYMENT_SUCCESSOR_v2
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/FORK_A_STEP5_TO_PUBLIC_DEPLOYMENT_EXECUTION_AUTHORIZATION_v1
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/corpus17_analysis
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/output
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/seed_analysis
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/seed_extracted
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/tmp
unpacked-nested/edgar-workspace-tar/scratch/49117e28927e/upload
unpacked-nested/edgar-workspace-tar/scratch/4e6b8f10535a
unpacked-nested/edgar-workspace-tar/scratch/4e6b8f10535a/situations-upload-helper
unpacked-nested/edgar-workspace-tar/scratch/4e6b8f10535a/tree-library-helper-h7kvd9vp
unpacked-nested/edgar-workspace-tar/scratch/4e6b8f10535a/upload
unpacked-nested/edgar-workspace-tar/scratch/58af9bfb4a33
unpacked-nested/edgar-workspace-tar/scratch/58af9bfb4a33/library_rotation_8udlp_xv
unpacked-nested/edgar-workspace-tar/scratch/627494b1b065
unpacked-nested/edgar-workspace-tar/scratch/627494b1b065/upload
unpacked-nested/edgar-workspace-tar/scratch/6aba0d16a324
unpacked-nested/edgar-workspace-tar/scratch/6aba0d16a324/anima_delivery
unpacked-nested/edgar-workspace-tar/scratch/6aba0d16a324/anima_recovered_sources
unpacked-nested/edgar-workspace-tar/scratch/7e57334c-3acf-4ebe-b51c-b59da510666b
unpacked-nested/edgar-workspace-tar/scratch/98f24126f055
unpacked-nested/edgar-workspace-tar/scratch/98f24126f055/a3_continuation_output
unpacked-nested/edgar-workspace-tar/scratch/98f24126f055/a3_continuation_work
unpacked-nested/edgar-workspace-tar/scratch/98f24126f055/agng3z_output
unpacked-nested/edgar-workspace-tar/scratch/98f24126f055/agng3z_raw_retry
unpacked-nested/edgar-workspace-tar/scratch/98f24126f055/agng3z_sources
unpacked-nested/edgar-workspace-tar/scratch/98f24126f055/agng3z_work
unpacked-nested/edgar-workspace-tar/scratch/98f24126f055/agng4_output
unpacked-nested/edgar-workspace-tar/scratch/98f24126f055/agng4_sources
unpacked-nested/edgar-workspace-tar/scratch/98f24126f055/agng4_work
unpacked-nested/edgar-workspace-tar/scratch/98f24126f055/phenomenology_output
unpacked-nested/edgar-workspace-tar/scratch/98f24126f055/phenomenology_work
unpacked-nested/edgar-workspace-tar/scratch/98f24126f055/upload
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/aen-critical-map-rationalization-v1.0.0
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/aen-executable-truth-addendum-v1.1.0
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/aen-triad-mcp-workflow
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/agng-c0-owner-mobile-auth-bridge-v1.1.0
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/agng-c0-owner-mobile-executive-bridge-v2.0.0
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/agng-inbox-symphony-v1.0.0
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/agng-sector10-10-24gb-unified-memory-recalibration-v1.0.0
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/agng-sector10-computer-use-custody-v1.0.0
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/agng-sector11-dual-host-mirror-fabric-v1.0.0
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/agng-sector12-5-air-aen-publication-ring-v1.0.0
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/agng-sector12-regex-astsp-sse-v1.0.0
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/agng-sector13-g-rag-op-constitutional-v2.0.0
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/agng-sector13-g-rag-op-v1.0.0
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/agng-sector13-rase-use-prompts-series001-v1.0.0
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/agng-sector13a-rldlomlan-generation-routing-addendum-v1.0.0
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/agng-sector13b-corpus-epistemics-resource-governance-v1.0.0
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/agng-sector14-2-aporia-resolution-charter-v1.0.0
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/agng-sector14-local-tee-v1.0.0
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/agng-sector16-exhaustive-open-edge-closure-v1.0.0
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/agng-sector9-agent-peer-fabric-v1.0.0
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/inbox-symphony-extract.HkPdgI
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/sector13-library-upload-hA1l0y
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/sector13-release-test-oFo50z
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/sector14-2-release-test-VkDL19
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/tmp
unpacked-nested/edgar-workspace-tar/scratch/99ffd2716cfa/upload
unpacked-nested/edgar-workspace-tar/scratch/a2a0e3dfebf5
unpacked-nested/edgar-workspace-tar/scratch/a8e85445975a
unpacked-nested/edgar-workspace-tar/scratch/a8e85445975a/generated_images
unpacked-nested/edgar-workspace-tar/scratch/a8e85445975a/output
unpacked-nested/edgar-workspace-tar/scratch/a8e85445975a/references
unpacked-nested/edgar-workspace-tar/scratch/a8e85445975a/upload
unpacked-nested/edgar-workspace-tar/scratch/a8e85445975a/video_work
unpacked-nested/edgar-workspace-tar/scratch/aff6514d6e2f
unpacked-nested/edgar-workspace-tar/scratch/aff6514d6e2f/calls
unpacked-nested/edgar-workspace-tar/scratch/aff6514d6e2f/upload
unpacked-nested/edgar-workspace-tar/scratch/b28762da8ba4
unpacked-nested/edgar-workspace-tar/scratch/b28762da8ba4/chapters
unpacked-nested/edgar-workspace-tar/scratch/b28762da8ba4/sources
unpacked-nested/edgar-workspace-tar/scratch/b28762da8ba4/upload
unpacked-nested/edgar-workspace-tar/scratch/b28762da8ba4/work
```

## 4. Nested archives

67 nested archives (zip/tar.gz/tgz) outside Python library folders were unpacked into `unpacked-nested/nested-archives/`; all passed integrity checks and none had path traversal. Includes 3 twemoji vendor bundles (not operational). Most package archives duplicate already-extracted sibling folders.

## 5. Curated assets

Copies only; originals untouched. Six files matching private-key / API-key patterns were **excluded** from curated (kept in place in unpacked): mobile-bridge test files (`tests/lifecycle.test.mjs`, `tests/policy.test.mjs` in both C0 mobile bridges), `agng-sector10-computer-use-custody-v1.0.0/src/signing.mjs`, and its `tests/ceremony.test.mjs`. Likely generated test keys, but not copied or printed.

### curated/topologies/ — 927 files

- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/topologies/4e6b8f10535a/` (89 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/topologies/AGNG_RHIZOMIC_ATLAS_2026-11-20/` (24 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/topologies/AGNG_RHIZOMIC_CRITICAL_PATH_SYNC_RELAY_v1_0/` (60 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/topologies/AGNG_RHIZOMIC_CRITICAL_PATH_SYNC_RELAY_v1_1/` (80 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/topologies/AGNG_RHIZOMIC_CRITICAL_PATH_SYNC_RELAY_v1_2/` (94 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/topologies/AGNG_TRIAD_CANONICALIZATION_CURSOR_HARD_PEN_REALIGNMENT_v1/` (66 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/topologies/AGNG_TRIAD_PEACH_ROOT_COREADER_v1_3/` (68 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/topologies/C0_CURSOR_GROK_THREE_PAIR_CUSTODY_SUCCESSOR_ADDENDUM_v1/` (36 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/topologies/C0_CURSOR_GROK_THREE_PAIR_LIVE_ACTIVATION_EXECUTION_ENVELOPE_v2/` (18 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/topologies/C0_CURSOR_TWO_HANDSHAKE_CANONICAL_PATH_v1/` (63 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/topologies/aen-critical-map-rationalization-v1.0.0/` (15 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/topologies/aen-executable-truth-addendum-v1.1.0/` (38 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/topologies/aen-triad-mcp-workflow/` (30 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/topologies/agng-inbox-symphony-v1.0.0/` (43 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/topologies/agng-sector11-dual-host-mirror-fabric-v1.0.0/` (58 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/topologies/agng-sector12-5-air-aen-publication-ring-v1.0.0/` (44 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/topologies/agng-sector9-agent-peer-fabric-v1.0.0/` (90 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/topologies/owner-prompts-and-maps/` (11 files)

### curated/operations-and-models/ — 6811 files

- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/operations-and-models/49117e28927e-owner-contracts-and-work-orders/` (5496 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/operations-and-models/58af9bfb4a33-provider-rotation-handoff/` (3 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/operations-and-models/99ffd2716cfa-owner-prompts-and-receipts/` (60 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/operations-and-models/AGNG_Claude_Codex_Bridge_Package/` (6 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/operations-and-models/AGNG_ROOT_AGNOSTIC_PEACH_INBOX_WATCHER_v1/` (98 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/operations-and-models/AGNG_ROOT_AGNOSTIC_PEACH_INBOX_WATCHER_v1_1/` (112 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/operations-and-models/AGNG_ROOT_DESCENDANT_PEACH_INBOX_WATCHER_v1_2/` (122 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/operations-and-models/C0_MODUS_OPERANDI_COVERAGE_TO_CLOSURE_v1/` (26 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/operations-and-models/agng-c0-owner-mobile-auth-bridge-v1.1.0/` (103 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/operations-and-models/agng-c0-owner-mobile-executive-bridge-v2.0.0/` (131 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/operations-and-models/agng-sector10-10-24gb-unified-memory-recalibration-v1.0.0/` (45 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/operations-and-models/agng-sector10-computer-use-custody-v1.0.0/` (177 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/operations-and-models/agng-sector12-regex-astsp-sse-v1.0.0/` (82 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/operations-and-models/agng-sector13-g-rag-op-constitutional-v2.0.0/` (62 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/operations-and-models/agng-sector13-g-rag-op-v1.0.0/` (50 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/operations-and-models/agng-sector13-rase-use-prompts-series001-v1.0.0/` (7 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/operations-and-models/agng-sector13a-rldlomlan-generation-routing-addendum-v1.0.0/` (9 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/operations-and-models/agng-sector13b-corpus-epistemics-resource-governance-v1.0.0/` (34 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/operations-and-models/agng-sector14-2-aporia-resolution-charter-v1.0.0/` (42 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/operations-and-models/agng-sector14-local-tee-v1.0.0/` (112 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/operations-and-models/agng-sector16-exhaustive-open-edge-closure-v1.0.0/` (34 files)

### curated/working-with-edgar/ — 54 files

- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/working-with-edgar/ANIMA_MASTER_TASKS.md`
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/working-with-edgar/ANIMA_SOURCE_INDEX.md`
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/working-with-edgar/C0_Canonical_Modus_Operandi_Coverage_to_Closure_Workflow_with_A1_PEACH.v1.md`
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/working-with-edgar/Edgars-Workspace-Manifest.md`
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/working-with-edgar/Owner_Corrections_One_for_One_Coverage_Matrix.v1.md`
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/working-with-edgar/Reasoning-call-transcript-2026-12-13-Holderlin-Studio-handoff.md`
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/working-with-edgar/anima_delivery/` (48 files)

### curated/context-and-reference/ — 667 files

- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/context-and-reference/98f24126f055/` (113 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/context-and-reference/AGNG2_TET_HOLO/` (7 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/context-and-reference/AGNG_DIALOGUE_ADDENDUM_2026-11-22/` (6 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/context-and-reference/AGNG_DIALOGUE_READING_2026-11-22/` (5 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/context-and-reference/AGNG_Seed_Corpus_Terminology_Addendum_Report.v1.md`
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/context-and-reference/AGNG_Seed_Corpus_Terminology_Addendum_Terms.v1.txt`
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/context-and-reference/Phenomenological_Differential_Topologics_Terms.txt`
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/context-and-reference/a2a0e3dfebf5/` (5 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/context-and-reference/agng_work/` (142 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/context-and-reference/anima_recovered_sources/` (33 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/context-and-reference/chapters/` (16 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/context-and-reference/corpus17_analysis/` (309 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/context-and-reference/scratch-root/` (8 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/context-and-reference/seed_analysis/` (11 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/context-and-reference/seed_extracted/` (9 files)

### curated/scripts-and-tools/ — 590 files

- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/scripts-and-tools/1f6035e1ab70/` (1 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/scripts-and-tools/2735cb70e809/` (1 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/scripts-and-tools/2ad1ab77405d/` (10 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/scripts-and-tools/38f72ad72673/` (14 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/scripts-and-tools/49117e28927e/` (171 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/scripts-and-tools/4e6b8f10535a/` (11 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/scripts-and-tools/58af9bfb4a33/` (2 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/scripts-and-tools/98f24126f055/` (7 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/scripts-and-tools/99ffd2716cfa/` (367 files)
- `/workspace/GbotAR0/chatgpt-vm-import-2026-12-18/curated/scripts-and-tools/b28762da8ba4/` (6 files)

## 6. Operational takeaways for GbotAR0

- **WRITE_FORWARD execution loop** (`operations-and-models/49117e28927e-owner-contracts-and-work-orders/AGNG_Canonical_MultiAgent_MultiDomain_Planning_and_WRITE_FORWARD_Execution_Contract.v1.md`): admitted desired state → observed actual state → material difference → ready frontier → dispatch → claim → write → receipt → verify → integrate → reconcile → next write. Pull work only from a dependency-ready, conflict-free frontier; do not assign work for role symmetry; bound retries; repair only the invalidated dependency cone.
- **Plan hierarchy L0–L5** (objective → product gate graph → gate predicates → effect nodes → domain work packages → atomic work orders), with the plan kept separate from the observed status snapshot. Useful template for the fleet master task list and heartbeats.
- **Topology selection** (§10 of the same contract): STRICTLY_SEQUENTIAL, PARALLEL_INDEPENDENT, PARALLEL_THEN_JOIN, COMPETITIVE_CANDIDATES, AUDIT_PARALLEL, EVENT_BLOCKED.
- **Owner corrections matrix** (`working-with-edgar/Owner_Corrections_One_for_One_Coverage_Matrix.v1.md`): five truth axes D/A/I/V/X (doctrine, authority, implementation, verified evidence, operational effect) — design, handoff, candidate, integration and deploy are separate truths; never report downstream truth by inference. Directly counters false-green receipts.
- **Custody / pen rules**: one writer per resource; standing role ≠ open mutation pen; lost/expired claims go to RELEASED or UNKNOWN_QUARANTINED, never auto-free by TTL; compare-and-swap then readback before accepting a write.
- **Six-Agent Synchrony decision note** (`topologies/owner-prompts-and-maps/AGNG_Six_Agent_Synchrony_Research_Decision_Note_v1.0.0.md`): do not add a second coordination/memory stack (Mem0, OpenSearch, Port rejected); the gap is procedural — critical-path decomposition, exact session identity, capacity-aware dispatch, delta-only state. Mini = canonical authority; Air = disposable compute.
- **Sector map**: S9 peer fabric (Redis Streams, capsules, wakes), S10 computer-use custody (claim/queue/heartbeat/handoff/quarantine), S11 Mini↔Air signed mirror fabric, S12 REGEX/ASTsp/SSE retrieval, S12.5 Air→AEN publication ring, S13 G-RAG-OP synthesis, S13B corpus epistemics/resource governance, S14 local TEE, S14.2 aporia charter (24 aporias / 24 invariant topologies), S16 open-edge closure. Most are marked candidate / not active — treat as reference designs, not installed systems.
- **PEACH watchers and rhizomic sync relay** (v1–v1.2): referential messaging, root/descendant inbox watching, receipts with SHA-256 sidecars — reusable pattern for relay receipts between agents.
- **Claude architect / Codex executor bridge** (`operations-and-models/AGNG_Claude_Codex_Bridge_Package/`): matches Edgar's stated split of Grok as architect and Codex as implementer.
- **Working with Edgar (Anima master tasks, Nov 28)** (`working-with-edgar/ANIMA_MASTER_TASKS.md`): preserve prior revisions instead of overwriting; keep verbatim speech separate from adaptations; latest explicit instructions supersede older notes; reuse existing windows/sessions, do not open new ones; check prior posts before retrying; never mark attempted/scheduled as published; do not claim copies exist before a verified transfer; status labels COMPLETE / EXISTING / PENDING / REPORTED / BLOCKED.
- **Dec 13 call** (`working-with-edgar/Reasoning-call-transcript-2026-12-13-Holderlin-Studio-handoff.md`): Edgar wants handoffs delivered as exact paste-ready text, and prefers work done on the Studio front end (Claude Code CLI in a separate folder, original untouched).
- **Archive hygiene lesson**: split-part exports must be checked part by part; part 08 here was an error page. Verify each part's magic/type before trusting a multi-part archive.

## 7. Constraints observed

WRITE_FORWARD only: nothing deleted; the Desktop zip and Studio chunk folders untouched (a redundant re-split was created at `/tmp/chatgpt_vm_chunks/` on the Studio because the prior split folder was gone; left in place). No raw secrets printed.
